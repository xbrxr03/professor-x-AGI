# RESULT: p5 (on-policy @135) — corpus-scale RECOVERS adherence but NOT capability (2026-06-25)

Phase-B of PLAN_DISTILLATION_V2. Trained stock qwen3:8b on 135 of its OWN verified MBPP passes
(on-policy, raw-ReAct, assistant-only mask, EPOCHS=2). Served profx-distilled-p5 (stop-sanity PASS).
Measured made_edit% + pass@1 raw-ReAct on fam16 (same set p4 used). verify-the-ruler.

## Result (the made_edit ladder)
| model | corpus | made_edit% (fam16) | pass@1 |
|---|---|---|---|
| stock qwen3:8b | — | ~98% | ~0.30 (fam) |
| p3 (off-policy teacher SFT) | 78 teacher | 56–67% | 0.25 |
| p4 (on-policy) | 78 own | **19%** | 0.062 |
| **p5 (on-policy)** | **135 own** | **50%** | **0.062** |

## Two findings (both matter)
1. **Corpus-scale RECOVERS adherence:** made_edit 19%→50% as the corpus went 78→135. The
   corpus-saturation diagnosis was correct; more data restores the model's tool-driving/finish
   behavior (directionally toward stock's 98%).
2. **On-policy CANNOT recover capability:** pass@1 stayed flat at 0.062 (p4→p5) — far below stock
   ~0.30. This is expected and decisive: on-policy self-distillation trains on the student's OWN
   passes, so it can at best restore behavior the student already had; **it cannot exceed the
   student's own capability, so it can never beat stock pass@1.** More on-policy data would keep
   lifting made_edit toward 98% but leave pass@1 capped.

## Verdict: REJECT (gate), but the agenda is now decided
On-policy is the ADHERENCE lever, not the CAPABILITY lever. To BEAT stock (the whole point), the
distillation MUST inject capability the 8b lacks → **the teacher-frontier is required, not optional.**

## Next: Phase C — teacher-frontier (the capability lever)
- Collect qwen2.5-coder:32b CORRECT solutions on the MBPP tasks the 8b FAILS (the frontier), rendered
  as raw-ReAct trajectories (train==serve format).
- Train p6 = on-policy passes (adherence, scaled toward ~300+) + teacher-frontier (capability) +
  enough total volume to avoid small-corpus degradation.
- Gate: made_edit ≥0.90 AND TGC held-out pass@1 ≥ stock + MDE.
- Honest risk: 32b on a 3060 is slow (offloaded); and teacher traces erode adherence (p3) — mitigate
  with the on-policy adherence mix + small teacher fraction (DGPO-style: teacher only where 8b failed).
