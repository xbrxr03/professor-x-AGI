# Result — Localization Manifest Extends Through Multi-Hop Generic-Alias Bridge (2026-07-17)

Question: does the committed localization benchmark still hold after adding a harder generic-dispatch
case where the checker literal must first bridge through an intermediate key table before a registry of
generic aliases can reveal the right leaf, and can the full committed localization manifest still close
with no usable model output?

## What was added

Added a new committed localization task:

- `scripts/benchmarks/repo_fix/localize_009`

Shape:

- `check.py` calls `run_case("invoice", 2, 3)`
- `pkg/entry.py -> pkg/service.py -> pkg/registry.py`
- `pkg/registry.py` maps behavior literals to intermediate keys such as `CASE_107`
- a separate generic alias table maps those keys to `slot_107`
- real bug lives in generic leaf `pkg/ops/p07.py`

This is stricter than `localize_008`. The winning handler line no longer contains the original checker
literal or a semantically named alias like `op_invoice`. The localizer has to recover the right leaf
through:

- checker literal `"invoice"`
- intermediate key `CASE_107`
- generic alias `slot_107`
- generic leaf file `pkg/ops/p07.py`

Also added a direct regression:

- `focused_fix_localization_uses_multihop_generic_registry_bridge`

## Why it mattered

The pre-patch harness missed this shape even with the same bounded repo structure. In the ad hoc probe
artifact:

- `artifacts/repo-fix/2026-07-17/repo-fix-035721-d0b1230f.json`

the localized shortlist stopped at:

- `pkg/entry.py`
- `pkg/registry.py`
- `pkg/service.py`
- `pkg/ops/p01.py`
- `pkg/ops/p02.py`
- `pkg/ops/p03.py`
- `pkg/ops/p04.py`
- `pkg/ops/p05.py`

and never surfaced `pkg/ops/p07.py`, so semantic mutation spent effort on the wrong generic leaves.

The enabling harness change was still bounded:

- matched literal/numeric evidence now seeds a bounded frontier of follow-on bridge terms
- focus terms and numeric tokens extracted from a matched line can trigger the next bridge step
- symbol/import resolution still happens on each matched line, but it no longer requires the winning alias
  line to share the original checker literal directly

That let the bridge step carry:

- `"invoice"` -> `CASE_107`
- `CASE_107` -> `slot_107`
- `slot_107` -> `pkg/ops/p07.py`

## Strong proof

### One-task committed manifest

Command:

```bash
REPO_FIX_TASKS=/tmp/px-localize-009-only.json \
REPO_FIX_FOCUSED_RETRIES=0 \
cargo run --quiet --bin professor-x -- --repo-fix-focused --model definitely-not-a-real-model
```

Result:

- pass@1 = `1.000` (`1/1`)
- artifact:
  - `artifacts/repo-fix/2026-07-17/repo-fix-040157-117bbe6d.json`

Key evidence:

- `localized_files = [pkg/entry.py, pkg/registry.py, pkg/service.py, pkg/ops/p07.py, ...]`
- winning patch changed only `pkg/ops/p07.py`

The original ad hoc generic-bridge probe also flipped red→green with no usable model output after the
patch:

- `artifacts/repo-fix/2026-07-17/repo-fix-035955-f39311c0.json`

### Harness-only committed manifest

Command:

```bash
REPO_FIX_TASKS=scripts/benchmarks/repo_fix/tasks_localization.json \
REPO_FIX_FOCUSED_RETRIES=0 \
cargo run --quiet --bin professor-x -- --repo-fix-focused --model definitely-not-a-real-model
```

Result:

- pass@1 = `1.000` (`9/9`)
- artifact:
  - `artifacts/repo-fix/2026-07-17/repo-fix-040243-0f557d23.json`

New task evidence:

- `localize_009`
  - passed red→green
  - `localized_files = [pkg/entry.py, pkg/registry.py, pkg/service.py, pkg/ops/p07.py, ...]`
  - winning patch changed only `pkg/ops/p07.py`

### Model-backed committed manifest

Command:

```bash
REPO_FIX_TASKS=scripts/benchmarks/repo_fix/tasks_localization.json \
REPO_FIX_FOCUSED_RETRIES=0 \
cargo run --quiet --bin professor-x -- --repo-fix-focused --model qwen3:8b-q4_K_M
```

Result:

- pass@1 = `1.000` (`9/9`)
- artifact:
  - `artifacts/repo-fix/2026-07-17/repo-fix-040234-0bbaac1d.json`

New task evidence:

- `localize_009`
  - passed red→green
  - `localized_files = [pkg/entry.py, pkg/registry.py, pkg/service.py, pkg/ops/p07.py, ...]`
  - winning patch changed only `pkg/ops/p07.py`

## Interpretation

This extends the committed localization claim one more honest step:

1. The model-backed committed localization manifest improved from `8/8` to `9/9` without regressing the
   earlier bridge tiers.
2. The harness-only committed localization manifest improved from `8/8` to `9/9` too, so this multi-hop
   generic-alias bridge is now closed without any usable model output.

So the next localization gap is no longer inside the current committed manifest. The honest next gap is
harder fixtures where the correct leaf is recoverable only through weaker structural or data-flow evidence
than the current bounded import/symbol/literal/numeric bridge frontier.

## Next

1. Add fixtures where the correct leaf is recoverable only through weaker structural or data-flow evidence,
   not direct literal, constant-symbol, numeric-key, or bounded multi-hop bridge paths.
2. Push beyond this bounded localization tier into larger, less template-aligned repos.
3. Keep the external-validity boundary explicit: this closes the committed localization suite, not
   open-world repo repair.
