# THE FINDING — "Apparent small-model ceilings are harness artifacts" (2026-07-01)

The coherent contribution from the 2026-06-30/07-01 arc. Consolidates ~15 result docs into one thesis.
Both a paper skeleton (NeurIPS D&B-shaped) and the product thesis.

## One-line thesis
On a frozen sub-frontier local model (qwen3:8b, $400 GPU, deterministic verifier), **what looks like the
model's ceiling — and its run-to-run noise — is overwhelmingly the *harness*.** Changing ONLY the harness
took the SAME model from **0.30 (noisy, ±0.10)** to **0.667 (deterministic, zero variance)** on the same
hard benchmark: **~2.2× and noise eliminated, no weights, same GPU.**

## The evidence (chain of honest experiments)
1. **Every self-improvement lever we tried was null or memorization — and honest-eval caught each:**
   distillation shelved (weights), edit-mechanics levers null, self-report inflated 3× (synthesis-gate bug,
   fixed + confirmed), behavior-keyed skill = reliable on EXACT repeats (3/8→8/8) but **0/8 transfer**.
   Provisional (wrong) conclusion: "the 8B is the ceiling."
2. **The loop-isolated probe overturned it.** Same 8B, same transfer task: full agentic loop **0/8**, but
   model-only (hand it the file + principle, ask for the fix, no loop) **10/10**. The model could always
   reason; the ReAct loop (wrong-file localization, hash_edit thrash, fs.write corruption) was strangling it.
3. **Validated at scale.** A minimal "focused-fix" harness (files + verifier-failure → complete corrected
   file, parse-checked → verify → one focused retry) on the full hard set: **0.667 (20/30), K=3 zero
   variance**, vs the ReAct loop's 0.30 ±0.10. The harness caused BOTH the low score AND the noise.
4. **The residual is the model's REAL limit.** The 10 stable-fails are multi-file semantic / algorithmic /
   domain bugs (pricing pipeline, LRU eviction, recursive deep-merge, and/or precedence, guess-the-constant)
   — genuine hard reasoning, not harness noise.
5. **[pending] pass@K** (verifier-gated best-of-K — retries are free with a verifier) = the true achievable
   product number.

## Why it holds (mechanism)
The 8B's reasoning is adequate for localized fixes; it fails at *executing* inside a complex multi-turn loop
built for frontier models — it mislocalizes, thrashes, and corrupts free-form edits. A minimal, focused,
single/few-turn interaction (localization given, whole-file parse-checked output) removes those failure
modes and reveals the model's true capability — deterministically.

## Contributions
- **Methodology (the moat):** rigorous honest-eval for self-improving local agents — deterministic
  verifier, renamed held-out anchors, verify-the-ruler, refuse fake wins. It caught: a 3× inflated
  self-report, a demo whose skill never fired, "reliability" that was memorization, and a benchmark whose
  *noise* was a harness artifact. **Most claimed self-improvement is noise or memorization; a proper ruler
  catches it.**
- **Finding:** apparent small-model ceilings (and their noise) are largely harness artifacts; a minimal
  harness recovers ~2.2× on a $400 GPU.
- **Product:** a cheap-local coding agent that works because its harness FITS the model — "the model is
  already good enough; build a minimal harness." Runs offline on a 3060.

## Honest caveats
- One model, one benchmark family (repo-fix, small 1–4 file tasks). Focused-fix hands ALL files — fine here;
  large codebases need localization/retrieval (the lesson generalizes, the exact runner does not).
- Python few-turn runner, not yet the Rust harness. pass@1 K=1 vs K=3 both clean; effect ≫ noise.
- The 10 stable-fails are a real model limit — to exceed 0.667 needs stronger reasoning (tractable MoE) or
  harness support for the HARD class, not loop plumbing.

## Next (to make it real)
1. ✅ **pass@K** — 0.70 (21/30) pass@8; barely above pass@1 = residual is a real model limit, not flakiness.
2. ✅ **Ported focused-fix + ensemble into the Rust harness** (2026-07-02) as first-class modes:
   `--repo-fix-focused` + `REPO_FIX_ENSEMBLE_MODELS`. Rust reproduces BOTH findings: **0.733 (22/30)**
   single-model 8B (matches Python 0.667 K=3 within the K=1 band); **0.833 (25/30)** ensemble 8B+deepseek
   (vs Python 0.867) — deepseek rescued exactly 006/007/025, only 001/003/005/009 defeat both models.
3. ✅ **Write-up drafted** — full D&B paper at `docs/2026-07-02-PAPER-harness-artifacts-honest-eval.md`
   (harness-artifact finding + free-ensembling + honest-eval methodology, all with Rust-harness numbers).
