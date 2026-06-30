# RESULT — E1 (clean, held-out): syndrome vs scalar fault-information (2026-06-30)

Re-measure fixing run-1's two flaws: (1) held-out corpus (34 renamed ANCHORS, not in signature_index),
(2) artifact control for near-injective syndromes. Syndrome = per-assert pass/fail vector of check.py
(sig_runner.py). Scalar = exit code (= fail on every red/pre-fix state). Ground truth = family (7).

## Numbers
| corpus | N | I(fam;scalar) | I(fam;failCount) | I(fam;syndrome) | perm p |
|---|---|---|---|---|---|
| held-out anchors | 34 | 0.000 (0%) | 0.542 (19%) | 2.795 (100%) | 0.119 (injective, N too small) |
| in-dist families | 34 | 0.000 | 0.542 (19%) | 2.795 (100%) | 0.125 |
| **POOLED** (fam+anchors) | 68 | 0.000 | 0.542 (19%) | 2.795 (100%) | **0.0000** |

**Artifact-free held-out test** (classify each anchor's family by nearest FAMILY syndrome, Hamming):
**100.0% (34/34)** vs chance 14.3%. Scalar-based: 14.3% (chance — all states red).

## Verdict: PREMISE CONFIRMED (cleanly), but NOT novelty.
- The scalar reward discards ~ALL fault-class information; the syndrome recovers it and it **generalizes
  rename-invariantly to held-out tasks** (100% nearest-syndrome classification, p=0.0000 pooled). Run-1's
  injectivity artifact is resolved: significance comes from cross-set syndrome REPETITION (renamed variants
  share a syndrome) — which is itself the meaningful signal, and the held-out classification is artifact-free.
- HONEST CAVEATS: (a) this is exactly what SBFL predicts and what our own 0.93 rename-invariance already
  showed — E1 confirms the PREMISE, it is not a novel result. (b) The 7 families are CURATED to be
  behaviorally distinct; 100% on them confirms rename-invariance but does NOT prove discrimination of
  NATURAL/uncurated faults. (c) N=34/68 is small.

## What this unblocks (the actual empirical-first program)
Premise is not dead → the empirical verifier-capacity-ceiling program proceeds:
- E2 (no-GPU): repeat on the NATURAL MBPP corpus (946 tasks) — does the syndrome discriminate uncurated
  faults, with bias-corrected MI on real N?
- E3 (GPU): the headline — does feeding the syndrome (vs scalar) actually RAISE the frozen-model
  SkillOpt ceiling? That curve (ceiling vs verifier readout-richness) is the unclaimed empirical first
  (2510.04399 flags "whether it hits limits in practice" as open). E1 confirms the readout HAS the bits;
  E3 tests whether the bits MOVE the ceiling.
