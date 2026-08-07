# Result: multi-source replay closes the structural composition holdouts

Date: 2026-07-17

## Question

Can focused-fix compose more than one verified family replay onto the same localized target file when:

- the target file is renamed,
- whole-file replay is blocked by extra unrelated helpers, and
- more than one buggy function in that file must be repaired at once?

This is the next step beyond single-source function-level replay.

## Answer

Yes, within a bounded same-file composition regime.

On Friday, July 17, 2026, focused-fix gained a bounded multi-source replay stage for Python top-level
functions. With model `definitely-not-a-real-model`, retries `0`, and replay sourced directly from
`scripts/benchmarks/repo_fix/signature_index.json`, the new structural composition manifest passed `4/4`.

## What changed

Two things moved together in `src/main.rs`.

1. Pattern replay can now derive top-level Python function rewrites from an individual replay candidate,
   not just a final full-file body.
   Relevant code:
   - `repo_fix_python_function_rewrites` at `src/main.rs:9491`
   - `repo_fix_compose_pattern_replay_candidates` at `src/main.rs:9719`

2. Candidate recall is now wider before replay synthesis:
   - `REPO_FIX_PATTERN_REPLAY_MIN_SIM = 0.5`
   - `REPO_FIX_PATTERN_REPLAY_MAX_MATCHES = 10`
   at `src/main.rs:9874`

The composition rule is deliberately narrow:

- only existing top-level Python functions
- only when the candidate preserves the same non-function scaffold
- only when changed function targets are disjoint

That allows focused-fix to merge multiple compatible verified replays onto one file before any model call.

## Why the earlier run failed

The pre-fix structural composition run on Friday, July 17, 2026 scored `0/4`:

- artifact: `artifacts/repo-fix/2026-07-17/repo-fix-021145-0fed19f0.json`

Each task combined two same-family bugs into one renamed structural target file. The old replay path could
apply at most one source replay at a time, so every task stayed red under a fake model.

## Direct proof

The direct proof used:

- replay corpus: `scripts/benchmarks/repo_fix/signature_index.json`
- manifest: `scripts/benchmarks/repo_fix/tasks_anchor_structural_composed.json`
- model: `definitely-not-a-real-model`
- settings: `REPO_FIX_FOCUSED_MEMORY_PATH=.../signature_index.json`,
  `REPO_FIX_FOCUSED_USE_MEMORY=1`, `REPO_FIX_FOCUSED_RETRIES=0`

Pre-fix:

- `0/4`
- artifact: `artifacts/repo-fix/2026-07-17/repo-fix-021145-0fed19f0.json`

Post-fix:

- `fam_interval_struct_combo_12`: PASS via composed replay from `fam_interval_01`, `fam_interval_02`
- `fam_graph_struct_combo_13`: PASS via composed replay from `fam_graph_01`, `fam_graph_03`
- `fam_unit_struct_combo_12`: PASS via composed replay from `fam_unit_01`, `fam_unit_02`
- `fam_csv_struct_combo_12`: PASS via composed replay from `fam_csv_01`, `fam_csv_02`

Aggregate:

- `4/4`
- artifact: `artifacts/repo-fix/2026-07-17/repo-fix-021633-d6140dc0.json`

All four tasks passed with a fake model name, so the winning path was replay plus verification, not fresh
generation.

## Why this matters

This is the first verified transfer step that composes multiple behavior-keyed source fixes onto one target
file.

The validated replay ladder on Friday, July 17, 2026 is now:

1. exact verified-file replay
2. changed-block replay across renamed files
3. changed-block replay across renamed files with renamed identifiers
4. whole-file isomorphic replay from the direct behavior-keyed family corpus
5. bounded function-level replay with sibling-context remapping across structural holdouts
6. bounded multi-source composition across several changed functions in one structural target file

That is still not open-world transfer, but it is another concrete extension of the harness rather than a
prompt-only change.

## Limits

This proof is still bounded:

- same failure-signature family neighborhood
- same localized target file
- Python top-level function structure
- disjoint function rewrites only
- composition across a small retrieved set, not arbitrary long-horizon planning

What remains open is harder:

- multi-file coordinated replay composition
- functions whose structure is not isomorphic enough for direct remapping
- larger repos where retrieval, decomposition, and planning dominate over replay

## Verification

- `cargo test --quiet repo_fix_pattern_replay_candidates`
- result: `9 passed; 0 failed`

## Status

As of Friday, July 17, 2026, direct behavior-keyed replay is no longer limited to one source task per
localized file. It can now compose multiple verified same-family repairs onto one renamed structural file
when the function scaffolding still lines up.
