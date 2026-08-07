# Result — Localization Manifest Extends Through Constant-Symbol Bridge (2026-07-17)

Question: does the committed localization benchmark still hold after adding a harder generic-dispatch
case where the checker literal must bridge through a constants module before the registry/alias layer,
and can the full committed localization manifest now close without any model output?

## What was added

Added a new committed localization task:

- `scripts/benchmarks/repo_fix/localize_007`

Shape:

- `check.py` calls `run_case("invoice", 2, 3)`
- `pkg/entry.py -> pkg/service.py -> pkg/registry.py`
- `pkg/registry.py` maps constants imported from `pkg/kinds.py`
- real bug lives in generic handler leaf `pkg/ops/p07.py`

This is stricter than `localize_006`. The checker literal is not used directly in the registry table;
the localizer has to bridge:

- checker literal `"invoice"`
- to constant symbol `INVOICE`
- to registry alias `op_invoice`
- to generic leaf file `pkg/ops/p07.py`

Also added a direct regression:

- `focused_fix_localization_uses_constant_registry_bridge_for_generic_handlers`

## Strong proof

### Model-backed committed manifest

Command:

```bash
REPO_FIX_TASKS=scripts/benchmarks/repo_fix/tasks_localization.json \
REPO_FIX_FOCUSED_RETRIES=0 \
cargo run --quiet --bin professor-x -- --repo-fix-focused --model qwen3:8b-q4_K_M
```

Result:

- pass@1 = `1.000` (`7/7`)
- artifact:
  - `artifacts/repo-fix/2026-07-17/repo-fix-034257-a1140583.json`

New task evidence:

- `localize_007`
  - passed red→green
  - `localized_files = [pkg/entry.py, pkg/registry.py, pkg/kinds.py, pkg/ops/p07.py, ...]`
  - winning patch changed only `pkg/ops/p07.py`

### Harness-only committed manifest

Command:

```bash
REPO_FIX_TASKS=scripts/benchmarks/repo_fix/tasks_localization.json \
REPO_FIX_FOCUSED_RETRIES=0 \
cargo run --quiet --bin professor-x -- --repo-fix-focused --model definitely-not-a-real-model
```

Result:

- pass@1 = `1.000` (`7/7`)
- artifact:
  - `artifacts/repo-fix/2026-07-17/repo-fix-034230-c9e96e3c.json`

Important detail:

- `localize_007` still passed with no usable model output
- `focused_attempts` shows:
  - `primary-error`
  - `semantic-mutation`
- winning mutation:
  - `pkg/ops/p07.py :: arith-minus-to-plus line 2`

The former harness-only holdout also closed on Friday, July 17, 2026:

- `localize_004`
  - deeper multi-hop import-graph case
  - localized into `[pkg/entry.py, pkg/service.py, pkg/registry.py, pkg/pipeline.py, pkg/metrics/adder.py, ...]`
  - now passes with no usable model output
  - winning mutation:
    - `pkg/metrics/adder.py :: arith-minus-to-plus line 2`
  - direct one-task artifact:
    - `artifacts/repo-fix/2026-07-17/repo-fix-034142-fb5594a7.json`

The enabling harness change was narrow:

- semantic mutation no longer stops at `last_rewrite_targets + first 4 localized files`
- it now also reaches the first extra non-wiring deep leaf candidates beyond that wiring chain
- for `localize_004`, that meant `pkg/metrics/adder.py` entered mutation and closed the task without a model

## Interpretation

This extends the localization claim in two honest ways:

1. The committed model-backed localization manifest improved from `6/6` to `7/7` without regressing the
   older cases.
2. The harness-only surface is now fully closed too: the same committed manifest now closes `7/7` with no
   usable model output, including the older deeper-hop `localize_004` miss and the new constant-symbol
   bridge case `localize_007`.

So the next localization gap is no longer inside this committed manifest. The honest next gap is harder
fixtures where the correct leaf is recoverable only through weaker structural or data-flow evidence than
the current import/symbol/literal bridge stack.

## Next

1. Add harder fixtures where the correct leaf is recoverable only through weaker structural or data-flow
   evidence, not direct literal/alias bridges.
2. Push beyond this bounded localization tier into larger, less template-aligned repos.
3. Keep the broader external-validity gap explicit: this result closes the committed localization suite,
   not open-world repo repair.
