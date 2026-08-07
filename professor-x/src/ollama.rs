/// Ollama HTTP client.
///
/// All LLM inference routes through here. Implements:
/// - generate() for single-turn completions (Thought generation in ReAct)
/// - chat() for multi-turn with system prompt
/// - health_check() / is_model_loaded()
/// - Retry with exponential backoff (Hermes pattern)
///
/// Model default: qwen3:8b-q4_k_m (5.2GB VRAM, 42 tok/s, thinking mode)
/// Thinking mode: set "think" in options to enable <think>...</think> prefix
use anyhow::{bail, Result};
use serde::{Deserialize, Serialize};
use std::time::Duration;
use tracing::warn;

pub const DEFAULT_MODEL: &str = "qwen3:8b-q4_k_m";
/// Dedicated embedding model — much smaller than the main LLM, CPU-only.
/// Run: `ollama pull nomic-embed-text`
pub const EMBED_MODEL: &str = "nomic-embed-text";
pub const MAX_RETRIES: u32 = 4;
pub const RETRY_BASE_MS: u64 = 500;

// ── Request / Response types ──────────────────────────────────────────────────

#[derive(Debug, Serialize)]
pub struct GenerateRequest {
    pub model: String,
    pub prompt: String,
    pub stream: bool,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub system: Option<String>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub options: Option<ModelOptions>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub context: Option<Vec<i64>>,
    /// Base64-encoded images for multimodal models.
    #[serde(skip_serializing_if = "Option::is_none")]
    pub images: Option<Vec<String>>,
    /// Qwen3 thinking mode — TOP-LEVEL request field (NOT an option). Ollama
    /// rejects `think` inside `options`. false = no <think> block (faster,
    /// better ReAct format compliance).
    #[serde(skip_serializing_if = "Option::is_none")]
    pub think: Option<bool>,
    /// Optional residency hint. `0` requests unload for the target model.
    #[serde(skip_serializing_if = "Option::is_none")]
    pub keep_alive: Option<u32>,
}

#[derive(Debug, Serialize, Clone)]
pub struct ModelOptions {
    #[serde(skip_serializing_if = "Option::is_none")]
    pub temperature: Option<f32>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub num_ctx: Option<u32>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub top_p: Option<f32>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub stop: Option<Vec<String>>,
    /// Qwen3 thinking-mode carrier. NEVER serialized into `options` — Ollama
    /// rejects it there ("invalid option provided"). The request builders lift
    /// this to the top-level `think` field of the request. Kept here so call
    /// sites can express intent in one place (e.g. `for_react` disables it).
    #[serde(skip_serializing)]
    pub think: Option<bool>,
}

impl Default for ModelOptions {
    fn default() -> Self {
        Self {
            temperature: Some(0.7),
            num_ctx: Some(32768),
            top_p: Some(0.9),
            stop: None,
            think: None,
        }
    }
}

impl ModelOptions {
    pub fn for_react() -> Self {
        Self {
            temperature: Some(0.3),
            num_ctx: Some(16384),
            top_p: Some(0.9),
            stop: Some(vec!["Observation:".to_string()]),
            think: Some(false), // disable thinking — hurts format compliance in tight ReAct loop
        }
    }

    pub fn for_reflection() -> Self {
        Self {
            temperature: Some(0.5),
            num_ctx: Some(8192),
            top_p: Some(0.95),
            stop: None,
            think: Some(true),
        }
    }

    pub fn for_evolution() -> Self {
        Self {
            temperature: Some(0.4),
            num_ctx: Some(32768),
            top_p: Some(0.9),
            stop: None,
            // Evolution prompts require strict structured output and must run
            // on coder-style local models that often reject thinking mode.
            think: Some(false),
        }
    }

