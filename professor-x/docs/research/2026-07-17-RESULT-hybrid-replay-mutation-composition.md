# Result: replay can now hand off to semantic mutation on the same worktree

Date: 2026-07-17

## Question

Can focused-fix close a holdout where:

- behavior-keyed replay can fix one family bug
- bounded semantic mutation can fix a different helper bug
- but neither solver can pass from the pristine repo alone?

## Answer

Yes, within a bounded one-replay-plus-one-mutation regime.

On Friday, July 17, 2026, focused-fix gained a replay-aware mutation step: after a verified-pattern
replay attempt gets the repo closer but still leaves it red, the harness now snapshots that replayed
state and runs the existing bounded semantic mutation search on top of it before discarding the replay.

The committed proof manifest `scripts/benchmarks/repo_fix/tasks_anchor_hybrid_semantic.json` passed
`1/1` with model `definitely-not-a-real-model`, retries `0`, and replay sourced directly from
`scripts/benchmarks/repo_fix/signature_index.json`.

## What changed

Two code changes mattered.

1. The harness can now snapshot a replayed shortlist state and restore it cheaply between mutation tries.
   Relevant helpers:
   - `focused_fix_snapshot_files`
   - `focused_fix_restore_files_from_snapshot`

2. Both the product repair path and the benchmark path now try bounded semantic mutation on top of a
   failed replay attempt before rolling that replay back.
   Relevant paths:
   - `run_focused_repo_fix`
   - `repo_fix_focused_measure`

New regression coverage:

- `repo_fix_pattern_replay_then_semantic_mutation_solves_hybrid_holdout`

## Why the old harness missed this

Before this patch, replay and mutation were both real capabilities, but they were isolated:

- replay attempts were applied, verified, and fully rolled back
- mutation candidates were then evaluated from the pristine repo baseline

That means a repo that needed “one replayable family fix + one mutatable helper fix” was structurally
out of reach, even if the harness already knew how to do each part separately.

The measured miss is recorded here:

- artifact: `artifacts/repo-fix/2026-07-17/repo-fix-025055-30a5a26f.json`
- result: `0/1`

That artifact is important because it shows the exact failure shape on the hybrid probe:

- `phase = "pattern-memory"` replayed `fam_interval_01` into `spans.py`
- later `phase = "semantic-mutation"` tried both:
  - `threshold.py :: gt-to-gt-eq line 2`
  - `spans.py :: lt-eq-to-lt line 2`
- but each mutation was evaluated from a restored pristine state, so neither could close the repo

Inference from the artifact: the limiter was composition, not missing retrieval or missing mutation rules.

## New benchmark tier

Added manifest:

- `scripts/benchmarks/repo_fix/tasks_anchor_hybrid_semantic.json`

Added holdout:

- `fam_interval_hybrid_semantic_1`

Task structure:

- replayable interval-family bug in `spans.py`
- separate helper bug in `threshold.py`
- seven-assert checker shape preserved so behavior-keyed replay still retrieves the interval family

The hybrid task signature is `1011110`, which stays close enough to the interval source signature
`1011111` for replay retrieval.

## Direct proof

Benchmark command:

- `REPO_FIX_TASKS=scripts/benchmarks/repo_fix/tasks_anchor_hybrid_semantic.json`
- `REPO_FIX_FOCUSED_HINTS_JSON=scripts/benchmarks/repo_fix/signature_index.json`
- `REPO_FIX_FOCUSED_RETRIES=0`
- `cargo run --quiet --bin professor-x -- --repo-fix-focused --model definitely-not-a-real-model`

Aggregate:

- `1/1`
- `pass@1 = 1.000`
- artifact: `artifacts/repo-fix/2026-07-17/repo-fix-025535-544bc81f.json`

Winning path:

- PASS via `verified-pattern-memory+semantic-mutation`
- replay source: `fam_interval_01`
- replay target: `spans.py`
- mutation target: `threshold.py`

The earlier ad hoc `/tmp` probe also flipped the same day:

- pre-patch miss: `artifacts/repo-fix/2026-07-17/repo-fix-025055-30a5a26f.json`
- post-patch `/tmp` proof: `artifacts/repo-fix/2026-07-17/repo-fix-025448-df545f47.json`

## Direct fixture proof

The hybrid repo was also checked manually on throwaway copies on Friday, July 17, 2026:

- baseline: FAIL
- replay-only (`spans.py` fixed): FAIL
- mutation-only (`threshold.py` fixed): FAIL
- replay + mutation together: PASS

That matters because it proves the task is a genuine composition case. Neither solver alone is enough.

## Why this matters

This closes a real harness architecture gap:

1. retrieve a behaviorally matching verified fix
2. replay it into the localized target
3. verify and observe the remaining failure
4. mutate the remaining shortlist on top of that replayed near-solution

So the replay ladder is no longer “replay wins or replay loses.” The harness can now use replay as a
bounded precursor to a second solver on the same worktree.

## Limits

This result is still bounded:

- one committed holdout
- one replayed file plus one mutated helper file
- shared checker structure
- no open-world multi-step decomposition

What remains open is broader:

- more than one replay plus more than one mutation in one repo
- less template-aligned larger repos
- cases where the remaining gap needs stronger semantic planning than the current mutation set

## Verification

- `cargo test --quiet repo_fix_pattern_replay_`
- result: `13 passed; 0 failed`
- `cargo test --quiet --bins`
- result: `440 passed; 0 failed`

## Status

As of Friday, July 17, 2026, focused-fix can do more than replay a verified past fix or mutate a
pristine shortlist in isolation. It can now hand off from replay to semantic mutation on the same
replayed worktree and close a bounded hybrid holdout with no live model help.
