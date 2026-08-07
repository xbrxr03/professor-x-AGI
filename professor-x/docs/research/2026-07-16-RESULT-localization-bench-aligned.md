# Result — Focused Repo-Fix Benchmark Now Measures Localization Honestly (2026-07-16)

Question: does the focused repo-fix benchmark still bypass the real Conductor localization stage, and
can it recover the right file when import structure alone stops being enough?

## What was wrong

Two benchmark/harness mismatches were present:

1. The focused repo-fix benchmark still used a flat top-level `.py` listing instead of the real
   recursive focused localizer used by `--profx-fix`.
2. Python verifier reruns could falsely stay red after a correct rewrite because stale `__pycache__`
   bytecode was reused inside the same sandbox.

That second bug was real, not hypothetical. A benchmark task rewrote `zz_calc.py` from `a - b` to
`a + b`, the diff was correct, but `python3 check.py` still failed until the stale bytecode issue was
fixed.

## What was built

The focused benchmark path now shares the same core localization behavior as the product repair path:

- recursive source-file discovery
- protected verifier-file context for localization
- deeper bounded internal import-graph ranking behind imported entrypoints
- named symbol/call-chain ranking behind those entrypoints
- ranked candidate shortlist with `localized_files` recorded in the artifact

Verifier execution is now cache-safe for Python tasks:

- clear `__pycache__` / `.pyc` files before each repo-fix verifier run
- set `PYTHONDONTWRITEBYTECODE=1`

This fix is covered by a regression test:

- `repo_fix_verify_ignores_stale_python_bytecode_after_rewrite`

## New localization manifest

Added:

- `scripts/benchmarks/repo_fix/tasks_localization.json`

Tasks:

1. `localize_001`
   - generic verifier tail
   - many distractor top-level files
   - real target: `zz_calc.py`
2. `localize_002`
   - generic verifier tail
   - nested real target
   - real target: `pkg/metrics/adder.py`
3. `localize_003`
   - generic verifier tail
   - checker imports an API entrypoint
   - real bug lives one import hop behind it
   - real target: `pkg/metrics/adder.py` via `pkg/api.py`
4. `localize_004`
   - generic verifier tail
   - checker imports an entrypoint
   - real bug lives more than three import hops behind it
   - real target: `pkg/metrics/adder.py` via
     `pkg/entry.py -> pkg/service.py -> pkg/registry.py -> pkg/pipeline.py -> pkg/metrics/adder.py`
5. `localize_005`
   - generic verifier tail
   - checker imports a specialized entrypoint
   - repo fans out into many imported sibling modules
   - real bug only stands out if the shortlist follows the named call chain
   - real target: `pkg/ops/invoice_total.py` via
     `pkg/entry.py -> pkg/service.py -> pkg/registry.py -> pkg/ops/invoice_total.py`
6. `localize_006`
   - generic verifier tail plus data-key evidence
   - checker passes a literal key into a generic dispatch chain
   - registry fans out into aliased sibling handlers with generic leaf filenames
   - real bug only stands out if the localizer bridges from the protected verifier literal through the
     registry/alias layer to the generic leaf
   - real target: `pkg/ops/p07.py`

These tasks are designed specifically to measure localization, not just code editing.

## Additional harness bug uncovered and fixed

Adding `localize_006` surfaced a second issue in the focused-fix loop:

- the model could choose the right leaf file but return its current contents unchanged
- the old harness counted that as a parsed rewrite, then simply failed verify with no actual edit

That is now fixed in both the benchmark and product repair paths:

- focused-fix detects unchanged-file echoes before apply
- it then runs a targeted self-correction pass on the file(s) the model already selected
- benchmark artifacts now record focused-fix attempt previews so residual misses are inspectable

## Strong proof

Command:

```bash
REPO_FIX_TASKS=scripts/benchmarks/repo_fix/tasks_localization.json \
REPO_FIX_FOCUSED_RETRIES=0 \
REPO_FIX_FOCUSED_USE_MEMORY=0 \
cargo run --quiet --bin professor-x -- --repo-fix-focused --model qwen3:8b-q4_K_M
```

Result:

- pass@1 = `1.000` (`6/6`)
- artifact:
  - `artifacts/repo-fix/2026-07-16/repo-fix-222312-1c560ca9.json`

Artifact evidence:

- `localize_001`
  - `localized_files[0] = zz_calc.py`
  - pass red→green
- `localize_002`
  - `localized_files[0] = pkg/metrics/adder.py`
  - pass red→green
- `localize_003`
  - `localized_files = [pkg/metrics/adder.py, pkg/api.py, ...]`
  - pass red→green
- `localize_004`
  - `localized_files = [pkg/entry.py, pkg/service.py, pkg/registry.py, pkg/pipeline.py, pkg/metrics/adder.py, ...]`
  - pass red→green
- `localize_005`
  - `localized_files = [pkg/entry.py, pkg/service.py, pkg/registry.py, pkg/ops/invoice_total.py, ...]`
  - initial model output could still be a no-op echo of `pkg/ops/invoice_total.py`
  - the new no-op detector forced a targeted self-correction on that leaf
  - pass red→green
- `localize_006`
  - `localized_files` includes `pkg/registry.py` and `pkg/ops/p07.py`
  - the literal/registry bridge recovered the generic leaf behind the data key
  - pass red→green

## Interpretation

This closes an important evidence gap:

- the benchmark path no longer sidesteps the Conductor localizer
- localization is now measured directly with dedicated fixtures
- Python verifier reruns no longer produce false negatives from stale bytecode
- focused-fix no longer treats unchanged-file echoes as legitimate repair attempts

That makes the harness claim materially stronger. We now have artifact-backed proof that the focused
benchmark can recover the correct file from generic verifier tails in top-level, nested-path,
transitive-entrypoint, deeper multi-hop import-graph, named symbol-chain, and literal registry/alias
bridge cases, while also recovering from one real model failure mode that would otherwise hide behind a
parsed-but-no-op rewrite.

## Next

1. Add harder localization fixtures where the right file is not recoverable from imports or named call chains alone.
2. Extend beyond protected-file evidence into deeper repo-graph / code-retrieval localization.
3. Keep multi-file generic-tail repair as a separate challenge; this result proves localization and
   verifier correctness, not all harder repair reasoning.