    /// Single-shot focused-fix decode (THE FINDING, 2026-07-01). Mirrors the Python probe that
    /// beat the ReAct loop 0.30→0.667 (K=3, zero variance) on the frozen 8B by dropping the loop
    /// entirely: low temp for determinism, 8k ctx (whole small repo + verifier error fits),
    /// thinking OFF (we want the corrected file, not a monologue). See
    /// docs/2026-07-01-THE-FINDING-harness-artifacts.md.
    pub fn for_focused_fix() -> Self {
        Self {
            temperature: Some(0.2),
            num_ctx: Some(8192),
            top_p: Some(0.9),
            stop: None,
            think: Some(false),
        }
    }
}

#[derive(Debug, Deserialize)]
pub struct GenerateResponse {
    pub model: String,
    pub response: String,
    pub done: bool,
    #[serde(default)]
    pub context: Vec<i64>,
    pub prompt_eval_count: Option<u32>,
    pub eval_count: Option<u32>,
    pub eval_duration: Option<u64>,
}

impl GenerateResponse {
    pub fn tokens_used(&self) -> u32 {
        self.prompt_eval_count.unwrap_or(0) + self.eval_count.unwrap_or(0)
    }

    pub fn tok_per_sec(&self) -> f32 {
        match (self.eval_count, self.eval_duration) {
            (Some(toks), Some(ns)) if ns > 0 => toks as f32 / (ns as f32 / 1e9),
            _ => 0.0,
        }
    }

    /// Strip <think>...</think> block that Qwen3 emits in thinking mode.
    /// Returns (thinking: Option<String>, answer: String)
    pub fn split_thinking(&self) -> (Option<String>, String) {
        let resp = self.response.as_str();
        if let Some(start) = resp.find("<think>") {
            if let Some(end) = resp.find("</think>") {
                let thinking = resp[start + 7..end].trim().to_string();
                let answer = resp[end + 8..].trim().to_string();
                return (Some(thinking), answer);
            }
        }
        (None, resp.to_string())
    }
}

#[derive(Debug, Serialize, Deserialize, Clone)]
pub struct ChatMessage {
    pub role: String,
    pub content: String,
    /// Native tool calls the assistant requested (Ollama qwen3 tool-calling). Present only on
    /// assistant messages; echoed back verbatim when continuing the conversation.
    #[serde(skip_serializing_if = "Option::is_none", default)]
    pub tool_calls: Option<Vec<ToolCall>>,
    /// For a `tool`-role message: the tool whose result `content` carries (Ollama expects this).
    #[serde(skip_serializing_if = "Option::is_none", default)]
    pub tool_name: Option<String>,
}

impl ChatMessage {
    pub fn system(content: impl Into<String>) -> Self {
        Self {
            role: "system".to_string(),
            content: content.into(),
            tool_calls: None,
            tool_name: None,
        }
    }
    pub fn user(content: impl Into<String>) -> Self {
        Self {
            role: "user".to_string(),
            content: content.into(),
            tool_calls: None,
            tool_name: None,
        }
    }
    pub fn assistant(content: impl Into<String>) -> Self {
        Self {
            role: "assistant".to_string(),
            content: content.into(),
            tool_calls: None,
            tool_name: None,
        }
    }
    /// A `tool`-role message carrying the result of a tool the assistant called.
    pub fn tool(tool_name: impl Into<String>, content: impl Into<String>) -> Self {
        Self {
            role: "tool".to_string(),
            content: content.into(),
            tool_calls: None,
            tool_name: Some(tool_name.into()),
        }
    }
}

/// One native tool call from the model: `{"function": {"name": ..., "arguments": {...}}}`.
#[derive(Debug, Serialize, Deserialize, Clone)]
pub struct ToolCall {
    pub function: ToolCallFunction,
}

#[derive(Debug, Serialize, Deserialize, Clone)]
pub struct ToolCallFunction {
    pub name: String,
    /// Ollama returns arguments as a JSON object; some models emit a JSON string — callers normalize.
    pub arguments: serde_json::Value,
}

