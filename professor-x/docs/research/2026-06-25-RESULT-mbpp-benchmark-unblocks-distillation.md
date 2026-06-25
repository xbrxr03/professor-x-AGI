# RESULT: MBPP→repo-fix — a 946-task offline corpus that breaks the saturation wall (2026-06-25)

Phase-A of "make distillation work" (the data-blocked verdict's unblocker), adapted to the hard
constraints: **self-contained on the 3060 + internet, no renting, NO Docker.** SWE-Gym/R2E/SWE-bench
all need Docker-per-task → blocked here. MBPP is 974 real, diverse, self-contained Python tasks whose
tests run on plain `python3` → perfect offline fit.

## What was built
`distill/mbpp_to_repofix.py`: converts each MBPP task → a repo-fix fixture (buggy `solution.py` +
`check.py` from the test_list), planting a bug via the first behavior-changing mutation that goes red
(fallback: stub the function body), and **validating red→green offline** before keeping it. Gold
solutions are written to a sibling `mbpp_gold/` dir (NOT the agent-visible fixture dir — closes a
reward-hack leak where the agent could copy the reference). Timeouts are treated as red (a buggy
infinite loop is a fail, never crashes the run).

## Result
- **946 / 974 tasks kept** (validated red→green); 28 skipped (no breaking bug found). Bug kinds: 799
  stub-implement + 147 mutation-bug. Manifest: `scripts/benchmarks/repo_fix/tasks_mbpp.json`.
- **~21× the old 44-task benchmark.** This is the diverse, verified, OFFLINE corpus the 4 distillation
  strikes lacked (they failed on ~78 trajectories = corpus saturation). At ~35% 8b pass rate, one
  collection pass over 946 yields ~330 verified on-policy trajectories — finally above the overfit
  threshold (p4 overfit at 78).

## Status / next (running)
- Big on-policy collection in progress: qwen3:8b over all 946 (native tools) → verified trajectories
  accumulate in `artifacts/trajectories/2026-06-25/` (~10–16h; partial progress persists, appends).
- Then: curate → QLoRA train p5 (assistant-only mask, EPOCHS=2) → measure made_edit% (must beat p4's
  19% and approach stock) → TGC gate on held-out renamed anchors. Teacher-frontier (qwen2.5-coder:32b
  on the 8b's failures) is the capability booster if on-policy alone plateaus.
- This is the path where distillation can finally beat the base — all self-contained on the 3060.
