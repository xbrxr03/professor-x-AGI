# RESULT — E1: syndrome vs scalar fault-information (2026-06-30)

Premise test for Verifier-Capacity Amplification (see INVENTION-verifier-capacity-amplification.md).
N=34 buggy repo-fix states from signature_index.json. Ground truth: family (7), buggy_module (16).

| readout | I(family;·) | I(buggy_module;·) |
|---|---|---|
| scalar (any-fail) | 0.000 b (0%) | 0.000 b (0%) |
| fail-COUNT | 0.542 b (19%) | 1.371 b (35%) |
| full syndrome | 2.795 b (100%, perm p=0.12) | 3.881 b (100%, perm p=0.05) |

## Honest verdict: PREMISE SURVIVES, NOT YET NOVEL.
- ✅ Directional premise holds: scalar discards fault-info; even fail-COUNT (one integer) recovers
  19–35% of fault-class entropy the scalar throws away. Robust, low-cardinality.
- ⚠️ The "100%" is a small-N / near-injective artifact (33/34 unique syndromes ⇒ acts as a per-task ID;
  permutation p=0.12 for family = cannot reject "a random unique-ish code scores the same").
- ⚠️ Corpus is discriminative-by-construction (families designed for behavior-keyed retrieval) ⇒
  in-distribution, circular for a generalization claim.

## Two gaps E1 exposed (must close BEFORE any novelty claim or GPU spend)
1. PRIOR ART: spectrum-based fault localization (SBFL) + model-based diagnosis already compute
   I(fault; test-vector). The positive half of E1 ~ re-deriving SBFL. Novelty MUST be that recovering
   the bits MOVES A FROZEN AGENT'S CEILING (H3), which SBFL/2510.04399 do not address. Clear SBFL/MBD lit.
2. METHODOLOGY: bias-corrected MI (Miller–Madow / NSB), cardinality-matched null, and a HELD-OUT corpus
   (not the discriminative-by-construction families). Re-run E1 clean.

## Decision
Premise not hollow → proceed, but the result is a GO-WITH-CAVEATS, not a win. Next: (a) SBFL/MBD prior-art
sweep to carve the novelty boundary; (b) clean held-out MI re-measure; THEN H2 (does I translate to ceiling).
No fabricated headline — the syndrome "100%" is explicitly disclaimed.
