# Result: replay can now compose with multiple semantic mutations on the same worktree

Date: 2026-07-17

## Question

Can focused-fix close a holdout where:

- behavior-keyed replay can fix one family bug
- bounded semantic mutation can fix two different helper bugs
- but every proper subset of those edits still fails?

## Answer

Yes, within a bounded one-replay-plus-two-mutation regime.

On Friday, July 17, 2026, focused-fix gained bounded composed mutation attempts on top of the replay
snapshot. After a verified-pattern replay gets a repo closer but still leaves it red, the harness can now
try compatible mutation bundles across up to two helper files on that same replayed worktree before
rolling the replay back.

The committed proof manifest `scripts/benchmarks/repo_fix/tasks_anchor_hybrid_semantic_composed.json`
passed `1/1` with model `definitely-not-a-real-model`, retries `0`, and replay sourced directly from
`scripts/benchmarks/repo_fix/signature_index.json`.

## What changed

Three changes mattered.

1. Mutation candidates are no longer evaluated only one file at a time. Focused-fix now builds bounded
   composed mutation attempts from compatible candidate rewrites.
   Relevant helper:
   - `focused_fix_mutation_attempts_from_candidates`

2. Both the product repair path and the benchmark path now apply those composed mutation attempts on top
   of a replay snapshot before restoring the original shortlisted files.
   Relevant paths:
   - `run_focused_repo_fix`
   - `repo_fix_focused_measure`

3. Standalone mutation fallback also uses the same bounded composed-attempt builder instead of only
   single-file mutations.

New regression coverage:

- `repo_fix_pattern_replay_then_composed_semantic_mutations_solve_hybrid_holdout`

## Why the old harness missed this

Before this patch, the replay-aware mutation layer was real but still too narrow:

- replay could hand off into mutation on the same worktree
- but each mutation try only touched one file at a time

That left a real ceiling: a repo that needed one replayed family fix plus two helper threshold repairs
was still structurally out of reach even though the harness already knew how to make all three edits in
isolation.

The measured miss is recorded here:

- artifact: `artifacts/repo-fix/2026-07-17/repo-fix-030204-3b79cdd9.json`
- result: `0/1`

Inference from the artifact: retrieval was already good enough to replay `fam_interval_01` into
`spans.py`, and the mutation rules already knew how to repair both helper files, but the harness never
applied the two helper mutations together on the replayed state.

## New benchmark tier

Added manifest:

- `scripts/benchmarks/repo_fix/tasks_anchor_hybrid_semantic_composed.json`

Added holdout:

- `fam_interval_hybrid_semantic_2`

Task structure:

- replayable interval-family bug in `spans.py`
- helper threshold bug in `threshold.py`
- second helper threshold bug in `vip.py`
- seven-assert checker shape preserved so behavior-keyed replay still retrieves the interval family

The hybrid task signature is `1011110`, which stays close enough to the interval source signature
`1011111` for replay retrieval.

## Direct proof

Benchmark command:

- `REPO_FIX_TASKS=scripts/benchmarks/repo_fix/tasks_anchor_hybrid_semantic_composed.json`
- `REPO_FIX_FOCUSED_HINTS_JSON=scripts/benchmarks/repo_fix/signature_index.json`
- `REPO_FIX_FOCUSED_RETRIES=0`
- `cargo run --quiet --bin professor-x -- --repo-fix-focused --model definitely-not-a-real-model`

Aggregate:

- `1/1`
- `pass@1 = 1.000`
- artifact: `artifacts/repo-fix/2026-07-17/repo-fix-031023-914d338e.json`

Winning path:

- PASS via `verified-pattern-memory+semantic-mutation`
- replay source: `fam_interval_01`
- replay target: `spans.py`
- helper mutation targets: `threshold.py` and `vip.py`

The earlier end-to-end `/tmp` probe also flipped the same night:

- pre-patch miss: `artifacts/repo-fix/2026-07-17/repo-fix-030204-3b79cdd9.json`
- post-patch `/tmp` proof: `artifacts/repo-fix/2026-07-17/repo-fix-030850-c517d38b.json`

## Direct fixture proof

The committed fixture was also checked manually on throwaway copies on Friday, July 17, 2026:

- baseline: FAIL
- replay-only: FAIL
- `threshold.py` only: FAIL
- `vip.py` only: FAIL
- replay + `threshold.py`: FAIL
- replay + `vip.py`: FAIL
- `threshold.py` + `vip.py`: FAIL
- replay + `threshold.py` + `vip.py`: PASS

That matters because it proves this is a genuine composition case. Replay plus one mutation is not
enough, and two mutations without replay are not enough either.

## Why this matters

This closes the next architecture gap in the replay ladder:

1. retrieve a behaviorally matching verified fix
2. replay it into the localized target
3. verify and observe the remaining failure
4. compose multiple bounded semantic mutations on top of that replayed near-solution

So replay is no longer limited to:

- replay alone
- replay plus one helper mutation

The harness can now close a bounded tier where replay has to hand off to more than one semantic edit on
the same worktree with no live model help.

## Limits

This result is still bounded:

- one committed holdout
- one replayed file plus two mutated helper files
- shared checker structure
- current mutation composition bound is two files

What remains open is broader:

- multi-replay plus multi-mutation planning
- less template-aligned larger repos
- cases where the remaining gap needs stronger semantic planning than the current mutation set

## Verification

- `cargo test --quiet repo_fix_pattern_replay_`
- result: `14 passed; 0 failed`
- `cargo test --quiet --bins`
- result: `441 passed; 0 failed`

## Status

As of Friday, July 17, 2026, focused-fix can do more than replay a verified past fix, mutate a
pristine shortlist, or hand off from replay to a single helper mutation. It can now compose multiple
bounded semantic mutations on the same replayed worktree and close a committed hybrid holdout with no
live model help.
