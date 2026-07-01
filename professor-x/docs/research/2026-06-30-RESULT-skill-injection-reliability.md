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

## TRANSFER VERDICT (2026-06-30): MEMORIZATION, not generalization
| condition | pass | |
|---|---|---|
| hard_015 (exact) + skill | 8/8 | reliable |
| **variant (renamed) + skill** | **1/8** | hint fired 8/8 sim=1.00, but does NOT transfer |

The skill encodes the LITERAL correct file (retry.py). It nails the exact task (basically copy-the-answer)
but the 8B cannot ADAPT it to the renamed variant (worker.py / loop / budget). 1/8 ~ no transfer above the
~0 no-skill baseline. CAVEAT: the hint names the ORIGINAL file (retry.py), which does NOT exist in the
variant, so it is mildly MISLEADING for the variant — part of the 1/8 may be that confound, not pure
inability. Either way the file-copy skill does not generalize out of the box.

## Honest synthesis of the demo arc
- POSITIVE: behavior-keyed skill injection makes a frozen 8B RELIABLE on EXACT repeat tasks (3/8 -> 8/8).
  The grow-competence loop mechanism works; the earlier negative was an invalid (non-firing) demo.
- NEGATIVE: it MEMORIZES (file-copy), it does NOT generalize (1/8 on a renamed variant). The 8B can copy a
  shown answer but cannot do the analogical adaptation reliably.
- So "define correctness -> grow competence" via THIS mechanism = a MEMORY of exact verified fixes (Voyager-
  style, useful for recurring exact problems), NOT transferable domain competence. The openclaw-scale
  "grows general competence" claim is NOT validated by this experiment.

## Concrete next experiment (the real test of generalization)
Distill a PATTERN/PRINCIPLE skill instead of a literal file: e.g. "off-by-one in a bounded retry loop:
`range(N-1)` should be `range(N)`" (filename- and identifier-agnostic). If a pattern-skill transfers to the
renamed variant (>= ~6/8) -> THAT is generalizable competence and the paradigm's real proof. If a pattern
skill ALSO fails to transfer -> the 8B's analogical-transfer is the wall, and generalization needs a stronger
model (intractable here) or a different mechanism. This is the decisive follow-up; cheap to run.

## PATTERN-SKILL transfer (2026-07-01): 0/8 — analogical transfer is the 8B's hard wall
Injected the PRINCIPLE (filename/identifier-agnostic: "range(N-1)->range(N) in a bounded loop") instead of
the literal file. Results:
| skill type | exact (hard_015) | renamed variant |
|---|---|---|
| file-copy (literal correct file) | 8/8 | 1/8 |
| PATTERN (explicit principle) | 3/4 | **0/8** (fired 8/8) |

DECISIVE: even given an explicit, correct, general principle — with the hint firing every run — the 8B
applies it to renamed code 0/8. It CANNOT do analogical transfer. Skill-injection = MEMORIZATION only.

## FINAL VERDICT on "grow competence" (this hardware)
- WORKS: behavior-keyed skill injection makes a frozen 8B reliable on EXACT recurring tasks (3/8->8/8).
- FAILS: generalization. Neither file-copy (1/8) nor explicit principle (0/8) transfers to a renamed variant.
  The 8B's analogical transfer is a hard wall; 14b is intractable (0/4 @ 12-36min). So the openclaw-scale
  "grows GENERAL competence on a $400 GPU" claim is FALSIFIED on this hardware.
- What is REAL and demonstrated: an agent that remembers verified fixes and re-applies them reliably to
  EXACT recurring problems (a verified-fix memory / Voyager-for-repeats). Narrower than the vision, but real.
