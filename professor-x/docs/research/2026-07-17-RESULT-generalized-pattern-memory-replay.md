# Result: verified memory replays a real fix pattern across renamed files

Date: 2026-07-17

## Question

Can verified-fix memory do more than exact file replay?

Specifically: after recording one verified fix, can the harness reuse the changed region of that fix in a
different localized file with the same behavioral fault signature, even if the filename changed, and do it
before any model call?

## Answer

Yes, within a bounded regime.

On 2026-07-17, focused-fix proved that verified memory can transfer a real line-block repair across
renamed files under a matching failure signature:

- source task recorded once with a real model
- renamed variant solved later with `definitely-not-a-real-model`
- winning solver: `verified-pattern-memory`
- clean memory index stayed at exactly one entry after the variant run

Artifacts:

- source record: `artifacts/focused-repair/2026-07-17/focused-repair-011728-570c4f44.json`
- renamed-file benchmark proof: `artifacts/repo-fix/2026-07-17/repo-fix-011900-45dd4378.json`

## What changed

The memory path now stores enough structure to do bounded transfer, not just exact replay.

1. Verified-memory entries now keep both the original buggy file and the corrected file.
2. The harness derives the changed line block between those two versions.
3. Before any model call, focused-fix now tries to replay that changed block into localized candidate
   files when:
   - the fault signature is similar enough
   - the candidate is not a protected verifier/test file
   - the old changed block appears exactly once in the candidate file
4. Memory recording is now explicit instead of incidental:
   - record only when `PROFESSOR_X_FIX_RECORD_MEMORY=1` or `REPO_FIX_FOCUSED_RECORD_MEMORY=1`
   - `verified-*` solvers do not write new memory entries

That last point matters because a clean proof requires the memory corpus to stay stable while replay is
being tested.

## Clean proof

### 1. Record a source fix once

Using `qwen3:8b-q4_K_M` with recording enabled, the harness repaired the source task and stored one entry
under `PROFESSOR_X_DATA_DIR/repo_fix_verified_memory.json`.

That stored entry contains:

- `buggy_module = "matrix.py"`
- `buggy_file` with the broken accumulation line
- `corrected_file` with the verified `+=` fix

### 2. Solve a renamed variant with a fake model

Using the same data dir but only `REPO_FIX_FOCUSED_USE_MEMORY=1`, the focused benchmark solved a renamed
variant task whose buggy leaf was `pkg/matrix_alias.py`.

Key artifact facts from `repo-fix-011900-45dd4378.json`:

- `passed = 1`, `ran = 1`
- task id: `variant_matrix`
- `localized_files = ["pkg/matrix_alias.py"]`
- `focused_attempts[0].phase = "pattern-memory"`
- `focused_attempts[0].output_preview = "replayed verified pattern from \`source_task_fb8c8aef\` into \`pkg/matrix_alias.py\` (signature match 100%)"`

The diff is the real repair:

- `out[i][j] = a[i][k] * b[k][j]`
- `out[i][j] += a[i][k] * b[k][j]`

No model generation was needed for the winning attempt.

### 3. Confirm the index stayed clean

After the variant run, the clean data dir still contained exactly one verified-memory entry:

- `id = "source_task_fb8c8aef_verified"`

That means the success came from replaying the recorded source pattern, not from silently writing a new
variant-specific exact-memory entry during the proof.

## Why this matters

This upgrades verified memory from exact same-file replay to a narrow but real transfer mechanism:

- remember a verified fix once
- localize a new repo
- reuse the verified changed region in the new localized file
- verify it before ever calling the model

That is materially closer to the Conductor thesis than pure exact replay, because the harness is now
reusing a verified repair pattern rather than a single frozen file instance.

## Limits

This is still not broad structural transfer.

The validated regime here is:

- same behavioral signature
- near-isomorphic local bug shape
- a changed region that can be matched uniquely in the new file

So the honest next gap is broader transfer beyond the current snippet/file-shape family:

- harder structural holdouts
- cases where the fix is not a single replayable changed block
- behavior-keyed retrieval that lifts pass@1 on harder families rather than only renamed variants

## Verification

- `cargo test --quiet repo_fix_`
- result: `17 passed; 0 failed`

## Status

As of 2026-07-17, focused-fix transfer is no longer limited to:

- abstract prompt hints only
- exact verified-file replay only

It now includes verified line-block pattern replay across renamed localized files under verifier
signatures, with a clean proof that does not depend on a real model being available at replay time.

Later on 2026-07-17, this replay path was extended one step further to survive renamed identifiers too; see
`docs/research/2026-07-17-RESULT-identifier-agnostic-pattern-memory-replay.md`.
