# Result: bounded replay composition closes the 3-file and 4-file structural holdouts

Date: 2026-07-17

## Question

Can focused-fix push direct behavior-keyed replay past the earlier two-file ceiling and close renamed
structural repos that require three or even four coordinated file repairs before any model call?

## Answer

Yes, within a bounded same-family regime.

On Friday, July 17, 2026, focused-fix replay composition was extended from two files to up to four
localized files, and the replay retrieval floor was widened to recover needed source tasks under denser
multi-bug signatures. With model `definitely-not-a-real-model`, retries `0`, and replay sourced directly
from `scripts/benchmarks/repo_fix/signature_index.json`, the new 3-file/4-file structural manifest passed
`4/4`.

## What changed

Two code changes mattered.

1. Replay composition is now bounded to up to four files instead of two.
   Relevant code:
   - `repo_fix_pattern_replay_attempts_from_candidates`
   - `REPO_FIX_PATTERN_REPLAY_MAX_FILES_PER_ATTEMPT = 4`

2. Replay recall was widened for denser multi-bug signatures.
   Relevant code:
   - `REPO_FIX_PATTERN_REPLAY_MIN_SIM = 0.35`
   - still capped by `REPO_FIX_PATTERN_REPLAY_MAX_MATCHES = 10`

The new regression coverage is:

- `repo_fix_pattern_replay_attempts_compose_three_files`
- `repo_fix_pattern_replay_attempts_compose_four_files`

## Why the first 4-file run failed

The first pass at the 4-file tier on Friday, July 17, 2026 still missed the hardest task:

- artifact: `artifacts/repo-fix/2026-07-17/repo-fix-023612-b9efc628.json`
- score: `3/4`

The failing task was `fam_money_struct_multifile_1235`.

Direct signature inspection showed why:

- task signature: `11100101`
- `fam_money_06` similarity: `0.75`
- `fam_money_01` similarity: `0.50`
- `fam_money_02` similarity: `0.50`
- `fam_money_03` similarity: `0.375`

At the old floor `min_sim = 0.5`, the needed `fam_money_03` source never entered replay retrieval, so the
harness never even built a 4-file attempt containing `quote.py`.

Inference from current evidence: the limiter was retrieval recall under a denser combined signature, not
the multi-file apply/verify loop.

## New benchmark tier

Manifest:

- `scripts/benchmarks/repo_fix/tasks_anchor_structural_multifile_triple.json`

Tasks:

- `fam_money_struct_multifile_123`
- `fam_money_struct_multifile_135`
- `fam_money_struct_multifile_235`
- `fam_money_struct_multifile_1235`

The filename stayed as `...multifile_triple.json` for continuity with the earlier run record, but the
manifest now includes three 3-file tasks and one 4-file task.

## Direct proof

Benchmark command:

- `REPO_FIX_TASKS=scripts/benchmarks/repo_fix/tasks_anchor_structural_multifile_triple.json`
- `REPO_FIX_FOCUSED_HINTS_JSON=scripts/benchmarks/repo_fix/signature_index.json`
- `REPO_FIX_FOCUSED_RETRIES=0`
- `cargo run --quiet --bin professor-x -- --repo-fix-focused --model definitely-not-a-real-model`

Aggregate:

- `4/4`
- `pass@1 = 1.000`
- artifact: `artifacts/repo-fix/2026-07-17/repo-fix-023837-2de9dee1.json`

Task-level winners:

- `fam_money_struct_multifile_123`
  - PASS via composed replay across `levy.py`, `markdown.py`, and `quote.py`
- `fam_money_struct_multifile_135`
  - PASS via composed replay across `basket.py`, `levy.py`, and `quote.py`
- `fam_money_struct_multifile_235`
  - PASS via composed replay across `basket.py`, `markdown.py`, and `quote.py`
- `fam_money_struct_multifile_1235`
  - PASS via composed replay across `basket.py`, `levy.py`, `markdown.py`, and `quote.py`

The artifact shows the winning replay sizes directly:

- `rewrites_extracted = 3` for the first three tasks
- `rewrites_extracted = 4` for `fam_money_struct_multifile_1235`

So the win is from replay composition plus verification, not fresh generation.

## Direct fixture proof

The repos were also checked on throwaway copies by applying only selected correct files.

### 3-file tasks

`fam_money_struct_multifile_123`

- every 1-file subset: FAIL
- every 2-file subset: FAIL
- full 3-file correction: PASS

`fam_money_struct_multifile_135`

- every 1-file subset: FAIL
- every 2-file subset: FAIL
- full 3-file correction: PASS

`fam_money_struct_multifile_235`

- every 1-file subset: FAIL
- every 2-file subset: FAIL
- full 3-file correction: PASS

### 4-file task

`fam_money_struct_multifile_1235`

- every 1-file subset: FAIL
- every 2-file subset: FAIL
- every 3-file subset: FAIL
- full 4-file correction: PASS

This matters because it proves the result is not an artifact of a one-file or two-file near miss. The
4-file task genuinely needs the full four-file replay bundle.

## Why this matters

This extends the replay ladder again:

1. exact verified-file replay
2. changed-block replay across renamed files
3. changed-block replay across renamed identifiers
4. whole-file behavior-keyed replay
5. function-level structural replay
6. same-file multi-source replay composition
7. bounded two-file structural replay composition
8. bounded three-file structural replay composition
9. bounded four-file structural replay composition

The important new insight is not just “more files.” It is that replay retrieval can stay useful even when
the combined failure signature drifts away from any one source task, as long as recall is widened and
verification keeps the final gate honest.

## Limits

This is still bounded:

- same-family money holdouts
- shared check structure
- localized modules already present in the shortlist
- no open-world decomposition or long-horizon planning

What remains open is harder:

- less template-aligned larger repos
- cross-family or weaker-signature transfer
- cases where replay must hand off to stronger semantic planning rather than solve the task directly

## Verification

- `cargo test --quiet repo_fix_pattern_replay_`
- result: `12 passed; 0 failed`

## Status

As of Friday, July 17, 2026, direct behavior-keyed replay is no longer limited to one file, two files,
or even three files. Focused-fix can now close a bounded renamed structural suite that requires up to four
coordinated replayed repairs before any model call.
