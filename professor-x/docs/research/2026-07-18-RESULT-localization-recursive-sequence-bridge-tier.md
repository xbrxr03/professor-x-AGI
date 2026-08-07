# Result: recursive sequence bridge closes

Date: Saturday, July 18, 2026

## Question

After `localize_014`, could focused-fix still miss when one positional sequence bridge only recovered
a slot name, and the real dynamic leaf required a second positional sequence bridge before any alias or
loader evidence named the target module?

## Why this mattered

By the end of `localize_014`, focused-fix could already recover:

- checker literal -> ordered list position
- slot name
- alias maps
- dynamic generic leaf

But it still had no committed tier where the first recovered term had to seed a second ordered-list
alignment before the dynamic leaf became visible. That was the next honest bounded gap.

## New committed tier

Added:

- `scripts/benchmarks/repo_fix/localize_015`

`localize_015` is:

- `check.py` calls `run_case("invoice", 2, 3)`
- `pkg/selector.py` defines `ORDER = [...]`
- `pkg/slots.py` defines `SLOT_NAMES = [...]`
- `pkg/registry.py` does `slot_idx = ORDER.index(kind)` then `resolve_slot(SLOT_NAMES[slot_idx])`
- `pkg/router.py` defines `SLOT_CHAIN = [...]` and `STAGE_KEYS = [...]`
- `pkg/router.py` then does `STAGE_KEYS[SLOT_CHAIN.index(slot_name)]`
- `pkg/dispatch.py` maps the recovered stage key to a dynamic module name and loads `pkg.ops.<module_name>`
- the bug is still the arithmetic sign in `pkg/ops/m07.py`

So the recovery path is:

- checker literal `invoice`
- first positional bridge -> `slot_g`
- second positional bridge -> `gate_g7`
- stage map -> `m07`
- dynamic loader -> `pkg/ops/m07.py`

## Evidence

### Pre-patch harness-only miss

Isolated harness-only proof before the recursive sequence bridge was committed:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-161735-a1da97c8.json`
- result: `pass@1 = 0.000 (0/1)`
- model: `definitely-not-a-real-model`

The artifact records:

- `localized_files = [pkg/entry.py, pkg/registry.py, pkg/service.py, pkg/router.py, pkg/dispatch.py, pkg/selector.py, pkg/slots.py, pkg/loader.py]`
- `pkg/ops/m07.py` absent from the shortlist
- `focused_attempts = [primary-error]`
- `made_edit = false`

So the old harness could recover the router layer, but not the final dynamic leaf behind the second
ordered-list bridge.

### Post-patch isolated harness-only proof

Isolated harness-only proof after the recursive bridge lift:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-162245-ae0cf1b7.json`
- result: `pass@1 = 1.000 (1/1)`
- model: `definitely-not-a-real-model`

The artifact records:

- `localized_files = [pkg/entry.py, pkg/registry.py, pkg/service.py, pkg/router.py, pkg/dispatch.py, pkg/selector.py, pkg/slots.py, pkg/ops/m07.py]`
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

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-162421-3db86c52.json`
- result: `pass@1 = 1.000 (15/15)`
- model: `definitely-not-a-real-model`

Model-backed committed localization manifest:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-162554-30da6e73.json`
- result: `pass@1 = 1.000 (15/15)`
- model: `qwen3:8b-q4_K_M`

Full suite verification on the same tree:

- `cargo test --quiet --bins`
- result: `454 passed; 0 failed`

## Interpretation

This closes the next bounded localization tier. The new capability is not a broader alias rule; it is
recursive positional recovery:

1. align one ordered container pair to recover an intermediate term
2. reuse that recovered term as evidence for a second ordered-container alignment
3. only then resolve the dynamic leaf and let semantic mutation repair it

That was enough to bring the committed localization manifest from `14/14` to `15/15` in both
harness-only and model-backed modes on Saturday, July 18, 2026.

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
- recursive positional sequence bridge

The next likely misses are:

1. structural/data-flow bridges where the true leaf is not recoverable from explicit matched-line terms
2. larger, less template-aligned repos where localization and mutation need stronger planning after retrieval
3. hybrid cases where retrieval plus one bounded semantic mutation is no longer enough
