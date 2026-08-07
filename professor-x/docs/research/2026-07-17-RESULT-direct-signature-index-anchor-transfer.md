# Result: direct signature-index replay closes the renamed-anchor family suite

Date: 2026-07-17

## Question

Can the harness use the existing behavior-keyed family corpus directly, without a live model, to solve the
renamed anchor suites beyond the earlier line-block replay cases?

More concretely:

- Can focused-fix ingest `scripts/benchmarks/repo_fix/signature_index.json` directly as a replay corpus?
- Can it transfer fixes when the corrected region introduces helper/import/function names that only appear
  outside the buggy line itself?

## Answer

Yes, within the renamed-family benchmark regime.

On Friday, July 17, 2026, focused-fix gained a whole-file isomorphic replay step and direct
`signature_index.json` ingestion for pattern replay. With model `definitely-not-a-real-model`, retries `0`,
and only behavior-keyed replay available, all seven renamed-anchor manifests passed:

- `csv`: `5/5`
- `graph`: `4/4`
- `interval`: `5/5`
- `money`: `5/5`
- `sm`: `4/4`
- `stack`: `6/6`
- `unit`: `5/5`

Aggregate: `34/34`.

## What changed

Two things moved together.

1. Pattern replay is no longer limited to exact changed-region matches or identifier renames that appear only
   inside the buggy window.
   It now tries a whole-file isomorphism path first:
   - normalize the recorded buggy file and the localized candidate file by identifier shape
   - if the whole files match structurally, infer a file-level identifier mapping
   - rewrite the entire corrected source through that mapping
   - verify before any model call

2. The replay loader now accepts `signature_index.json` directly.
   It can hydrate a replay entry from each signature record by:
   - reading the source buggy module from the sibling family fixture directory
   - parsing the corrected module body out of the stored hint text
   - constructing an in-memory replay entry without any separate conversion step

That means the family corpus already in the repo is now a first-class replay source for focused-fix.

## Why the earlier matcher failed

Before this change, direct behavior-keyed replay was partial.

Using a temporary converted memory file built from the family corpus, the pre-fix sweep on July 17, 2026 was:

- `csv`: `5/5`
- `graph`: `2/4`
- `interval`: `4/5`
- `money`: `4/5`
- `sm`: `3/4`
- `stack`: `5/6`
- `unit`: `5/5`

The misses were diagnostic, not random. Replay chose the right source task and right localized file, but the
corrected region introduced helper names that did not appear in the buggy window:

- `fam_graph_anchor_3`: needed `adjacent(...)` but the source fix introduced `neighbors(...)`
- `fam_graph_anchor_4`: needed `component(...)` but the source fix introduced `reachable(...)`
- `fam_interval_anchor_5`: needed `consolidate(...)` but the source fix introduced `merge_all(...)`
- `fam_money_anchor_3`: needed `apply_levy(...)` but the source fix introduced `add_tax(...)`
- `fam_sm_anchor_2`: needed the source family transition table repair in a renamed module
- `fam_stack_anchor_5`: needed `st.empty()` but the source fix introduced `st.is_empty()`

So the real gap was not “wrong source task” or “wrong file.” It was missing file-level rename inference.

## Direct proof

The direct proof used the repo’s existing family signature corpus:

- replay corpus: `scripts/benchmarks/repo_fix/signature_index.json`
- model: `definitely-not-a-real-model`
- settings: `REPO_FIX_FOCUSED_MEMORY_PATH=.../signature_index.json`,
  `REPO_FIX_FOCUSED_USE_MEMORY=1`, `REPO_FIX_FOCUSED_RETRIES=0`

Result artifacts:

- `csv`: `artifacts/repo-fix/2026-07-17/repo-fix-014627-2c9d7c6b.json`
- `graph`: `artifacts/repo-fix/2026-07-17/repo-fix-014630-da831113.json`
- `interval`: `artifacts/repo-fix/2026-07-17/repo-fix-014633-5b555684.json`
- `money`: `artifacts/repo-fix/2026-07-17/repo-fix-014636-a809dbfc.json`
- `sm`: `artifacts/repo-fix/2026-07-17/repo-fix-014639-81404b10.json`
- `stack`: `artifacts/repo-fix/2026-07-17/repo-fix-014642-a48c7a45.json`
- `unit`: `artifacts/repo-fix/2026-07-17/repo-fix-014645-ff555245.json`

The important property is that these all passed with a fake model name. The winning path was replay plus
verification, not fresh model generation.

## Why this matters

This closes the anchored renamed-family benchmark more honestly than the earlier isolated proofs.

The validated transfer ladder on July 17, 2026 now looks like:

1. exact verified-file replay
2. changed-block replay across renamed files
3. changed-block replay across renamed files with renamed identifiers
4. whole-file isomorphic replay from the direct behavior-keyed family corpus

That is a real capability increase for the harness. It means the behavior-keyed replay mechanism is now
strong enough to use the family corpus as an actual solver, not just a hint source.

## Limits

This is still not open-world structural transfer.

The regime proven here is:

- same failure-signature family
- a localized file whose full structure is near-isomorphic to a past family member
- transfer that can be expressed by identifier remapping plus verified source reuse

What remains open is harder than the renamed-anchor family suite:

- less template-aligned holdouts
- bigger repos where the relevant file is not near-isomorphic to a past one
- transfer that needs genuinely new decomposition or multi-step reasoning rather than replayable family
  structure

## Verification

- `cargo test --quiet repo_fix_pattern_replay_candidates`
- result: `6 passed; 0 failed`

## Status

As of Friday, July 17, 2026, the renamed-anchor family suite is no longer an open transfer gap for the
focused-fix harness.

The next honest transfer question is not “can it replay renamed family members at all?” It is “how far does
behavior-keyed replay stretch once the current repo stops being a near-isomorphic member of a known family?”
