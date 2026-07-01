# RESULT — verifier-gated ensemble of cheap complementary models jumps the ceiling (2026-07-01)

Same minimal focused-fix harness, hard set. A single stronger model did NOT raise the ceiling — but two
cheap COMPLEMENTARY models under the verifier did.

| harness / model | hard-set pass |
|---|---|
| ReAct loop (qwen3:8b) | 0.30 (noisy) |
| focused-fix, qwen3:8b | 0.70 (K=1) / 0.667 (K=3, deterministic) |
| focused-fix, deepseek-coder-v2:16b (2.4B-active MoE, fits 12GB) | 0.667 |
| **focused-fix, VERIFIER-GATED ENSEMBLE (8B OR MoE)** | **0.867 (26/30) = 2.9x over ReAct** |

## Why: the two cheap models are COMPLEMENTARY
- MoE uniquely cracks what the 8B can't: hard_006 (deep-merge), 007 (multi-file mean), 008 (and/or
  precedence), 025, 028 — the SEMANTIC/algorithmic tasks.
- 8B uniquely cracks what the MoE can't: hard_013, 019, 024, 026, 029, 030.
- BOTH fail only 4: hard_001, 003, 005, 009 (the true residual — 4-file pricing pipeline, LRU, guess-the-
  constant, email logic). Robust: holds whether using the 8B K=1 (fail 9) or K=3 stable-fail (fail 10) set.

## The insight (openclaw-shaped extension)
A VERIFIER makes ensembling FREE: run several cheap local models, keep whichever output the verifier passes.
Neither model alone breaks 0.70; the ensemble hits 0.867. Both run on a $400 GPU (sequentially: 5.2GB + 8.9GB).
"Don't buy one bigger model — run two cheap complementary ones under the verifier." Combined with the harness
finding: ReAct 0.30 -> minimal-harness-ensemble 0.867 = 2.9x, all offline, on a 3060.

## CONFIRMED (2026-07-01)
MoE run#2 fails the EXACT same 10 tasks as run#1 (symmetric diff = []). Both models
are DETERMINISTIC with the minimal harness. Ensemble = 26/30 = 0.867, solid. Both-fail = {001,003,005,009}.

## (original caveat, now resolved)
0.867 is computed from K=1 runs (8B side is K=3-deterministic; MoE side is K=1 — its per-task stability is
being verified with a 2nd run). If MoE run-2 matches, 0.867 is solid. Even if a couple MoE-unique solves are
flaky, the complementarity (5 + 6 unique) makes a large ensemble lift near-certain.
