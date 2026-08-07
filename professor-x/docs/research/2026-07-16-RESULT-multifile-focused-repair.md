# Result — Focused Repo Repair Handles Multi-File Rewrites (2026-07-16)

Question: is the new `--profx-fix` / `--profx-fix-apply` Conductor path still effectively
single-file, or can it localize and apply multiple source-file rewrites in one verified pass?

## What was built

Focused repo repair now supports repeated `FILE: ...` rewrite blocks in one model response.

The harness changes were:

- parse multiple `FILE:` code blocks instead of only one
- keep the old single-candidate fallback when the model returns bare code with no `FILE:` header
- map absolute source-root paths from model output back into the sandbox copy before writing
- record `changed_files` alongside `localized_files` and `applied_files` in the repair artifact

This preserves the original focused-fix safety model:

- verify inside a temp copy first
- only apply back to the source tree after the verifier passes
- emit a reviewable patch and JSON receipt either way

## Strong proof

Used a synthetic repo with two independent failing files:

- `calc.py`
  - bug: `add(a, b)` returned `a - b`
- `textutil.py`
  - bug: `shout(s)` returned `s.lower()`
- `check.py`
  - failed unless BOTH behaviors were fixed

Command:

```bash
PROFESSOR_X_FIX_RETRIES=0 \
PROFESSOR_X_DATA_DIR=/tmp/px-multifile-data.GIuahx \
/home/abrar/professor-x-AGI/professor-x/target/debug/professor-x \
  --profx-fix-apply /tmp/tmp.gixAqtKTZ0/repo \
  --fix-verify "python3 check.py" \
  --model qwen3:8b-q4_K_M
```

Result:

- verifier passed
- localized files: `calc.py`, `textutil.py`
- changed files: `calc.py`, `textutil.py`
- applied files: `calc.py`, `textutil.py`

Post-check:

- `python3 check.py` returned `ok`

Artifact:

- `artifacts/focused-repair/2026-07-16/focused-repair-211242-fe56e756.json`
- paired diff: `artifacts/focused-repair/2026-07-16/focused-repair-211242-fe56e756.diff`

## Interpretation

This matters because the user-facing Conductor path is no longer limited to one rewritten file.

The harness can now:

1. localize multiple likely files from verifier output
2. ask for a bounded multi-file repair
3. verify the combined result before touching the source repo
4. write a receipt that shows which files were localized, changed, and applied

That is still narrower than full repo surgery:

- existing-file rewrites only
- no file creation/deletion/rename path yet
- no broader planning/orchestration across many iterative repair steps

But it clears the main “single-file only” limitation from the first Conductor CLI cut.

## Next

1. Add realistic benchmark fixtures that require multi-file focused repair.
2. Improve localization beyond verifier string matching.
3. Extend trust receipts and review UX for larger repairs.