/// A tool offered to the model, OpenAI-style: `{"type":"function","function":{name,description,parameters}}`.
#[derive(Debug, Serialize, Clone)]
pub struct ToolSpec {
    #[serde(rename = "type")]
    pub kind: String,
    pub function: FunctionSpec,
}

#[derive(Debug, Serialize, Clone)]
pub struct FunctionSpec {
    pub name: String,
    pub description: String,
    /// JSON-schema object describing the tool's parameters.
    pub parameters: serde_json::Value,
}

impl ToolSpec {
    pub fn function(
        name: impl Into<String>,
        description: impl Into<String>,
        parameters: serde_json::Value,
    ) -> Self {
        Self {
            kind: "function".to_string(),
            function: FunctionSpec {
                name: name.into(),
                description: description.into(),
                parameters,
            },
        }
    }
}

#[derive(Debug, Serialize)]
pub struct ChatRequest {
    pub model: String,
    pub messages: Vec<ChatMessage>,
    pub stream: bool,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub options: Option<ModelOptions>,
    /// Top-level thinking-mode field (see GenerateRequest::think).
    #[serde(skip_serializing_if = "Option::is_none")]
    pub think: Option<bool>,
    /// Native tool specs offered to the model (Phase 2 native tool-calling). Omitted when None.
    #[serde(skip_serializing_if = "Option::is_none")]
    pub tools: Option<Vec<ToolSpec>>,
}

#[derive(Debug, Deserialize)]
pub struct ChatResponse {
    pub model: String,
    pub message: ChatMessage,
    pub done: bool,
    pub prompt_eval_count: Option<u32>,
    pub eval_count: Option<u32>,
}

impl ChatResponse {
    pub fn tokens_used(&self) -> u32 {
        self.prompt_eval_count.unwrap_or(0) + self.eval_count.unwrap_or(0)
    }

    /// Native tool calls the model requested this turn (empty if it answered in prose).
    pub fn tool_calls(&self) -> &[ToolCall] {
        self.message.tool_calls.as_deref().unwrap_or(&[])
    }

    pub fn split_thinking(&self) -> (Option<String>, String) {
        let content = &self.message.content;
        if let Some(start) = content.find("<think>") {
            if let Some(end) = content.find("</think>") {
                let thinking = content[start + 7..end].trim().to_string();
                let answer = content[end + 8..].trim().to_string();
                return (Some(thinking), answer);
            }
        }
        (None, content.clone())
    }
}

#[derive(Debug, Serialize)]
struct EmbedRequest {
    model: String,
    input: serde_json::Value,
}

#[derive(Debug, Deserialize)]
struct EmbedResponse {
    embeddings: Vec<Vec<f32>>,
}

#[derive(Debug, Deserialize)]
struct TagsResponse {
    models: Vec<ModelInfo>,
}

#[derive(Debug, Deserialize)]
struct PsResponse {
    models: Vec<PsModelInfo>,
}

#[derive(Debug, Deserialize)]
struct ModelInfo {
    name: String,
    #[serde(default)]
    size: u64,
    #[serde(default)]
    details: Option<ModelDetails>,
}

#[derive(Debug, Deserialize)]
struct ModelDetails {
    #[serde(default)]
    parameter_size: Option<String>,
}

#[derive(Debug, Deserialize)]
struct PsModelInfo {
    name: String,
    model: String,
    #[serde(default)]
    size_vram: u64,
    #[serde(default)]
    context_length: u32,
}

/// An installed Ollama model with its rough scale, for VRAM-aware selection.
#[derive(Debug, Clone)]
pub struct InstalledModel {
    pub name: String,
    pub params_b: f32,
    pub size_bytes: u64,
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct RuntimeModelStatus {
    pub name: String,
    pub model: String,
    pub size_vram_bytes: u64,
    pub context_length: u32,
}

impl RuntimeModelStatus {
    pub fn uses_gpu(&self) -> bool {
        self.size_vram_bytes > 0
    }

