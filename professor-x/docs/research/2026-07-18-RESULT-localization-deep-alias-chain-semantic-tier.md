# Result: deep alias-chain semantic tier closes

Date: Saturday, July 18, 2026

## Question

After the `localize_013` lift, could focused-fix still fail when the shortlist already surfaced the
real dynamic leaf, but the harness-only semantic fallback never mutated that leaf because its target
selection stayed too shallow?

## Why this mattered

By the end of `localize_013`, the localizer could already recover `pkg/ops/m07.py` through:

- checker literal -> imported ordered list position
- slot name
- bounded follow-on alias-map step
- dynamic loader

But `localize_014` exposed the next bottleneck. The shortlist was already good enough, yet harness-only
still failed because the semantic mutation stage only operated on the top wiring and nearby shortlist
files:

- `pkg/entry.py`
- `pkg/registry.py`
- `pkg/dispatch.py`
- `pkg/service.py`
- `pkg/selector.py`
- `pkg/slots.py`

and never reached `pkg/ops/m07.py`.

## Change

In `src/main.rs`, focused-fix now tightens the semantic fallback in two small ways:

- `focused_fix_preferred_leaf_candidate` searches the full shortlist for a deeper non-wiring leaf
  instead of only a shallow prefix
- `focused_fix_semantic_mutation_files` forcibly includes that preferred deep leaf before filling the
  remaining mutation budget with other shortlist files

Added regressions:

- `focused_fix_preferred_leaf_candidate_prefers_deeper_non_wiring_leaf`
- `focused_fix_semantic_mutation_files_include_preferred_leaf_beyond_top_four`

## New committed tier

Added:

- `scripts/benchmarks/repo_fix/localize_014`

`localize_014` is:

- `check.py` calls `run_case("invoice", 2, 3)`
- `pkg/selector.py` defines imported `ORDER = [...]`
- `pkg/slots.py` defines imported `SLOT_NAMES = [...]`
- `pkg/registry.py` does `slot_idx = ORDER.index(kind)` then `resolve_slot(SLOT_NAMES[slot_idx])`
- `pkg/dispatch.py` passes that slot name through multiple alias layers before the dynamic loader
- `pkg/loader.py` loads `pkg.ops.<module_name>`
- the bug is still the arithmetic sign in `pkg/ops/m07.py`

## Evidence

### Pre-patch miss

Harness-only isolated proof before the semantic-targeting fix:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-160355-4aac4277.json`
- result: `pass@1 = 0.000 (0/1)`
- model: `definitely-not-a-real-model`

The artifact records:

- `localized_files = [pkg/entry.py, pkg/registry.py, pkg/dispatch.py, pkg/service.py, pkg/selector.py, pkg/slots.py, pkg/loader.py, pkg/ops/m07.py]`
- `focused_attempts = [primary-error]`
- `made_edit = false`

So the localizer had already surfaced `pkg/ops/m07.py`, but the fallback still never edited it.

### Post-patch isolated harness-only proof

Harness-only isolated proof after the semantic-targeting fix:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-160831-95a68d34.json`
- result: `pass@1 = 1.000 (1/1)`
- model: `definitely-not-a-real-model`

The artifact records:

- `focused_attempts = [primary-error, semantic-mutation]`
- semantic mutation note: `pkg/ops/m07.py :: arith-minus-to-plus line 2`

The diff summary shows the real leaf repair:

```diff
def apply(a, b):
-    return a - b
+    return a + b
```

### Full committed manifest

Harness-only committed localization manifest:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-160953-ae063890.json`
- result: `pass@1 = 1.000 (14/14)`
- model: `definitely-not-a-real-model`

Model-backed committed localization manifest:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-161110-912ef914.json`
- result: `pass@1 = 1.000 (14/14)`
- model: `qwen3:8b-q4_K_M`

Full suite verification on the same tree:

- `cargo test --quiet --bins`
- result: `453 passed; 0 failed`

## Interpretation

This closes the next bounded localization tier, but the lift is not another broader localizer. The
new capability is tighter fallback targeting once the localizer is already good enough:

1. recover the real deep leaf into the shortlist
2. prefer that leaf across the whole shortlist, not just a shallow prefix
3. force semantic mutation to actually spend budget on that leaf

That was enough to close `localize_014` and bring the committed localization manifest to `14/14` in
both harness-only and model-backed modes on Saturday, July 18, 2026.

## Next honest gap

The next honest gap is beyond the current bounded:

- import bridge
- symbol/call bridge
- literal bridge
- numeric bridge
- single-digit positional bridge
- same-file sequence bridge
- imported-sequence bridge
- sequence-selected follow-on alias bridge
- deep-leaf semantic fallback targeting

The next likely misses are:

1. multi-hop structural/data-flow bridges that do not expose the true leaf through explicit matched-line terms
2. larger, less template-aligned repos where localization and mutation need stronger planning after retrieval
3. hybrid cases where one replayed structural fix plus one semantic mutation is no longer enough
