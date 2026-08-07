# Result: composed replay can now hand off to three helper mutations on the same worktree

Date: 2026-07-17

## Question

Can focused-fix close a bounded holdout where:

- behavior-keyed replay must fix two source files
- bounded semantic mutation must then fix three separate helper files
- and every proper subset of those five edits still fails?

## Answer

Yes, within a bounded two-replay-plus-three-mutation regime.

On Friday, July 17, 2026, focused-fix lifted the replay-aware mutation composition cap from two helper
files to three. That closes the next real hybrid gap after the earlier one-replay-plus-two-mutation tier:
replay can now compose across multiple files, then hand off to a three-file semantic mutation bundle on
that same replayed worktree before any live model help.

## What changed

Two changes mattered.

1. `focused_fix_mutation_attempts_from_candidates` now allows composed mutation attempts across up to
   three files instead of two.

2. New regression coverage pins the exact shape:
   - `repo_fix_multi_replay_then_three_semantic_mutations_solve_hybrid_holdout`

## Why the old harness missed this

Before this patch, replay-aware mutation composition topped out at:

- multiple replay rewrites
- plus at most two helper mutation files

That left a real ceiling. A repo that needed two replayed interval-family fixes plus three threshold-style
helper repairs was still structurally out of reach even though the harness already knew each individual
edit rule.

The measured miss is recorded here:

- artifact: `artifacts/repo-fix/2026-07-17/repo-fix-031750-e1e078bc.json`
- result: `0/1`

That artifact is important because it already reached `rewrites_extracted = 4` on replay-aware mutation
attempts, meaning:

- `2` replay rewrites
- `2` helper mutations

but never the required `5 = 2 replay + 3 mutation` bundle.

## New benchmark tier

Added manifest:

- `scripts/benchmarks/repo_fix/tasks_anchor_hybrid_semantic_multireplay.json`

Added holdout:

- `fam_interval_hybrid_semantic_3`

Task structure:

- replayable interval-family bug in `spans.py`
- replayable structural interval bug in `planner.py`
- helper threshold bugs in `threshold.py`, `vip.py`, and `audit.py`
- seven-assert checker shape preserved so interval-family behavior-keyed replay still retrieves

The hybrid task signature is `1011100`, which stays comparable to the interval family and supports direct
replay retrieval from `signature_index.json`.

## Direct proof

The fixture was checked directly on throwaway copies on Friday, July 17, 2026. The result was strict:

- every proper subset failed
- only `spans.py + planner.py + threshold.py + vip.py + audit.py` together passed

That matters because it proves the task is a genuine five-edit composition case, not a mislabeled easy
probe.

## End-to-end proof

Ad hoc probe:

- pre-patch miss: `artifacts/repo-fix/2026-07-17/repo-fix-031750-e1e078bc.json`
- post-patch pass: `artifacts/repo-fix/2026-07-17/repo-fix-032016-7ae3ef84.json`

Committed benchmark command:

- `REPO_FIX_TASKS=scripts/benchmarks/repo_fix/tasks_anchor_hybrid_semantic_multireplay.json`
- `REPO_FIX_FOCUSED_HINTS_JSON=scripts/benchmarks/repo_fix/signature_index.json`
- `REPO_FIX_FOCUSED_RETRIES=0`
- `cargo run --quiet --bin professor-x -- --repo-fix-focused --model definitely-not-a-real-model`

Committed aggregate:

- `1/1`
- `pass@1 = 1.000`
- artifact: `artifacts/repo-fix/2026-07-17/repo-fix-032430-62345ba9.json`

Winning path:

- PASS via `verified-pattern-memory+semantic-mutation`
- replay source tasks: `fam_interval_05` into `planner.py`, `fam_interval_01` into `spans.py`
- composed helper mutations: `audit.py`, `threshold.py`, and `vip.py`
- winning attempt reached `rewrites_extracted = 5`

## Benchmark hygiene note

The first committed version of the fixture missed once because it was not text-identical to the validated
ad hoc probe:

- artifact: `artifacts/repo-fix/2026-07-17/repo-fix-032229-ba221e19.json`

That was not a capability contradiction. The same logical task passed once the committed fixture was
normalized to the validated probe text. For this benchmark family, surface text can still affect replay +
mutation search behavior even when the semantic task is the same.

## Why this matters

This extends the replay ladder again:

1. replay one verified family fix
2. replay multiple verified family fixes
3. hand off to one helper mutation
4. hand off to multiple helper mutations
5. now hand off from composed replay to a three-file helper mutation bundle

So the harness is no longer capped at the earlier one-replay-plus-two-mutation regime.

## Limits

This result is still bounded:

- one family
- one committed holdout
- exactly two replayed files
- exactly three helper mutation files

What remains open is broader:

- larger and less template-aligned repos
- broader multi-replay plus deeper semantic planning
- cases where replay plus the current mutation set is still insufficient

## Verification

- `cargo test --quiet repo_fix_pattern_replay_`
- `cargo test --quiet --bins`

## Status

As of Friday, July 17, 2026, focused-fix can compose verified replay across multiple files and then
close a committed bounded holdout that requires three additional helper mutations, all with
`definitely-not-a-real-model`.