    pub fn matches_requested_model(&self, requested: &str) -> bool {
        model_names_match(requested, &self.name, &self.model)
    }

    pub fn processor_label(&self) -> &'static str {
        if self.uses_gpu() {
            "gpu"
        } else {
            "cpu"
        }
    }
}

/// Parse a parameter-size string like "8.2B" / "32B" / "1.5B" into billions.
fn parse_params_b(s: &str) -> Option<f32> {
    let t = s.trim().trim_end_matches(|c| c == 'B' || c == 'b').trim();
    t.parse::<f32>().ok()
}

fn normalized_model_name(name: &str) -> &str {
    name.trim_end_matches(":latest")
}

fn canonical_model_name(name: &str) -> String {
    normalized_model_name(name).to_ascii_lowercase()
}

fn model_names_match(requested: &str, loaded_name: &str, loaded_model: &str) -> bool {
    let requested = canonical_model_name(requested);
    let loaded_name = canonical_model_name(loaded_name);
    let loaded_model = canonical_model_name(loaded_model);
    requested == loaded_name || requested == loaded_model
}

// ── Client ────────────────────────────────────────────────────────────────────

pub struct OllamaClient {
    base_url: String,
    http: reqwest::Client,
    model: String,
}

impl OllamaClient {
    pub fn new(base_url: &str) -> Self {
        let http = reqwest::Client::builder()
            .timeout(Duration::from_secs(300)) // 5 min for long completions
            .connect_timeout(Duration::from_secs(10))
            .build()
            .expect("reqwest client build");

        Self {
            base_url: base_url.trim_end_matches('/').to_string(),
            http,
            model: DEFAULT_MODEL.to_string(),
        }
    }

    pub fn model(&self) -> &str {
        &self.model
    }

    pub fn base_url(&self) -> &str {
        &self.base_url
    }

    pub fn with_model(mut self, model: impl Into<String>) -> Self {
        self.model = model.into();
        self
    }

    /// Check if Ollama is reachable and our model is loaded.
    pub async fn health_check(&self) -> Result<bool> {
        let url = format!("{}/api/tags", self.base_url);
        let resp = self
            .http
            .get(&url)
            .timeout(Duration::from_secs(5))
            .send()
            .await?;

        if !resp.status().is_success() {
            return Ok(false);
        }

        let tags: TagsResponse = resp.json().await?;
        let loaded = tags
            .models
            .iter()
            .any(|m| model_names_match(&self.model, &m.name, &m.name));
        Ok(loaded)
    }

    /// List installed models with their rough scale (excludes embedding models).
    pub async fn installed_models(&self) -> Result<Vec<InstalledModel>> {
        let url = format!("{}/api/tags", self.base_url);
        let tags: TagsResponse = self
            .http
            .get(&url)
            .timeout(Duration::from_secs(5))
            .send()
            .await?
            .json()
            .await?;
        Ok(tags
            .models
            .into_iter()
            .filter(|m| !m.name.to_lowercase().contains("embed"))
            .map(|m| {
                let params_b = m
                    .details
                    .as_ref()
                    .and_then(|d| d.parameter_size.as_deref())
                    .and_then(parse_params_b)
                    .unwrap_or(0.0);
                InstalledModel {
                    name: m.name,
                    params_b,
                    size_bytes: m.size,
                }
            })
            .collect())
    }

    /// Pick the largest installed chat model. VRAM-aware by proxy: users only
    /// pull models their hardware can actually run, so "biggest installed" is
    /// "best the local machine can do." Professor X is one harness that scales
    /// across the whole local-model spectrum — 8B on a laptop, 70B on a workstation.
    pub async fn best_local_model(&self) -> Option<String> {
        let mut models = self.installed_models().await.ok()?;
        if models.is_empty() {
            return None;
        }
        models.sort_by(|a, b| {
            b.params_b
                .partial_cmp(&a.params_b)
                .unwrap_or(std::cmp::Ordering::Equal)
                .then(b.size_bytes.cmp(&a.size_bytes))
        });
        models.into_iter().next().map(|m| m.name)
    }

