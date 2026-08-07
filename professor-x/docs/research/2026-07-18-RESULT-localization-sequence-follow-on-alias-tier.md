# Result: sequence follow-on alias tier closes

Date: Saturday, July 18, 2026

## Question

After the imported-sequence bridge lift, could focused localization still fail when the positional bridge
only reaches a slot name, and the real buggy leaf is hidden behind a separate alias map plus a dynamic
loader?

## Why this mattered

The current bridge frontier already handled:

- literal -> registry alias
- literal -> constant symbol -> registry alias
- numeric key -> registry alias
- literal -> intermediate key table -> registry alias
- literal -> single-digit index table -> registry alias
- literal -> same-file ordered list position -> alias list position
- literal -> imported ordered list position -> alias list position

But it still missed a more structural shape like:

- checker literal -> `ORDER`
- `ORDER` imported from `pkg/selector.py`
- `slot_idx = ORDER.index(kind)`
- `SLOT_NAMES[slot_idx] -> "slot_g"`
- `MODULE_BY_SLOT["slot_g"] -> "m07"`
- dynamic loader -> `pkg/ops/m07.py`

Before the patch, the shortlist stopped at the wiring and alias files and never surfaced `pkg/ops/m07.py`.

## Change

In `src/main.rs`, focused-fix now extends the bounded sequence bridge in two narrow ways:

- imported source and imported target sequences can drive the positional bridge even when the bridge file
  owns neither ordered container
- once a sequence-selected target term is found, focused-fix carries that term through one bounded
  follow-on alias-map step and resolves any module or symbol target exposed on the matched line

This is still deliberately narrow:

- no generic program analysis
- seeded only by a sequence bridge that already matched checker literal or numeric evidence
- bounded to a short follow-on bridge frontier

## New committed tier

Added:

- `scripts/benchmarks/repo_fix/localize_013`
- `focused_fix_localization_uses_sequence_follow_on_alias_bridge_for_dynamic_modules`

`localize_013` is:

- `check.py` calls `run_case("invoice", 2, 3)`
- `pkg/selector.py` defines imported `ORDER = [...]`
- `pkg/slots.py` defines imported `SLOT_NAMES = [...]`
- `pkg/registry.py` does `slot_idx = ORDER.index(kind)` then `resolve_slot(SLOT_NAMES[slot_idx])`
- `pkg/dispatch.py` looks up `MODULE_BY_SLOT[slot_name]`
- `pkg/loader.py` dynamically loads `pkg.ops.<module_name>`
- the bug is the arithmetic sign in `pkg/ops/m07.py`

## Evidence

### Pre-patch miss

Harness-only committed localization manifest before the fix:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-155155-5b49972a.json`
- result: `pass@1 = 0.923 (12/13)`
- model: `definitely-not-a-real-model`

For `localize_013`, the artifact records:

- `localized_files = [pkg/entry.py, pkg/service.py, pkg/selector.py, pkg/registry.py, pkg/dispatch.py, pkg/loader.py, pkg/slots.py, pkg/aliases.py]`

`pkg/ops/m07.py` was absent.

### Post-patch harness-only proof

Harness-only committed localization manifest after the fix:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-155344-0772ff63.json`
- result: `pass@1 = 1.000 (13/13)`
- model: `definitely-not-a-real-model`

For `localize_013`, the artifact records:

- `localized_files = [pkg/entry.py, pkg/registry.py, pkg/ops/m07.py, pkg/service.py, pkg/selector.py, pkg/slots.py, pkg/aliases.py, pkg/dispatch.py]`

The harness repaired the dynamic leaf without a model call.

### Post-patch model-backed proof

Model-backed committed localization manifest after the same fix:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-155503-0c3148e4.json`
- result: `pass@1 = 1.000 (13/13)`
- model: `qwen3:8b-q4_K_M`

`localize_013` also passed in the model path once the shortlist surfaced `pkg/ops/m07.py`.

## Interpretation

This closes the next bounded localization tier. The lift was not “support dynamic loading in general.”
The lift was:

1. let imported source and imported target sequences participate in the positional bridge even when the
   resolver file owns neither list
2. carry the selected sequence target term through one bounded alias-map follow-on step

That is enough to recover the dynamic generic leaf in this committed holdout while staying inside a
retrieval-style harness change.

The committed localization manifest is now closed at `13/13` in both modes, including harness-only.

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

frontier.

The next likely misses are:

1. multi-hop structural bridges beyond one bounded follow-on alias step
2. weaker data-flow where the right leaf is not recoverable from explicit tokens on matched lines
3. larger, less template-aligned repos where localization is no longer the dominant bottleneck
