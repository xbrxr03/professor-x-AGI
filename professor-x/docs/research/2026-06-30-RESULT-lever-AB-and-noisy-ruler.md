# RESULT — Phase-1 lever A/B + a verify-the-ruler finding (2026-06-30)

Hard set (tasks_hard_full.json, 30), qwen3:8b-q4_K_M, K=1. OFF = e97af7d (pre-lever);
ON = trunk (edit-mechanics levers + honest synthesis gate, authoritative pass@1 unaffected by the gate).

| arm | pass@1 | made_edit |
|---|---|---|
| levers OFF | 0.333 (10/30) | 23/30 |
| levers ON  | 0.300 (9/30)  | 25/30 |

## Two findings
1. **No measurable lever lift on pass@1** (10 vs 9 = within noise). Levers raise made_edit (+2, their
   designed effect) but the 8B can't convert extra edits into CORRECT fixes → base-model correctness is the
   wall on hard tasks, not edit-mechanics. Consistent with "8B is the ceiling."
2. **THE RULER IS TOO NOISY AT K=1 (verify-the-ruler).** Only 6 tasks passed in BOTH runs; 3 passed
   ONLY-with-levers, 4 ONLY-without → **7 of ~13 passes flip between runs.** Per-task pass/fail is dominated
   by sampling stochasticity. K=1 on N=30 has a noise band ~±0.10 — so small harness/skill effects are
   UNMEASURABLE at K=1. **Mandate going forward: K>=3-5 same-config runs, report mean +/- CI, or grow N.**
   Establish the same-config noise floor BEFORE trusting any harness A/B (this is the M0 discipline applied
   to variance, not just to judge-trust).

## Implication for the paradigm bet ("define correctness, grow competence")
Static harness levers + 8B are stuck at a noisy ~0.30-0.33 ceiling. The "fail -> competent" demo must show
the self-improvement LOOP (skill-evolution vs the verifier) crossing this ceiling by MORE than the ~±0.10
K=1 noise floor — so the demo needs K-averaging (or a task with a large, unambiguous jump) to be credible.
The honest-eval gate (b4c246f) remains the real win from the lever integration.
