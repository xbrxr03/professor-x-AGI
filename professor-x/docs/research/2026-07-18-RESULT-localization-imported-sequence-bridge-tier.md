# Result: imported sequence bridge tier closes

Date: Saturday, July 18, 2026

## Question

After the same-file parallel-sequence lift, could focused localization still fail when the checker literal
only identifies the right leaf through the shared position of two ordered containers, but the selecting
container is imported from another file?

## Why this mattered

The current bridge frontier already handled:

- literal -> registry alias
- literal -> constant symbol -> registry alias
- numeric key -> registry alias
- literal -> intermediate key table -> registry alias
- literal -> single-digit index table -> registry alias
- literal -> same-file ordered list position -> alias list position

But it still missed a cross-file structural shape like:

- checker literal -> `ORDER`
- `ORDER` imported from `pkg/selector.py`
- `slot_idx = ORDER.index(kind)`
- `return SLOTS[slot_idx]`
- `SLOTS[6] = slot_g`
- `slot_g -> pkg/ops/p07.py`

Before the patch, the localizer reached the resolver files but never surfaced `pkg/ops/p07.py`.

## Change

In `src/main.rs`, focused-fix now extends the bounded positional sequence bridge across one file boundary:

- build a per-file index of simple Python sequence assignments
- resolve sequence candidates from the local file first
- if the sequence name is imported, resolve the imported module path through the existing module index
- recover the imported sequence definition from that source file
- align the matched item position against the local alias list and resolve the leaf through the existing
  alias/symbol/module logic

This stays deliberately narrow:

- simple Python ordered sequences only
- seeded by existing checker literal or numeric evidence
- bounded to imported sequence definitions, not arbitrary program analysis

## New committed tier

Added:

- `scripts/benchmarks/repo_fix/localize_012`
- `focused_fix_localization_uses_imported_sequence_bridge_for_generic_handlers`

`localize_012` is:

- `check.py` calls `run_case("invoice", 2, 3)`
- `pkg/selector.py` defines `ORDER = [...]`
- `pkg/registry.py` imports `ORDER`, defines `SLOTS = [...]`, and does
  `slot_idx = ORDER.index(kind); return SLOTS[slot_idx]`
- `slot_g` still aliases `pkg/ops/p07.py`
- the bug is still the arithmetic sign in `pkg/ops/p07.py`

## Evidence

### Pre-patch miss

Ad hoc red proof:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-153457-5b9a3393.json`

The localized shortlist stopped at:

- `pkg/entry.py`
- `pkg/service.py`
- `pkg/selector.py`
- `pkg/registry.py`
- `pkg/ops/p01.py`
- `pkg/ops/p02.py`
- `pkg/ops/p03.py`
- `pkg/ops/p04.py`

`pkg/ops/p07.py` was absent.

### Post-patch ad hoc proof

Ad hoc harness-only proof after the patch:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-153652-a48be115.json`

The localized shortlist now included:

- `pkg/entry.py`
- `pkg/registry.py`
- `pkg/ops/p07.py`
- `pkg/service.py`

and the harness repaired the right leaf without a model.

### Committed one-task proof

Committed `localize_012` harness-only run:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-153743-485877d3.json`
- result: `pass@1 = 1.000 (1/1)`

### Full committed manifest

Harness-only committed localization manifest:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-153841-b4413030.json`
- result: `pass@1 = 1.000 (12/12)`
- model: `definitely-not-a-real-model`

For `localize_012`, the artifact records:

- `localized_files = [pkg/entry.py, pkg/registry.py, pkg/ops/p07.py, pkg/service.py, ...]`

Model-backed committed localization manifest:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-153942-30f3e20d.json`
- result: `pass@1 = 1.000 (12/12)`
- model: `qwen3:8b-q4_K_M`

For `localize_012`, the shortlist again surfaced `pkg/ops/p07.py`, and the verifier-aware correction
path repaired the leaf after an initial wrong arithmetic rewrite.

## Interpretation

This closes the next bounded localization tier. The lift was not to add generic cross-file data-flow.
It was to let the existing positional bridge reuse imported sequence definitions before aligning the
selected position against the local alias table.

The committed localization manifest is now closed at `12/12` in both modes, including harness-only.

## Next honest gap

The next honest gap is beyond the current bounded:

- import bridge
- symbol/call bridge
- literal bridge
- numeric bridge
- single-digit positional bridge
- same-file sequence bridge
- imported-sequence bridge

frontier.

The next likely misses are:

1. weaker data-flow structures than simple aligned sequences
2. multi-hop cross-file structural bridges where the selecting container and alias table are further apart
3. larger, less template-aligned repos where good localization still needs stronger planning afterward