    /// Query the live Ollama runtime and report whether the selected model is
    /// actually resident on GPU or has silently fallen back to CPU.
    pub async fn runtime_model_status(&self) -> Result<Option<RuntimeModelStatus>> {
        Ok(self
            .runtime_models()
            .await?
            .into_iter()
            .find(|model| model.matches_requested_model(&self.model)))
    }

    pub async fn runtime_models(&self) -> Result<Vec<RuntimeModelStatus>> {
        let url = format!("{}/api/ps", self.base_url);
        let resp = self
            .http
            .get(&url)
            .timeout(Duration::from_secs(5))
            .send()
            .await?;
        if !resp.status().is_success() {
            bail!("ollama ps failed {}", resp.status());
        }
        let ps: PsResponse = resp.json().await?;
        Ok(ps
            .models
            .into_iter()
            .map(|m| RuntimeModelStatus {
                name: m.name,
                model: m.model,
                size_vram_bytes: m.size_vram,
                context_length: m.context_length,
            })
            .collect())
    }

    pub async fn evict_runtime_model(&self, model: &str) -> Result<()> {
        let url = format!("{}/api/generate", self.base_url);
        let req = GenerateRequest {
            model: model.to_string(),
            prompt: String::new(),
            stream: false,
            system: None,
            options: None,
            context: None,
            images: None,
            think: None,
            keep_alive: Some(0),
        };
        let resp = self
            .http
            .post(&url)
            .timeout(Duration::from_secs(20))
            .json(&req)
            .send()
            .await?;
        if !resp.status().is_success() {
            let status = resp.status();
            let body = resp.text().await.unwrap_or_default();
            bail!("ollama unload failed {status}: {body}");
        }
        Ok(())
    }

    /// Single-turn generate. Used for ReAct Thought generation.
    /// Retries up to MAX_RETRIES with exponential backoff.
    pub async fn generate(
        &self,
        prompt: &str,
        system: Option<&str>,
        options: Option<ModelOptions>,
    ) -> Result<GenerateResponse> {
        let think = options.as_ref().and_then(|o| o.think);
        let req = GenerateRequest {
            model: self.model.clone(),
            prompt: prompt.to_string(),
            stream: false,
            system: system.map(str::to_string),
            options,
            context: None,
            images: None,
            think,
            keep_alive: None,
        };

        self.generate_with_retry(&req).await
    }

    /// Multi-turn chat. Used for Reflexion and MARS reflection.
    pub async fn chat(
        &self,
        messages: Vec<ChatMessage>,
        options: Option<ModelOptions>,
    ) -> Result<ChatResponse> {
        let think = options.as_ref().and_then(|o| o.think);
        let req = ChatRequest {
            model: self.model.clone(),
            messages,
            stream: false,
            options,
            think,
            tools: None,
        };
        self.chat_with_retry(&req).await
    }

    /// Chat with native tool-calling: offers `tools` to the model and returns any `tool_calls`
    /// on the response message (Phase 2 — see docs/research/2026-06-20-phase2-native-toolcalling-plan.md).
    pub async fn chat_with_tools(
        &self,
        messages: Vec<ChatMessage>,
        tools: Vec<ToolSpec>,
        options: Option<ModelOptions>,
    ) -> Result<ChatResponse> {
        let think = options.as_ref().and_then(|o| o.think);
        let req = ChatRequest {
            model: self.model.clone(),
            messages,
            stream: false,
            options,
            think,
            tools: Some(tools),
        };
        self.chat_with_retry(&req).await
    }

