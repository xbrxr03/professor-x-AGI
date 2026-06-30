# RESULT — behavior-keyed skill injection makes a frozen 8B reliable (2026-06-30)

The cleanest positive of the session. After the diagnose-first discipline caught that the earlier
grow-competence demo was INVALID (the hint wasn't firing due to a keying issue), a cleanly-keyed skill
(id=retryfix, sig=0) gives an unambiguous, K=8, far-above-noise crossing.

## Hard numbers (hard_015, qwen3:8b-q4_K_M, ~2 min/run)
| condition | pass | notes |
|---|---|---|
| 8B, NO skill | **3/8 (37.5%)** | flaky baseline |
| 8B + behavior-keyed skill (hint = agent's OWN captured fix) | **8/8 (100%)** | hint fired sim=1.00 every run |
| **qwen2.5-coder:14b, NO skill** | **0/4** | and **728-2168 s/attempt** (12-36 min) — intractable AND worse |

## What this overturns
- **"Edit-reliability is the wall (8B applies a shown fix 2/4)" was WRONG** — that came from the invalid
  demo where the hint never fired. With the skill firing, the 8B applies the fix **8/8**. Edit-reliability
  is fine when the skill is properly injected.
- **The big-model escape is definitively closed:** 14b is slower (12-36 min/attempt, offloads on the 3060)
  AND worse (0/4 vs the 8B's 3/8, 8/8-with-skill). A cheap model + the right scaffold beats the big model
  here, decisively, in one comparison.
- **The constrained-apply thesis is (for now) UNNECESSARY** for this case — the lever that worked is
  BEHAVIOR-KEYED SKILL INJECTION, not a structured edit interface. (Constrained-apply may still matter for
  harder tasks; parked, not pursued, since the simpler lever already crosses.)

## The proven lever (revised thesis)
"Define correctness -> grow competence" WORKS on the exact task: a frozen cheap model, given its OWN
verifier-passed fix as a behavior-keyed skill, becomes RELIABLE (3/8 -> 8/8), offline, no weights. The hint
is keyed by the rename-invariant FAILURE SIGNATURE, so the open question is TRANSFER.

## PENDING (decisive): held-out renamed variant
hard_015_variant (worker.py, different identifiers, same bug, same signature "0"). The skill shows the
ORIGINAL names; the agent must ADAPT. variant no-skill ~0. If variant-with-skill is high (>=6/8) -> the skill
GENERALIZES (real transferable competence, paradigm proof). If low -> memorization. Running K=8 now.
