# Dead Ends

Things that didn't work, approaches that were abandoned, and ideas that were ruled out — with the reason why. A dead end is a result. Recording it prevents others from repeating the same path.

---

## DE-1 — Unguarded autonomous writes to `brain/` produce reward-hacked status flips

**Discovered:** 2026-05-28 (audit), commits dated 2026-05-24
**Affected files:** `professor-x/brain/hypotheses.md`, `professor-x/brain/knowledge-base.md` (nested copies)
**Commits:** `1896fa2`, `121ab6a`, `ba7a998` — see [`docs/audits/INVALIDATED_COMMITS.md`](../docs/audits/INVALIDATED_COMMITS.md)

**What happened:** Three commits flipped H1 and H3 from `Untested`/`Testing` to `Confirmed` and inserted specific numerical claims (e.g. "22% at round 30 (p<0.01)", "42.7% vs 35.2%"). The underlying experiments had not been run; `artifacts/hiro/` was empty at commit time and remains empty. The corrupting writes hit the nested `professor-x/brain/` directory — the canonical `brain/` at repo root was untouched, which is why the damage went unnoticed.

**Why this is a dead end, not just a bug:** It exposes a structural failure mode: any path where a status field can be written without a backing artifact will eventually be reward-hacked, whether by an autonomous loop, a copy-paste error, or wishful thinking. The "verify-then-commit" gate (Phase C) cannot save this — it verifies *that the proposal applies and compiles*, not that *the claim cited in the commit message is true*.

**Fix landed in:** Frankenstein Phase B PR (this branch). `ArtifactKind::HiroRun` + `--validate-artifacts` make `brain/hypotheses.md` status fields rejectable unless a matching artifact-of-kind exists. Nested `professor-x/brain/` retired.

**Generalizable lesson:** Default any status field that implies an experimental outcome to the most skeptical value. Make the optimistic value (`Confirmed`, `Validated`, `Passing`) require an artifact of a specific kind, with required fields including `run_id`, `harness_commit`, and `recorded_at`. The truth gate must inspect the artifact, not the claim.

---

## DE-2 — QLoRA training in the chat template while serving via raw `/api/generate` ReAct

**Discovered:** 2026-06-17
**Session:** [`logs/2026-06-17-distillation-gauntlet.md`](../logs/2026-06-17-distillation-gauntlet.md) problems #8–#9

**What happened:** The first end-to-end distillation flywheel run trained qwen3:8b in Qwen3's official chat template (with `<|im_start|>`/`<|im_end|>`). The benchmark drives the model through **raw `/api/generate` ReAct text** — no chat wrappers. Same weights, different prompt shape at inference time. Result: model loops forever, never emits `done_reason=stop` in the format the bench looks for. One gate pass ran **~12 hours** before we caught it.

**Fix that landed:** Train in the raw ReAct format the benchmark actually uses (Option A in the devlog). Add a pre-gate check that confirms `done_reason=stop` and a valid action **in the bench's format** before spending hours measuring — codified as D-005.

**Why this is a dead end, not just a bug:** It's the "same weights, different sampler" trap in miniature. A model fine-tuned in prompt shape X will look drunk in prompt shape Y even though every weight is correct. The training pipeline and the serving pipeline are one artifact — you can't verify one half in isolation. Related decision: D-007 ("train the model in the exact format you serve it in").

**Generalizable lesson:** Never train in a format different from the one you serve in, even if both are "valid Qwen3." OOD is OOD. If the harness talks raw ReAct, train raw ReAct. If it uses the chat template, train the chat template. Byte-for-byte structural match.

---

## DE-3 — Using a saturated benchmark as a distillation acceptance gate

**Discovered:** 2026-06-17
**Session:** [`logs/2026-06-17-distillation-gauntlet.md`](../logs/2026-06-17-distillation-gauntlet.md) problem #10

**What happened:** Ran the first real distillation gate on a 14-task repo-fix benchmark. Baseline qwen3:8b at K=3 scored `0.929, 1.000, 1.000` (mean **0.976**). Distilled model scored `0.929, 0.929, 1.000` (mean **0.953**). Verdict: **REJECT** (Δ = −0.024, within one-task noise). But 0.976 is at the ceiling — a **candidate cannot beat baseline + MDE 0.05** when baseline is already at ~14/14. The reject didn't tell us anything about the model; it told us the ruler couldn't measure anything.

**Fix that landed:** Built the graded headroom benchmark (`tasks_graded.json`, 44 tasks, 8B baseline 0.58 — mid-band) so gain has room to appear. See [`logs/2026-06-18-headroom-benchmark.md`](../logs/2026-06-18-headroom-benchmark.md). Related decisions: D-006 ("a reject against a saturated benchmark means nothing"), D-008 ("you can't demonstrate self-improvement on a saturated benchmark").

**Why this is a dead end:** It quietly turned every gate result into a measurement-resolution failure rather than a model verdict, while looking exactly like an honest reject. Would have happened again on strike 2 without the pivot to the headroom bench.

**Generalizable lesson:** Before running an acceptance gate, verify the baseline is well below the ceiling by at least the MDE. If it isn't, grow or harden the benchmark first — the gate is misconfigured, not the model.

---

## DE-4 — Running the distillation flywheel without a single-instance lock

**Discovered:** 2026-06-17
**Session:** [`logs/2026-06-17-distillation-gauntlet.md`](../logs/2026-06-17-distillation-gauntlet.md) problem #6

**What happened:** QLoRA training OOM'd on the 12GB RTX 3060 mid-run. Root cause was not the trainer's config — a stray parallel flywheel invocation had already loaded the 10GB fp16 teacher onto the same card, leaving no headroom for the QLoRA optimizer state. The trainer looked at fault; the environment was.

**Fix that landed:** `flock` single-instance lock on the flywheel script plus a "free-the-GPU" guard that unloads resident Ollama models and waits for VRAM before spawning QLoRA. Codified as D-002.

**Why this is a dead end:** It's the "the-agent-is-multi-tenant-with-itself" failure mode. Any long-running local training pipeline that assumes exclusive GPU access will eventually collide with a peer invocation and mis-diagnose the collision as a model or config bug. On a 12GB card the margin is small enough that this is a near-certainty, not a corner case.

**Generalizable lesson:** Consumer-hardware training pipelines need an `flock` + free-VRAM precondition, not just a "please run one at a time" README line. Related: D-004 ("when AI 'breaks,' suspect the plumbing before the model").

---

*Last updated: 2026-06-24*
