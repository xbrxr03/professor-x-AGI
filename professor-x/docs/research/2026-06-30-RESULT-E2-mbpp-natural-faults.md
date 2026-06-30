# RESULT — E2: does the syndrome premise survive on NATURAL faults? (2026-06-30)

E1 confirmed the premise on 7 CURATED families (rich 6-bit syndromes, 100% held-out). E2 stress-tests it on
the natural 946-task MBPP corpus. Ground truth = `bug_kind` (stub 799 / mutation 147). Syndrome = per-assert
pass/fail vector of each task's check.py (943/946 computed).

## The structural facts (the finding)
- **Natural check.py = 3 asserts, always.** Syndrome width = 3 bits everywhere (MBPP standard).
- **H(syndrome) = 0.785 bits** total (vs the curated families' 2.8 bits). Natural verifiers are INFO-THIN.
- **838/943 (89%) of failing tasks share the IDENTICAL syndrome `000`** (all 3 asserts fail). Only 7
  distinct patterns; the syndrome is nearly CONSTANT.
- **The PATTERN adds nothing over the COUNT:** I(bug;syndrome)=0.318 = I(bug;failCount)=0.318. The full
  3-bit pattern carries no more than "how many asserts failed."

## Numbers
| readout | I(bug_kind; ·) | bug_kind accuracy |
|---|---|---|
| scalar (fail) | 0.000 (0%) | 84.7% (majority) |
| fail-count | 0.318 (51.6%) | — |
| full syndrome | 0.318 (51.6%) | 94.6% (+9.9 pts) |

## Verdict: the binary-syndrome "free capacity" lever EVAPORATES on natural tasks.
- On curated families the scalar discarded ~2.8 free bits (100% classification). On natural MBPP it discards
  ≤0.785 bits, 89% of tasks are syndrome-identical, and the pattern = the count. The huge E1 gap was an
  artifact of RICH, hand-designed multi-assert checks — NOT a property of natural test suites.
- There IS a small real signal (+9.9 pts on the coarse 2-class bug_kind), but it's thin and count-driven.
- To get rich syndromes on natural tasks you must ADD discriminative asserts = SBFL test generation (claimed,
  costs compute) — NOT free. The genuinely rich channel on natural tasks is the error TEXT/stderr = RLRF
  (claimed). Either way the "free" disappears.

## Decision: do NOT spend GPU on E3 (ceiling-vs-binary-syndrome) for natural tasks.
E2 has largely pre-falsified the headline hypothesis CHEAPLY: feeding the binary syndrome instead of the
scalar cannot move the ceiling much when the syndrome ≈ the scalar (89% identical). The empirical
verifier-capacity-ceiling "first" would, on natural data, show a near-FLAT curve for the binary readout —
an honest but weak result. Two no-GPU experiments bounded the invention before any GPU spend (verify-the-
ruler working as intended). Net: the verifier-capacity amplification program is BOUNDED — rich on curated
benches, negligible on natural test suites. Redirect to the de-risked levers (Phase 1-2).