    /// Embed a single text using `nomic-embed-text` (768-dim).
    /// Requires: `ollama pull nomic-embed-text`
    /// Falls back gracefully — callers should treat Err as "embedding unavailable".
    pub async fn embed(&self, text: &str) -> Result<Vec<f32>> {
        // Local ONNX embeddings first (no network/process hop, 768-dim). Falls
        // through to the Ollama HTTP path if the local embedder is unavailable.
        let owned = text.chars().take(2048).collect::<String>();
        if let Ok(Some(v)) =
            tokio::task::spawn_blocking(move || crate::local_embed::embed_one(&owned)).await
        {
            return Ok(v);
        }
        let req = EmbedRequest {
            model: EMBED_MODEL.to_string(),
            input: serde_json::Value::String(text.chars().take(2048).collect()),
        };
        let url = format!("{}/api/embed", self.base_url);
        let resp = self
            .http
            .post(&url)
            .json(&req)
            .timeout(Duration::from_secs(30))
            .send()
            .await?;
        if !resp.status().is_success() {
            bail!(
                "ollama embed failed {}: {}",
                resp.status(),
                resp.text().await.unwrap_or_default()
            );
        }
        let embed_resp: EmbedResponse = resp.json().await?;
        embed_resp
            .embeddings
            .into_iter()
            .next()
            .ok_or_else(|| anyhow::anyhow!("ollama embed: no embeddings in response"))
    }

    /// Embed a batch of texts in one API call.
    pub async fn embed_batch(&self, texts: &[&str]) -> Result<Vec<Vec<f32>>> {
        if texts.is_empty() {
            return Ok(Vec::new());
        }
        // Local ONNX batch first; fall back to Ollama HTTP on any failure.
        let owned: Vec<String> = texts
            .iter()
            .map(|t| t.chars().take(2048).collect())
            .collect();
        if let Ok(Some(v)) = tokio::task::spawn_blocking(move || {
            let refs: Vec<&str> = owned.iter().map(|s| s.as_str()).collect();
            crate::local_embed::embed_many(&refs)
        })
        .await
        {
            if v.len() == texts.len() {
                return Ok(v);
            }
        }
        let req = EmbedRequest {
            model: EMBED_MODEL.to_string(),
            input: serde_json::Value::Array(
                texts
                    .iter()
                    .map(|t| serde_json::Value::String(t.chars().take(2048).collect()))
                    .collect(),
            ),
        };
        let url = format!("{}/api/embed", self.base_url);
        let resp = self
            .http
            .post(&url)
            .json(&req)
            .timeout(Duration::from_secs(60))
            .send()
            .await?;
        if !resp.status().is_success() {
            bail!("ollama embed_batch failed {}", resp.status());
        }
        let embed_resp: EmbedResponse = resp.json().await?;
        Ok(embed_resp.embeddings)
    }

    /// Multimodal generate — describe or reason about one or more images.
    /// Images are read from disk and base64-encoded before sending.
    /// Uses the primary model (llama4:scout natively supports vision).
    /// Requires: `ollama pull llama4:scout`
    pub async fn vision_generate(
        &self,
        prompt: &str,
        image_paths: &[&str],
        system: Option<&str>,
    ) -> Result<GenerateResponse> {
        let mut images = Vec::new();
        for path in image_paths {
            let bytes = std::fs::read(path)
                .map_err(|e| anyhow::anyhow!("vision: could not read image {path}: {e}"))?;
            images.push(base64_encode(&bytes));
        }

        let req = GenerateRequest {
            model: self.model.clone(),
            prompt: prompt.to_string(),
            stream: false,
            system: system.map(str::to_string),
            options: Some(ModelOptions {
                temperature: Some(0.3),
                num_ctx: Some(16384),
                top_p: Some(0.9),
                stop: None,
                think: Some(false),
            }),
            context: None,
            images: Some(images),
            think: Some(false),
            keep_alive: None,
        };
        self.generate_with_retry(&req).await
    }

