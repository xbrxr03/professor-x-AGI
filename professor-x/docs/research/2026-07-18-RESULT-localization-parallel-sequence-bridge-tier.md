# Result: parallel sequence bridge tier closes

Date: Saturday, July 18, 2026

## Question

After the single-digit index bridge lift, could focused localization still fail when the checker literal
 only identifies the right leaf through the **shared position of two separate ordered containers**, not a
 shared literal, constant symbol, or numeric dispatch key?

## Why this mattered

The current bridge frontier already handled:

- literal -> registry alias
- literal -> constant symbol -> registry alias
- numeric key -> registry alias
- literal -> intermediate key table -> registry alias
- literal -> single-digit index table -> registry alias

But it still missed a structural data-flow shape like:

- checker literal -> `ORDER`
- `slot_idx = ORDER.index(kind)`
- `return SLOTS[slot_idx]`
- `SLOTS[6] = slot_g`
- `slot_g -> pkg/ops/p07.py`

Before the patch, the localizer never surfaced `pkg/ops/p07.py` for this pattern.

## Change

In `src/main.rs`, focused-fix now adds a bounded same-file positional sequence bridge:

- parse simple Python sequence assignments
- detect positional bridges like `TARGET[SOURCE.index(...)]`
- also detect the two-step form `idx = SOURCE.index(...); TARGET[idx]`
- if a checker seed matches an item in `SOURCE`, bridge to the aligned item in `TARGET`
- resolve that aligned item through existing alias/symbol/module logic

This is deliberately narrow:

- same file only
- simple ordered sequences only
- seeded by the existing checker literal/numeric evidence

## New committed tier

Added:

- `scripts/benchmarks/repo_fix/localize_011`
- `focused_fix_localization_uses_parallel_sequence_bridge_for_generic_handlers`

`localize_011` is:

- `check.py` calls `run_case("invoice", 2, 3)`
- `ORDER` is a multi-line list of literals
- `SLOTS` is a separate multi-line list of imported generic aliases
- `resolve_case` does `slot_idx = ORDER.index(kind)` then `return SLOTS[slot_idx]`
- the bug is still the arithmetic sign in `pkg/ops/p07.py`

## Evidence

### Pre-patch miss

Ad hoc red proof:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-152451-a805bb34.json`

The shortlist stopped at:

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

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-152828-23029712.json`

The shortlist now included:

- `pkg/entry.py`
- `pkg/registry.py`
- `pkg/ops/p07.py`
- `pkg/service.py`

and the harness repaired the right leaf without a model.

### Committed one-task proof

Committed `localize_011` harness-only run:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-152925-f7b65146.json`
- result: `pass@1 = 1.000 (1/1)`

### Full committed manifest

Harness-only committed localization manifest:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-153017-a0abac6f.json`
- result: `pass@1 = 1.000 (11/11)`
- model: `definitely-not-a-real-model`

For `localize_011`, the artifact records:

- `localized_files = [pkg/entry.py, pkg/registry.py, pkg/ops/p07.py, pkg/service.py, ...]`

Model-backed committed localization manifest:

- artifact: `artifacts/repo-fix/2026-07-18/repo-fix-153115-317da7b0.json`
- result: `pass@1 = 1.000 (11/11)`
- model: `qwen3:8b-q4_K_M`

For `localize_011`, the model path directly rewrote `pkg/ops/p07.py` once the new shortlist surfaced it.

## Interpretation

This closes another bounded localization tier. The important lift was not “follow more words on the same
line.” It was to recognize a structural bridge where the checker evidence identifies a position in one
container, and that position selects an alias in another container.

The committed localization manifest is now closed at `11/11` in both modes, including harness-only.

## Next honest gap

The next honest gap is beyond the current bounded:

- import bridge
- symbol/call bridge
- literal bridge
- numeric bridge
- single-digit positional bridge
- parallel sequence bridge

frontier.

The next likely misses are:

1. weaker data-flow structures than simple aligned sequences
2. cross-file structural bridges where the selecting container and the selected alias table are split apart
3. larger, less template-aligned repos where good localization still needs stronger planning afterward
