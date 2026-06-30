# RESULT — "grow competence" demo: honest NEGATIVE (2026-06-30)

First end-to-end run of the paradigm loop (explore->distill->gate->measure): frozen qwen3:8b, hard_015
(reachable 3/8), distill the agent's OWN captured fix into a behavior-keyed skill (signature_index),
re-test on the task + a held-out RENAMED variant. K=4/cell. signature_index backed up + restored (clean).

## The four numbers
| cell | result |
|---|---|
| hard_015 BEFORE (no skill) | 1/4 |
| hard_015 AFTER (skill on)  | 2/4 |
| variant BEFORE (no skill, unseen) | 0/4 |
| variant AFTER (skill on)   | 1/4 |

## Verdict: REJECT (no clean crossing, no transfer) — caught by the built-in honest gate.
- All lifts (1->2, 0->1) are WITHIN the K=4 noise floor (consistent with the 3/8 stochastic baseline). NOT real.
- Striking: even with the hint literally showing the correct retry.py, hard_015 passes only 2/4. The 8B
  cannot reliably APPLY a fix it is shown -> the wall is EDIT-RELIABILITY, not knowledge (consistent with
  the lever A/B: made_edit up, pass flat).
- Behavior-keyed skill injection (Atlas already flagged "marginal pass@1, within noise") does NOT produce a
  fail->competent crossing on the 8B.

## Honest implication for the paradigm
"Define correctness -> grow competence" is NOT disproven, but its SIMPLEST instantiation (distill the fix,
inject as a retrieval hint) FAILS on the 8B: the model can't reliably use the skill. A real demo would need
either (a) a mechanism that improves edit-APPLICATION reliability (not just supplies the answer), (b) more
samples/K to detect a smaller real effect (current K too noisy), or (c) a stronger model / different task
where the skill is reliably usable. The verify-the-ruler gate + the held-out variant did their job: no fake GIF.
