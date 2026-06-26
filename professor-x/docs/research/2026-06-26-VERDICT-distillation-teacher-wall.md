# VERDICT converging: the teacher wall on a 3060 (2026-06-26)

Phase-C finding + the honest structural picture for "make distillation beat stock."

## Phase-C teacher options, both blocked
1. **Real stronger teacher (qwen2.5-coder:32b):** smoke = **2735s (~46 min) for ONE MBPP task, and it
   FAILED it** (pass@1 0/1). Offloaded on 12GB it's ~190h for the failed-task set and doesn't even
   pass → **intractable.**
2. **On-policy self-distillation (the student's own passes):** p5 proved it RECOVERS adherence
   (made_edit 19%→50% as corpus 78→135) but CANNOT add capability (pass@1 flat 0.062 ≪ stock 0.30) —
   it can't exceed the student by construction.
3. **Gold-synthesis teacher (MBPP reference solutions):** the only CPU-tractable option left, BUT two
   structural risks: (a) clean off-policy traces erode adherence (the p3 failure mode), (b) MBPP gold
   teaches MBPP-specific solutions → **memorization, not transfer.**

## The deeper structural problem: train-distribution ≠ gate-distribution
The big tractable corpus (MBPP, 946) is a DIFFERENT distribution from the TGC gate (renamed FAMILY
anchors). Training on MBPP to lift a family-anchor gate is a transfer bet that likely fails. The
on-distribution data (families, ~44) is far too small to train on. So:
- enough data (MBPP) is off-distribution from the target gate,
- on-distribution data (families) is too small,
- a capable teacher (32b) is too slow,
- the student can't teach itself past its own ceiling.

## Honest convergence
Across 5 honest attempts (turn-1, distilled-clean, p3, p4, p5) + the 32b teacher wall, the evidence
strongly suggests **distillation that BEATS STOCK on a held-out gate is not reachable on a 3060-offline
setup.** The weights lever is data/compute-starved at this scale. This is not a recipe bug — the recipe
fixes (assistant-only mask, on-policy, EPOCHS=2) are all correctly in place.

## The one remaining tractable test (before declaring the verdict)
**gold-synth p6** = on-policy (adherence) + MBPP-gold teacher (capability), gated on BOTH held-out MBPP
renamed anchors (in-distribution: does distillation work AT ALL?) AND family anchors (transfer). Cheap
(CPU synth + ~40min train). Prior: likely improves in-distribution MBPP but fails family transfer.
- If it surprises and clears the family gate → distillation works.
- If it improves MBPP-held-out but not family → distillation works in-distribution but the GATE/target
  needs on-distribution data (reframes the goal, doesn't kill it).
- If neither → earned verdict: ship the moat (TGC gate + Living Verifier), distillation parked as
  hardware-blocked.

## The moat is intact regardless
TGC trust-gate (rejected 5 candidates honestly) + Living Verifier (codebook-growth + auto-minter) +
the 946-task offline benchmark are real, working contributions independent of the weights lever.

---
## UPDATE: 14b-coder teacher also intractable via the harness (2026-06-26)
qwen2.5-coder:14b (fits 12GB) smoke = **1274s (~21 min) for ONE task, also FAILED (0/1).** The
bottleneck isn't raw inference — it's the **agentic loop**: coder models aren't tuned for the ReAct/
native-tool format, so they thrash to max-steps. So BOTH teacher-via-harness paths (32b, 14b) are dead
on a 3060: you can't cheaply collect teacher trajectories by running a stronger model through the slow
multi-step harness. → **gold-synth is the only tractable teacher** (bypasses teacher inference; uses the
MBPP reference solutions we already have).

## Phase C launched: p6 = on-policy + gold-teacher
Combined corpus = 135 on-policy (adherence) + 400 gold-synth (capability) = 535 examples. Training p6
now. Gate plan: made_edit% + pass@1 on (a) held-out MBPP slice (in-distribution: did gold-teaching add
general capability?) and (b) family anchors (transfer). This is the last tractable distillation lever;
its result is the earned verdict either way.
