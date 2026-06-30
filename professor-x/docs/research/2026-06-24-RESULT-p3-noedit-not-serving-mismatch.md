# RESULT: p3 no-edit is NOT a train/serve format mismatch — it's genuine (2026-06-24)

Phase-3 diagnosis follow-up. While prepping the on-policy retrain I found a plausible cheap cause and
tested it before committing to a retrain. Applied: verify-the-ruler, adversarial-self-review.

## The hypothesis (the cheap-fix candidate)
`distill/train_qlora.py` trains p3 on **raw ReAct text** (`Thought:`/`Action:` via `/api/generate`,
assistant-only loss mask, EPOCHS=2 — the recipe fixes ARE in place). But the TGC gate evaluates with
`PROFESSOR_X_NATIVE_TOOLS=1` (native `/api/chat` tool_calls). A model trained to emit raw ReAct, then
served in native-tools mode, could emit text the native parser ignores → no tool call → **no edit**.
If true, the fix is a serving-mode change, not a retrain.

## Test
Ran p3 on 10 family tasks in **raw ReAct mode** (`NATIVE_TOOLS` off — matches its training) and read
`made_edit%` from the bench artifact. Compared to p3's native made_edit (67% over 48 families).

| p3 serving mode | made_edit | pass@1 |
|---|---|---|
| native tools (gate, 48 fam) | 67% | 0.25 |
| **raw ReAct (10 fam, matched to training)** | **60%** | **0.20** |

## Verdict: hypothesis FALSIFIED
Raw mode did **not** recover made_edit toward stock's ~98% — it stayed ~60% (≈ its native 67%). If the
serving mode were the cause, raw would have jumped. It didn't. **The no-edit / eroded-adherence is
genuine to the distilled p3, not a serving-mode artifact.** (Caveat: n=10 raw vs 48 native; a same-10
native run would tighten it, but raw clearly did not jump — the direction is unambiguous.)

## Implication
The cheap serving fix is out → **the on-policy retrain is necessary** (confirms the DEEPDIVE
direction). Also notable: the harness *records* trajectories as raw ReAct text even when serving native
tools, so the on-policy corpus format is consistent with `train_qlora.py` (no conversion needed).

## Next (running)
Decisive Phase-3 experiment: build a **pure qwen3:8b** on-policy corpus (its OWN verifier-passed
trajectories, families + hard, 2 passes), curate, QLoRA-train p4-onpolicy, and measure whether
on-policy **preserves made_edit%** (deep-dive prediction P-A: 0.67 → ≥0.90) where off-policy
teacher-trace SFT eroded it. Then the TGC gate for pass@1. Collection in progress.
