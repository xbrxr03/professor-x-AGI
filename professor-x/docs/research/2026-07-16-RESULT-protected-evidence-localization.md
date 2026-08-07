# Result — Focused Repo Repair Localizes from Protected Verifier Evidence (2026-07-16)

Question: does the Conductor localize only when the verifier output leaks filenames, or can it infer the
 right source file from the protected verifier/checker itself when the failure tail is generic?

## What was built

Focused repo repair localization now uses two evidence streams:

- verifier output text
- protected verifier-file context (`check.py`, explicit verifier scripts named in `--fix-verify`, etc.)

The upgrade does three things:

- reads a bounded slice of protected verifier files for localization only
- extracts import/module hints and focus terms from that protected context
- ranks candidate source files against those hints without ever handing the protected files back to the model

This keeps the original safety boundary:

- protected verifier files are still excluded from candidate rewrites
- the model only sees candidate source files
- the verifier still runs in a temp copy before any apply-back

## Strong proof

Used a synthetic repo with eleven source files:

- real target: `zz_calc.py`
- ten distractors: `aa_alpha.py` ... `aj_kappa.py`
- protected verifier: `check.py`

`check.py` imported `zz_calc.add`, but on failure printed only:

```text
behavior mismatch
```

So the failure tail did NOT name `zz_calc.py`.

Command:

```bash
PROFESSOR_X_FIX_RETRIES=0 \
PROFESSOR_X_DATA_DIR=/tmp/px-localize-data-single.HW57VU \
/home/abrar/professor-x-AGI/professor-x/target/debug/professor-x \
  --profx-fix-apply /tmp/px-localize-proof-single.cKVlTs/repo \
  --fix-verify "python3 check.py" \
  --model qwen3:8b-q4_K_M
```

Result:

- verifier passed
- localized files started with `zz_calc.py`
- changed file: `zz_calc.py`
- applied file: `zz_calc.py`

Post-check:

- `python3 check.py` returned `ok`

Artifact:

- `artifacts/focused-repair/2026-07-16/focused-repair-212314-e2d9a019.json`
- paired diff: `artifacts/focused-repair/2026-07-16/focused-repair-212314-e2d9a019.diff`

## Additional evidence / honesty

A harder two-file generic-tail repo was also run:

- true targets: `yy_textutil.py`, `zz_calc.py`
- many distractors
- verifier output still only printed `behavior mismatch`

The upgraded harness localized the true files first:

- `localized: yy_textutil.py, zz_calc.py, ...`

But the 8B solved only one of the two files in that run, so the task still failed overall.

That means:

- localization is materially better
- generic-tail failures no longer require filename leakage
- this is NOT yet proof that harder multi-file generic-tail repairs are solved end-to-end

## Interpretation

This is the first concrete step toward the missing Conductor localization stage described in the thesis.

The harness can now recover useful file targets from verifier structure, not just from lucky error text.
That is exactly the behavior a local-first harness needs on bigger or messier repos where failure tails are
underspecified.

## Next

1. Add realistic benchmark fixtures where verifier output is generic and localization must come from tests/checkers.
2. Extend localization from protected-file evidence to repo-graph / code-retrieval evidence for larger repos.
3. Keep multi-file generic-tail repair as a separate open challenge; do not treat this result as solving it.
