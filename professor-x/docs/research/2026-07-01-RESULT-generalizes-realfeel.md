# RESULT — the harness finding GENERALIZES (and is stronger) on the real-feel tier (2026-07-01)

Second, more realistic benchmark (real-feel: KVStore TTL, expression evaluator, ledger, LRU, token-bucket,
pagination, CSV scanner, run-length-encode, semver — 9 tasks). Same 3-way comparison.

| harness / model | real-feel pass | (hard set, for contrast) |
|---|---|---|
| ReAct loop (qwen3:8b) | **0.444 (4/9)** | 0.30 |
| focused-fix, qwen3:8b | **1.000 (9/9)** | 0.667 |
| focused-fix, deepseek-coder-v2:16b | **1.000 (9/9)** | 0.667 |
| ensemble | 1.000 (9/9) | 0.867 |

## Findings
- The core pattern (ReAct harness << minimal focused harness, SAME model) HOLDS on a second, more realistic
  benchmark — and the gap is LARGER: 0.444 -> 1.000. The ReAct loop was losing >HALF the model's capability
  on realistic tasks. NOT overfit to the 30 hard tasks.
- On real-feel BOTH models hit 9/9, so the ensemble is trivially 1.000 — the ENSEMBLE's extra value shows up
  on HARDER tasks (hard set 0.667 -> 0.867), where the two cheap models are complementary. Ensemble value is
  difficulty-dependent (one good model suffices on easy-ish tasks; complementarity matters on hard ones).

## Consolidated, generalized result
Across TWO benchmarks, changing ONLY the harness (ReAct loop -> minimal focused-fix) recovers a large chunk
of a frozen cheap model's real capability: real-feel 0.444->1.000, hard 0.30->0.667. Verifier-gated ensemble
of cheap complementary models adds more on the hard tier (->0.867). Deterministic, offline, $400 GPU, zero
training. Apparent small-model ceilings are largely HARNESS artifacts — now robust across 2 benchmarks.