    async fn generate_with_retry(&self, req: &GenerateRequest) -> Result<GenerateResponse> {
        let url = format!("{}/api/generate", self.base_url);
        let mut delay_ms = RETRY_BASE_MS;

        for attempt in 0..MAX_RETRIES {
            match self.http.post(&url).json(req).send().await {
                Ok(resp) if resp.status().is_success() => {
                    return Ok(resp.json::<GenerateResponse>().await?);
                }
                Ok(resp) => {
                    let status = resp.status();
                    let body = resp.text().await.unwrap_or_default();
                    if attempt + 1 == MAX_RETRIES {
                        bail!("ollama generate failed {status}: {body}");
                    }
                    warn!(
                        "ollama generate attempt {}/{MAX_RETRIES}: {status}",
                        attempt + 1
                    );
                }
                Err(e) => {
                    if attempt + 1 == MAX_RETRIES {
                        bail!("ollama generate connection error: {e}");
                    }
                    warn!(
                        "ollama connection attempt {}/{MAX_RETRIES}: {e}",
                        attempt + 1
                    );
                }
            }

            tokio::time::sleep(Duration::from_millis(delay_ms)).await;
            delay_ms = (delay_ms * 2).min(16_000);
        }
        unreachable!()
    }

    pub fn model_name(&self) -> &str {
        &self.model
    }

    async fn chat_with_retry(&self, req: &ChatRequest) -> Result<ChatResponse> {
        let url = format!("{}/api/chat", self.base_url);
        let mut delay_ms = RETRY_BASE_MS;

        for attempt in 0..MAX_RETRIES {
            match self.http.post(&url).json(req).send().await {
                Ok(resp) if resp.status().is_success() => {
                    return Ok(resp.json::<ChatResponse>().await?);
                }
                Ok(resp) => {
                    let status = resp.status();
                    let body = resp.text().await.unwrap_or_default();
                    if attempt + 1 == MAX_RETRIES {
                        bail!("ollama chat failed {status}: {body}");
                    }
                    warn!(
                        "ollama chat attempt {}/{MAX_RETRIES}: {status}",
                        attempt + 1
                    );
                }
                Err(e) => {
                    if attempt + 1 == MAX_RETRIES {
                        bail!("ollama chat connection error: {e}");
                    }
                    warn!(
                        "ollama chat connection attempt {}/{MAX_RETRIES}: {e}",
                        attempt + 1
                    );
                }
            }

            tokio::time::sleep(Duration::from_millis(delay_ms)).await;
            delay_ms = (delay_ms * 2).min(16_000);
        }
        unreachable!()
    }
}

fn base64_encode(data: &[u8]) -> String {
    const TABLE: &[u8] = b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";
    let mut out = String::with_capacity((data.len() + 2) / 3 * 4);
    for chunk in data.chunks(3) {
        let b0 = chunk[0] as usize;
        let b1 = if chunk.len() > 1 {
            chunk[1] as usize
        } else {
            0
        };
        let b2 = if chunk.len() > 2 {
            chunk[2] as usize
        } else {
            0
        };
        out.push(TABLE[(b0 >> 2)] as char);
        out.push(TABLE[((b0 & 3) << 4) | (b1 >> 4)] as char);
        if chunk.len() > 1 {
            out.push(TABLE[((b1 & 15) << 2) | (b2 >> 6)] as char);
        } else {
            out.push('=');
        }
        if chunk.len() > 2 {
            out.push(TABLE[b2 & 63] as char);
        } else {
            out.push('=');
        }
    }
    out
}

#[cfg(test)]
mod tests {
    use super::{
        model_names_match, ChatMessage, ChatResponse, ModelOptions, RuntimeModelStatus, ToolSpec,
    };
    use serde_json::json;

    #[test]
    fn evolution_options_disable_thinking_for_coder_compatibility() {
        let opts = ModelOptions::for_evolution();

        assert_eq!(opts.think, Some(false));
        assert_eq!(opts.num_ctx, Some(32768));
    }

