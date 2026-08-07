# Result — Localization Manifest Extends Through Numeric-Dispatch Bridge (2026-07-17)

Question: does the committed localization benchmark still hold after adding a harder generic-dispatch
case where the checker exposes only an unquoted numeric key, and can the full committed localization
manifest still close with no usable model output?

## What was added

Added a new committed localization task:

- `scripts/benchmarks/repo_fix/localize_008`

Shape:

- `check.py` calls `run_case(107, 2, 3)`
- `pkg/entry.py -> pkg/service.py -> pkg/registry.py`
- `pkg/registry.py` maps numeric keys to generic aliased handlers
- real bug lives in generic handler leaf `pkg/ops/p07.py`

This is stricter than `localize_007`. There is no quoted behavior string to bridge. The localizer has to
recover the correct leaf through:

- checker numeric key `107`
- registry alias `op_invoice`
- generic leaf file `pkg/ops/p07.py`

Also added a direct regression:

- `focused_fix_localization_uses_numeric_registry_bridge_for_generic_handlers`

## Why it mattered

The pre-patch harness missed this shape even with the same bounded repo structure. In the ad hoc probe
artifact:

- `artifacts/repo-fix/2026-07-17/repo-fix-034705-985687c6.json`

the localized shortlist stopped at:

- `pkg/entry.py`
- `pkg/service.py`
- `pkg/registry.py`
- `pkg/ops/p01.py`
- `pkg/ops/p02.py`
- `pkg/ops/p03.py`
- `pkg/ops/p04.py`
- `pkg/ops/p05.py`

and never surfaced `pkg/ops/p07.py`, so semantic mutation spent effort on the wrong generic leaves.

The enabling harness change was narrow:

- protected-evidence bridge extraction now includes multi-digit numeric tokens
- those numeric terms participate in the existing literal/symbol bridge ranking path
- for `107`, that bridge surfaces the `pkg/registry.py` line that points to `op_invoice`, which then
  resolves to `pkg/ops/p07.py`

## Strong proof

### One-task committed manifest

Command:

```bash
REPO_FIX_TASKS=/tmp/px-localize-008-only.json \
REPO_FIX_FOCUSED_RETRIES=0 \
cargo run --quiet --bin professor-x -- --repo-fix-focused --model definitely-not-a-real-model
```

Result:

- pass@1 = `1.000` (`1/1`)
- artifact:
  - `artifacts/repo-fix/2026-07-17/repo-fix-034901-335e82c3.json`

Key evidence:

- `localized_files = [pkg/entry.py, pkg/registry.py, pkg/ops/p07.py, pkg/service.py, ...]`
- winning patch changed only `pkg/ops/p07.py`

The original ad hoc numeric probe also flipped red→green with no usable model output:

- `artifacts/repo-fix/2026-07-17/repo-fix-034901-a9df4b3f.json`

### Harness-only committed manifest

Command:

```bash
REPO_FIX_TASKS=scripts/benchmarks/repo_fix/tasks_localization.json \
REPO_FIX_FOCUSED_RETRIES=0 \
cargo run --quiet --bin professor-x -- --repo-fix-focused --model definitely-not-a-real-model
```

Result:

- pass@1 = `1.000` (`8/8`)
- artifact:
  - `artifacts/repo-fix/2026-07-17/repo-fix-035049-8e1a6f8f.json`

New task evidence:

- `localize_008`
  - passed red→green
  - `localized_files = [pkg/entry.py, pkg/registry.py, pkg/ops/p07.py, pkg/service.py, ...]`
  - winning patch changed only `pkg/ops/p07.py`

### Model-backed committed manifest

Command:

```bash
REPO_FIX_TASKS=scripts/benchmarks/repo_fix/tasks_localization.json \
REPO_FIX_FOCUSED_RETRIES=0 \
cargo run --quiet --bin professor-x -- --repo-fix-focused --model qwen3:8b-q4_K_M
```

Result:

- pass@1 = `1.000` (`8/8`)
- artifact:
  - `artifacts/repo-fix/2026-07-17/repo-fix-035110-a6e6cabf.json`

New task evidence:

- `localize_008`
  - passed red→green
  - `localized_files = [pkg/entry.py, pkg/registry.py, pkg/ops/p07.py, pkg/service.py, ...]`
  - winning patch changed only `pkg/ops/p07.py`

## Interpretation

This extends the committed localization claim one more honest step:

1. The model-backed committed localization manifest improved from `7/7` to `8/8` without regressing the
   earlier bridge tiers.
2. The harness-only committed localization manifest improved from `7/7` to `8/8` too, so the numeric
   dispatch bridge is now closed without any usable model output.

So the next localization gap is no longer inside the current committed manifest. The honest next gap is
harder fixtures where the correct leaf is not recoverable from the current import/symbol/literal/numeric
bridge stack.

## Next

1. Add fixtures where the correct leaf is recoverable only through weaker structural or data-flow evidence,
   not direct literal, constant-symbol, or numeric-key bridges.
2. Push beyond this bounded localization tier into larger, less template-aligned repos.
3. Keep the external-validity boundary explicit: this closes the committed localization suite, not
   open-world repo repair.
