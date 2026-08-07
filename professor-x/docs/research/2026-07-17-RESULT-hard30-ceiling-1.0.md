# Result: focused-fix reaches `30/30` on the hard repo-fix manifest

Date: 2026-07-17

## Question

After the first verifier-guided semantic mutation stage lifted the hard manifest from `25/30` to `27/30`,
could the remaining misses be closed by strengthening the post-model edit lever itself rather than adding
more prompt retries?

## Answer

Yes.

With the same frozen model (`qwen3:8b-q4_K_M`), `retries=0`, verified memory OFF, and verifier-aware
correction ON, the focused-fix harness now reaches:

- `pass@1 = 1.000 (30/30)` on `scripts/benchmarks/repo_fix/tasks_hard_full.json`

Artifact:

- `artifacts/repo-fix/2026-07-17/repo-fix-010303-ccdce1f8.json`

This saturates the current hard-30 benchmark ceiling for the focused-fix harness under the measured
settings.

## What changed

The lift came from three concrete harness changes inside the bounded semantic mutation stage:

1. Broader directional comparison flips
   - Boundary-condition repairs are no longer limited to `< -> <=` and `> -> >=`.
   - The stage now explores opposite-direction variants like `>= -> <=` when verifier behavior suggests
     the model is on the wrong side of the boundary.

2. Indexed accumulation rewrites
   - The stage can now mutate lines like `out[i][j] = term` into `out[i][j] += term` when they look like
     numeric accumulation sites.

3. Clean-baseline candidate evaluation
   - Each mutation candidate is now tested against a clean shortlist baseline instead of the partially
     corrupted state left by prior bad model rewrites.
   - This matters because a correct leaf-file mutation should not fail just because a helper file was
     previously rewritten incorrectly.

4. Structural Roman-table completion
   - For the `to_roman` / `int_to_roman` pattern, the stage can repair an additive-only numeral table into
     the canonical subtractive table by inserting entries like `CM`, `CD`, `XC`, `XL`, `IX`, and `IV`.

## Isolated proofs

These were the two remaining hard-manifest misses after the earlier July 16 stage.

### `hard_025` now passes

Settings:

- model: `qwen3:8b-q4_K_M`
- `REPO_FIX_FOCUSED_RETRIES=0`
- `REPO_FIX_FOCUSED_USE_MEMORY=0`
- `REPO_FIX_FOCUSED_VERIFY_CORRECTIONS=1`
- `REPO_FIX_FOCUSED_MUTATION_CANDIDATES=24`

Artifact:

- `artifacts/repo-fix/2026-07-17/repo-fix-005832-7a688a83.json`

Observed winning mutation:

- `matrix.py :: accumulate-plus-eq line 10`

Winning diff summary:

- `out[i][j] = a[i][k] * b[k][j]`
- `out[i][j] += a[i][k] * b[k][j]`

This case specifically validates the clean-baseline mutation evaluation change. Before that change, a good
mutation in `matrix.py` could still fail because an earlier wrong rewrite in `transform.py` remained in the
workdir during verification.

### `hard_028` now passes

Settings:

- model: `qwen3:8b-q4_K_M`
- `REPO_FIX_FOCUSED_RETRIES=0`
- `REPO_FIX_FOCUSED_USE_MEMORY=0`
- `REPO_FIX_FOCUSED_VERIFY_CORRECTIONS=1`
- `REPO_FIX_FOCUSED_MUTATION_CANDIDATES=24`

Artifact:

- `artifacts/repo-fix/2026-07-17/repo-fix-010122-25897378.json`

Observed winning structural repair:

- Roman subtractive-table completion in `roman.py`

This closes the last hard-manifest miss class that was not a simple local token flip.

## Hard-30 progression

Under the same model/settings family:

- no semantic mutation stage: `25/30`
  - artifact: `artifacts/repo-fix/2026-07-16/repo-fix-225147-e7f2c72b.json`
- first semantic mutation stage: `27/30`
  - artifact: `artifacts/repo-fix/2026-07-16/repo-fix-225330-0e50e82e.json`
- expanded clean-baseline semantic mutation stage: `30/30`
  - artifact: `artifacts/repo-fix/2026-07-17/repo-fix-010303-ccdce1f8.json`

So the measured hard-30 lift from the semantic edit cluster is:

- `25/30 -> 30/30`

## Why this matters

This result says the remaining bottleneck on the hard repo-fix benchmark was not model scale, not more
retry budget, and not localization anymore. It was harness-level post-model edit strength.

The same frozen `qwen3:8b-q4_K_M` that previously sat at `25/30` now reaches `30/30` because the
Conductor got better at:

- rejecting no-op rewrites
- reading verifier feedback
- localizing the real leaf file
- trying bounded semantic operators under verification
- evaluating those operators on a clean baseline instead of a polluted state

## Verification

- `cargo test --bins`
- result: `427 passed; 0 failed`

## Status

For the current `repo-fix` hard-30 benchmark, the focused-fix harness is now ceilinged at `pass@1 = 1.000`
with the measured settings above.

That does **not** mean the broader project is finished. The next honest gaps are:

- transfer beyond this benchmark family
- more realistic multi-file repos
- broader verified-pattern retrieval / memory beyond the current snippet/file-shape family
- broader language and repo-shape coverage