    #[test]
    fn chat_response_parses_native_tool_calls() {
        // Shape Ollama returns for qwen3 tool-calling.
        let raw = json!({
            "model": "qwen3:8b",
            "message": {
                "role": "assistant",
                "content": "",
                "tool_calls": [
                    {"function": {"name": "fs.read", "arguments": {"path": "lru.py"}}}
                ]
            },
            "done": true
        });
        let resp: ChatResponse = serde_json::from_value(raw).expect("deserialize");
        let calls = resp.tool_calls();
        assert_eq!(calls.len(), 1);
        assert_eq!(calls[0].function.name, "fs.read");
        assert_eq!(calls[0].function.arguments, json!({"path": "lru.py"}));
    }

    #[test]
    fn chat_response_no_tool_calls_is_empty_not_error() {
        let raw = json!({
            "model": "qwen3:8b",
            "message": {"role": "assistant", "content": "done"},
            "done": true
        });
        let resp: ChatResponse = serde_json::from_value(raw).expect("deserialize");
        assert!(resp.tool_calls().is_empty());
    }

    #[test]
    fn tool_spec_serializes_openai_function_shape() {
        let spec = ToolSpec::function(
            "fs.read",
            "read a file",
            json!({"type": "object", "properties": {"path": {"type": "string"}}}),
        );
        let v = serde_json::to_value(&spec).expect("serialize");
        assert_eq!(v["type"], "function");
        assert_eq!(v["function"]["name"], "fs.read");
        assert_eq!(
            v["function"]["parameters"]["properties"]["path"]["type"],
            "string"
        );
    }

    #[test]
    fn tool_role_message_carries_tool_name() {
        let m = ChatMessage::tool("fs.read", "file contents");
        let v = serde_json::to_value(&m).expect("serialize");
        assert_eq!(v["role"], "tool");
        assert_eq!(v["tool_name"], "fs.read");
        assert_eq!(v["content"], "file contents");
        // plain messages must not emit null tool fields
        let u = serde_json::to_value(ChatMessage::user("hi")).expect("serialize");
        assert!(u.get("tool_calls").is_none());
        assert!(u.get("tool_name").is_none());
    }

    #[test]
    fn runtime_status_reports_cpu_when_vram_zero() {
        let status = RuntimeModelStatus {
            name: "qwen3:8b-q4_K_M".to_string(),
            model: "qwen3:8b-q4_K_M".to_string(),
            size_vram_bytes: 0,
            context_length: 4096,
        };
        assert!(!status.uses_gpu());
        assert_eq!(status.processor_label(), "cpu");
    }

    #[test]
    fn runtime_status_reports_gpu_when_vram_nonzero() {
        let status = RuntimeModelStatus {
            name: "qwen3:8b-q4_K_M".to_string(),
            model: "qwen3:8b-q4_K_M".to_string(),
            size_vram_bytes: 5_928_255_488,
            context_length: 32768,
        };
        assert!(status.uses_gpu());
        assert_eq!(status.processor_label(), "gpu");
    }

    #[test]
    fn model_names_match_latest_suffix_and_base_name() {
        assert!(model_names_match(
            "qwen3:8b-q4_K_M",
            "qwen3:8b-q4_K_M:latest",
            "qwen3:8b-q4_K_M"
        ));
        assert!(model_names_match(
            "qwen3:8b-q4_K_M:latest",
            "qwen3:8b-q4_K_M",
            "qwen3:8b-q4_K_M"
        ));
        assert!(model_names_match(
            "qwen3:8b-q4_K_M",
            "qwen3:8b-q4_k_m:latest",
            "qwen3:8b-q4_k_m"
        ));
    }

    #[test]
    fn model_names_do_not_alias_different_sizes() {
        assert!(!model_names_match(
            "qwen3:8b-q4_K_M",
            "qwen3:14b-q4_K_M",
            "qwen3:14b-q4_K_M"
        ));
    }
}
