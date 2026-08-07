# Result: function-level replay closes the structural anchor holdouts

Date: 2026-07-17

## Question

Can behavior-keyed replay still solve held-out family tasks when the localized target file is no longer
whole-file isomorphic to the source family member because it gained unrelated top-level helpers?

More concretely:

- Can focused-fix transfer a verified family fix when the repaired function now lives beside extra helper
  functions that do not exist in the source file?
- Can it still map newly introduced helper/function names like `merge_all -> consolidate` or
  `reachable -> component` without a live model?

## Answer

Yes, within a bounded structural-holdout regime.

On Friday, July 17, 2026, focused-fix extended direct behavior-keyed replay from whole-file isomorphism
to bounded function-level isomorphism with sibling context. With model `definitely-not-a-real-model`,
retries `0`, and replay sourced directly from `scripts/benchmarks/repo_fix/signature_index.json`, the new
structural holdout manifest passed `4/4`.

## What changed

The key fix was in `repo_fix_try_function_isomorphic_pattern_replay` in `src/main.rs`.

The matcher already knew how to:

- compare a source buggy function plus related sibling functions against a localized target file
- infer identifier mappings from that slice
- rewrite the corrected source function through the inferred mapping

But it still accepted a bad class of matches: cases where the source function being repaired mapped onto a
target sibling instead of the actual target function. That ambiguity pushed replay down to the weaker
changed-region fallback, which cannot rename helper/function identifiers that only appear in the corrected
source.

The fix was to require that the repaired source function map to the current target function before
accepting the replay candidate.

## Why the earlier structural run failed

The pre-fix structural run on Friday, July 17, 2026 scored `2/4`:

- artifact: `artifacts/repo-fix/2026-07-17/repo-fix-015824-027d26c7.json`
- passes: `fam_money_struct_3`, `fam_stack_struct_5`
- fails: `fam_interval_struct_5`, `fam_graph_struct_4`

Those two misses were diagnostic:

- `fam_interval_struct_5` needed `span_total(items)` to call `consolidate(items)`, but the weaker fallback
  could only replay `merge_all(items)` literally
- `fam_graph_struct_4` needed `linked(g, a, b)` to call `component(g, a)`, but the fallback could only
  replay `reachable(g, a)` literally

So the remaining gap was not source retrieval, localization, or verifier noise. It was target-function
alignment inside sibling-aware function replay.

## Direct proof

The direct proof used:

- replay corpus: `scripts/benchmarks/repo_fix/signature_index.json`
- manifest: `scripts/benchmarks/repo_fix/tasks_anchor_structural.json`
- model: `definitely-not-a-real-model`
- settings: `REPO_FIX_FOCUSED_MEMORY_PATH=.../signature_index.json`,
  `REPO_FIX_FOCUSED_USE_MEMORY=1`, `REPO_FIX_FOCUSED_RETRIES=0`

Result:

- `fam_money_struct_3`: PASS
- `fam_interval_struct_5`: PASS
- `fam_graph_struct_4`: PASS
- `fam_stack_struct_5`: PASS

Aggregate:

- `4/4`
- artifact: `artifacts/repo-fix/2026-07-17/repo-fix-020252-d331046e.json`

The important property is the same as the renamed-anchor proof: all four tasks passed with a fake model
name, so the winning path was replay plus verification, not new model generation.

## Why this matters

This moves the transfer story one rung past whole-file family isomorphism.

The validated replay ladder on Friday, July 17, 2026 is now:

1. exact verified-file replay
2. changed-block replay across renamed files
3. changed-block replay across renamed files with renamed identifiers
4. whole-file isomorphic replay from the direct behavior-keyed family corpus
5. bounded function-level replay with sibling-context remapping across structural holdouts

That is still not open-world transfer, but it is a real extension beyond renamed whole-file templates.

## Limits

This proof is still bounded:

- same failure-signature family
- localized target file already shortlisted correctly
- one repaired function transferred with bounded sibling context
- structural difference limited to extra unrelated top-level helpers

What remains open is harder:

- multi-function structural changes that require coordinated edits across several related functions
- family matches where the relevant target logic is not function-isomorphic to the source member
- larger repos where retrieval and decomposition dominate over replay

## Verification

- `cargo test --quiet repo_fix_pattern_replay_candidates`
- result: `8 passed; 0 failed`

## Status

As of Friday, July 17, 2026, direct behavior-keyed replay is no longer limited to renamed-anchor
whole-file templates. It also closes the current bounded structural-anchor holdouts at function scope.

The next honest transfer question is broader structural or semantic transfer once even the repaired
function itself stops looking like a known family member.
