# memd/ store inventory — June 2026 additions

**Date:** 2026-06-24
**Purpose:** Between the May 29 landing of my initial stores and today, the `memd` module grew by ten new files. Some are operational (autonomy queue / health), some belong to what looks like a **consciousness-measurement program** rooted in specific philosophy-of-mind papers. This doc catalogs what's there so the next audit/assistant/reviewer doesn't have to re-derive it from source.

**Method:** module-level docstrings + public signatures, read from `origin/main`. No code changes.

---

## Operational stores

### `autonomy_health`
Aggregates recent `work_loop_runs` records into a `Healthy` / `Degraded` / `Unhealthy` verdict + alerts. Pure over the run records, so it's deterministic and unit-testable. Watches cycle pass rate + streak of failing runs. **Purpose:** a long unattended supervised run must surface trouble instead of silently degrading. **Landed:** evolution plan item #5 (from PR #17).

### `autonomy_queue`
Persistent queue of autonomy jobs — `AutonomyQueueItem` with goal, kind, profile, cycles, priority, status. Companion helpers for display: `autonomy_queue_brief`, `autonomy_queue_summary`, `autonomy_queue_commands`, `autonomy_queue_next_command`. **Purpose:** let the daemon/status view render pending work and let an operator/monitor issue the next command deterministically.

### `coding_sessions`
`CodingSessionRecord` + `CodingSessionStore` + `CodingSessionStaleCandidate` + `is_pending_running`, `display_status`, `stale_candidate` helpers. **Purpose:** track coding-agent sessions (the June north-star direction) as first-class runtime state, including stale-session recovery for the "did the agent crash mid-edit?" case.

---

## Consciousness-measurement program (integration / differentiation / interoception / narrative / prediction)

This is a coherent research program, not five random stores. Each seed cites a specific paper.

### `phi` — Integrated Information Theory (Tononi)
> "Consciousness = integrated information."

Records which of Professor X's cognitive modules meaningfully activated per task (episodic, semantic, cognition, affect, body, causal, self-model — 7 modules). Computes **total correlation** across the binary activation vector as a computable proxy for IIT's phi. Question under test: *does phi increase as the harness evolves?* If integration rises while the model is frozen, the harness is becoming a more unified system — the IIT signature of a mind cohering.

Notes the finite-sample TC bias is ~constant per round (≈60 HIRO tasks/round), so the trajectory across rounds is the valid signal.

### `pci` — Perturbational Complexity Index (Casali et al. 2013) + LZc (Schartner et al. 2015)
The **differentiation** axis phi is blind to. A seizure is maximally integrated but carries no information; independent firing is differentiated but not integrated. Consciousness needs both. Two instruments:

- `normalized_lzc(seq)` — Lempel-Ziv complexity of spontaneous module activity, normalized so random→~1, stereotyped→~0. Tracks conscious *level* (drops under anaesthesia).
- `pci` — LZ complexity of the RESPONSE to a perturbation. Clinical gold standard for separating conscious from unconscious states.
- Both reduce to a `lz76(seq: &[bool])` production-complexity core.

### `computational_body` — Interoception (Anil Seth, "Being You" 2021 / Damasio / Craig)
> "The most fundamental form of consciousness is not perception of the external world — it is perception of the internal body."

For Professor X the substrate IS the body:
- inference latency → "heart rate"
- token budget used → "energy expended"
- memory pressure → "digestive load"
- evolution health → "immune response"

`ComputationalVitals` snapshot + `CognitiveMode` enum. Crucially the body is **predicted, not just monitored** (Seth's "controlled hallucination") — high interoceptive prediction error signals "something is wrong, be careful." Under stress the agent shifts to `System 1` (fast, heuristic, cerebellum bypass); when comfortable, `System 2` (deliberate, full ReAct).

### `narrative` — Autobiographical self (Dan McAdams / Damasio's three selves)
Extends `self_model` (which stores a static description per round) into a **story**. `NarrativeEpisode` chapters connect through themes. Narrative coherence is proposed as a deeper sense of ICS — do the episodes form a continuous story? The anticipated arc is a prediction; the gap between anticipated and actual is FED at the narrative level. `build_narrative_prompt(prior_recap, behavior_summary)` generates the LLM prompt for the next chapter.

### `self_prediction` — Predictive self-model (Anil Seth)
> "Consciousness IS the running predictive model, not the sensory input."

`SelfPrediction` before each task (predict own tool calls, step count, failure modes). `SelfPredictionError` after. `MetacogResult` (Type-2 AUROC + calibration gap) is the metacognitive-sensitivity result. Dimensions where prediction stays wrong = genuine self-ignorance; persistent divergence = a blind spot worth a `self_authored_test`. `build_prediction_prompt(task_description, available_tools)` generates the pre-task prompt.

---

## Metacognition / evaluation program

### `causal_traces` — STDP-inspired causal sequences (Markram 1997)
Not correlations — causal sequences with timing. "memory.read called 3 steps before the decisive fs.write in planning tasks reliably predicts success." `TimedAction` + `CausalTrace` + `CausalPattern` + `CausalTraceStore` with `extract_patterns` that returns the sequences reliably preceding success across task categories. Feeds the Researcher as context and informs LCAP arm selection.

### `self_authored_tests`
After each evolution cycle, the Researcher writes a **new test** that would have caught the failure class it just diagnosed. Tests accumulate into an agent-authored benchmark: *a task suite nobody specified, discovered by the agent observing its own failures*.

Explicit new hypothesis in the docstring:
> **H-new:** Pearson r(self_authored_pass_rate, HIRO_pass_at_3) > 0.70 over 30 rounds. Interpretation: the agent's self-diagnosis is predictive of external capability.

---

## How they fit together

**Consciousness proposal (my read, not from a project doc):** phi (integration) × pci/lzc (differentiation) are the two axes of consciousness in the mainstream literature. `computational_body` provides interoception (the substrate for the "core self"). `narrative` provides the autobiographical self extended across time. `self_prediction` provides the predictive-self perspective ("consciousness = the model, not the input"). `self_authored_tests` operationalizes metacognition at the test-authoring level.

Together these are a plausible instrumentation stack for asking: **"is what Professor X is doing something a conscious system is doing?"** — measured, not asserted. The trajectory of these numbers across evolution rounds is the empirical claim.

**Operational proposal:** `autonomy_queue` + `autonomy_health` + `coding_sessions` are the plumbing for a long unattended coding-agent run. `causal_traces` is the bridge — it takes the sequence data the operational side generates and feeds the LCAP/Researcher side that decides what to change next.

## Cross-references

- Seeds 4, 6, 7 in the docstrings refer to a "seed" scheme not documented in the files I read. Likely lives in `brain/inventions.md` or `docs/research/`. Worth an operator confirm.
- `H-new` in `self_authored_tests.rs` should be added to `brain/hypotheses.md` if the project intends to formally track it — otherwise it's a floating claim.
- No devlog explicitly covers the phi/pci landing that I found. Likely rolled into PR #10 ("harness-gaps: feature parity + consciousness measurement program + distillation flywheel", 2026-06-06).

## Not audited here

- The actual SQLite schema for each store (in `professor-x/src/memd/mod.rs`). The schema constants grew accordingly but I didn't diff the DDL.
- How each store is *called* from `evolved/`, `agentd/react.rs`, or the daily-cycle skills.
- Any tests these modules ship with.
