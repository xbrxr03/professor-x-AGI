# Result: single-digit index bridge tier closes

Date: Saturday, July 18, 2026

## Question

After the bounded multi-hop bridge lift, could focused localization still fail when the final leaf is
recoverable only by following a checker literal through a **single-digit positional index table**, not a
multi-digit numeric key or a directly shared literal?

## Why this mattered

The current bridge frontier already handled:

- literal -> registry alias
- literal -> constant symbol -> registry alias
- multi-digit numeric key -> registry alias
- literal -> intermediate key table -> registry alias

But it still rejected most one-digit numerics globally to avoid noise. That left an honest gap:

- checker literal -> `INDEX_BY_KIND['invoice'] = 6`
- `SLOTS[6] = slot_g`
- `slot_g -> pkg/ops/p07.py`

Before this patch, the localizer stopped short of `pkg/ops/p07.py`.

## Change

In `src/main.rs`, keep the existing global numeric extractor strict, but add a second extractor for
**small numeric terms only inside already matched bridge lines**:

- global protected/verifier seeding still uses the old multi-digit numeric path
- matched-line bridge propagation now also admits `0..99999`

That means the localizer can follow a bounded positional bridge like `6 -> slot_g` without globally
spraying one-digit numeric noise across the repo.

## New committed tier

Added:

- `scripts/benchmarks/repo_fix/localize_010`
- `focused_fix_localization_uses_single_digit_index_bridge_for_generic_handlers`

`localize_010` is:

- `check.py` calls `run_case("invoice", 2, 3)`
- `pkg/registry.py` maps `"invoice" -> 6` via `INDEX_BY_KIND`
- the same file then maps `6 -> slot_g` via `SLOTS`
- `slot_g` aliases `pkg/ops/p07.py`
- the bug is the leaf arithmetic sign in `pkg/ops/p07.py`

## Evidence

### Pre-patch miss

Ad hoc red proof:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-043428-0e3a6141.json`

The localized shortlist stopped at:

- `pkg/entry.py`
- `pkg/registry.py`
- `pkg/service.py`
- `pkg/ops/p01.py`
- `pkg/ops/p02.py`
- `pkg/ops/p03.py`
- `pkg/ops/p04.py`
- `pkg/ops/p05.py`

`pkg/ops/p07.py` was absent.

### Post-patch ad hoc proof

Ad hoc harness-only proof after the patch:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-043625-43974c88.json`

The localized shortlist now included:

- `pkg/entry.py`
- `pkg/service.py`
- `pkg/registry.py`
- `pkg/ops/p06.py`
- `pkg/ops/p07.py`

and the harness repaired the leaf without a model.

### Committed one-task proof

Committed `localize_010` harness-only run:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-043848-570894bb.json`
- result: `pass@1 = 1.000 (1/1)`

### Full committed manifest

Harness-only committed localization manifest:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-043934-9fccb86d.json`
- result: `pass@1 = 1.000 (10/10)`
- model: `definitely-not-a-real-model`

For `localize_010`, the artifact records:

- `localized_files = [pkg/entry.py, pkg/service.py, pkg/registry.py, pkg/ops/p06.py, pkg/ops/p07.py, ...]`

Model-backed committed localization manifest:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-044029-fd6cdb24.json`
- result: `pass@1 = 1.000 (10/10)`
- model: `qwen3:8b-q4_K_M`

The `localize_010` shortlist again included `pkg/ops/p07.py`.

## Interpretation

This closes another bounded localization tier. The right lift was **not** “allow all one-digit numbers
everywhere.” The right lift was to let the existing matched-line bridge frontier carry small numeric terms
only after literal/structural evidence already narrowed the search.

That keeps the earlier anti-noise constraint intact while expanding the reachable repo-graph/data-flow
surface.

## Next honest gap

The committed localization manifest is now closed at `10/10` in both modes, including harness-only.

The next honest gap is beyond the current bounded import/symbol/literal/numeric/positional bridge stack:

1. weaker structural or data-flow evidence where the right leaf is not recoverable from the current bridge
   frontier
2. larger, less template-aligned repos where even a good shortlist will need stronger planning after
   localization
