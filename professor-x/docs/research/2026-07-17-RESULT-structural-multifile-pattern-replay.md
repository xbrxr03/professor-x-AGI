# Result: bounded replay composition closes the structural multi-file holdouts

Date: 2026-07-17

## Question

Can focused-fix close a renamed structural holdout that needs **two different files** repaired, using
direct behavior-keyed replay alone before any model call?

This is the next step beyond:

- whole-file renamed replay
- function-level structural replay
- same-file multi-source replay composition

## Answer

Yes, within a bounded two-file regime.

On Friday, July 17, 2026, focused-fix gained a bounded replay-attempt layer that can compose verified
pattern replays across **two distinct localized files** and verify the combined patch before any model
generation. With model `definitely-not-a-real-model`, retries `0`, and replay sourced directly from
`scripts/benchmarks/repo_fix/signature_index.json`, the new structural multi-file manifest passed `4/4`.

## What changed

The core lift is in `src/main.rs`:

1. Pattern replay no longer runs only one file at a time.
   It now builds bounded replay attempts across multiple localized files:
   - `repo_fix_pattern_replay_attempts_from_candidates`
   - `repo_fix_pattern_replay_attempt_key`

2. Those attempts are applied and reverted as a unit around verification:
   - `repo_fix_apply_pattern_replay_attempt`
   - `repo_fix_restore_pattern_replay_attempt`

3. Both the focused product path and the benchmark path now use those shared helpers before any model
   fallback.

The rule is deliberately bounded:

- at most two localized files in one replay attempt
- only one replay candidate per file within an attempt
- source-task overlap across files is rejected
- verification still decides the winner

## New benchmark tier

Added manifest:

- `scripts/benchmarks/repo_fix/tasks_anchor_structural_multifile.json`

Added holdouts:

- `fam_money_struct_multifile_23`
- `fam_interval_struct_multifile_15`
- `fam_graph_struct_multifile_14`
- `fam_stack_struct_multifile_15`

Each holdout combines:

- one existing renamed structural bug
- one second renamed bug in a different file from the same family

So the repo stays red after either single-file correction alone and only turns green after both target
files are corrected.

## Direct proof

Benchmark command:

- `REPO_FIX_TASKS=scripts/benchmarks/repo_fix/tasks_anchor_structural_multifile.json`
- `REPO_FIX_FOCUSED_HINTS_JSON=scripts/benchmarks/repo_fix/signature_index.json`
- `REPO_FIX_FOCUSED_RETRIES=0`
- `cargo run --quiet --bin professor-x -- --repo-fix-focused --model definitely-not-a-real-model`

Aggregate:

- `4/4`
- `pass@1 = 1.000`
- artifact: `artifacts/repo-fix/2026-07-17/repo-fix-022750-ed0ecb01.json`

Task-level winners:

- `fam_money_struct_multifile_23`
  - PASS via composed replay across `markdown.py` and `quote.py`
- `fam_interval_struct_multifile_15`
  - PASS via composed replay across `planner.py` and `spans.py`
- `fam_graph_struct_multifile_14`
  - PASS via composed replay across `adjacency.py` and `walk.py`
- `fam_stack_struct_multifile_15`
  - PASS via composed replay across `brackets.py` and `lifo.py`

The artifact also shows the first successful `focused_attempts[0]` in every task as:

- `phase = "pattern-memory"`
- `rewrites_extracted = 2`

So the winner is the combined replay path, not fresh model generation.

## One-file-vs-both-file proof

On throwaway copies of the new fixtures, each task was checked three ways on Friday, July 17, 2026:

1. fix only the first buggy file
2. fix only the second buggy file
3. fix both files

Result:

- `fam_money_struct_multifile_23`
  - first-only: FAIL (`quote_one`, `900`)
  - second-only: FAIL (`markdown`, `990`)
  - both: PASS
- `fam_interval_struct_multifile_15`
  - first-only: FAIL
  - second-only: FAIL
  - both: PASS
- `fam_graph_struct_multifile_14`
  - first-only: FAIL
  - second-only: FAIL (`{3}`)
  - both: PASS
- `fam_stack_struct_multifile_15`
  - first-only: FAIL
  - second-only: FAIL
  - both: PASS

Inference from that direct fixture proof: the old one-file-at-a-time replay execution path could not have
closed this tier, because each repo genuinely requires a verified two-file patch.

## Why this matters

This is the first verified transfer result where the harness:

- retrieves multiple behavior-keyed repairs
- maps them into different localized target files
- applies them together
- and wins without any live model help

That extends the replay ladder from bounded structure within one file to bounded structure across two
files in one repo.

## Limits

This is still bounded:

- renamed same-family neighborhoods
- two-file composition only
- replay-selected structural holdouts
- no open-world decomposition or long-horizon planning

The next real gap is harder:

- less template-aligned larger repos
- more than two coordinated edits
- cases where replay is not enough and semantic planning has to take over

## Verification

- `cargo test --quiet repo_fix_pattern_replay_`
- result: `10 passed; 0 failed`

## Status

As of Friday, July 17, 2026, direct behavior-keyed replay is no longer limited to one file at a time.
Focused-fix can now close a bounded renamed structural multi-file tier by composing two verified replay
patches before any model call.
