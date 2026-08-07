# Result: verified pattern memory replays across renamed identifiers

Date: 2026-07-17

## Question

Was July 17's verified-pattern replay result only a renamed-file trick?

Specifically: after recording one verified source fix, can focused-fix replay the same changed line block
into a localized holdout where the file name changed and the local identifiers/API names changed too, all
before any model call?

## Answer

Yes, within a still-bounded regime.

On 2026-07-17, verified-pattern memory was extended from exact changed-region matching to
identifier-agnostic changed-region replay. After that change, two anchor-family holdouts passed with model
`definitely-not-a-real-model` via `pattern-memory`:

- `fam_money_anchor_2`
- `fam_interval_anchor_4`

In both cases, the winning edit was replayed before model generation and the holdout file used different
local identifiers than the recorded source fix.

## What changed

The replay path no longer depends only on a byte-for-byte match of the remembered changed region.

It now:

1. Builds a placeholder template from the remembered old/new changed region pair.
2. Treats non-keyword identifiers as renameable slots.
3. Scans localized candidate files for a unique window with the same normalized identifier pattern.
4. Replays the remembered corrected region using the candidate file's real identifiers.

That keeps the transfer bounded and deterministic while covering simple API renames that the earlier exact
matcher could not reach.

## Clean proof

### 1. Money-family anchor

First, a real source fix was recorded with `qwen3:8b-q4_K_M`:

- source record: `artifacts/focused-repair/2026-07-17/focused-repair-012454-c9618036.json`
- changed source file: `discount.py`

Then the holdout `fam_money_anchor_2` was run with:

- `REPO_FIX_FOCUSED_USE_MEMORY=1`
- model `definitely-not-a-real-model`

The earlier exact matcher failed on that same holdout:

- pre-fix failure artifact: `artifacts/repo-fix/2026-07-17/repo-fix-012457-684f30ff.json`
- result: `0/1`
- no `pattern-memory` phase appeared; the harness fell through to semantic mutation after model failure

After the identifier-agnostic matcher landed, the same holdout passed:

- success artifact: `artifacts/repo-fix/2026-07-17/repo-fix-012917-d712ccc1.json`
- result: `1/1`
- task id: `fam_money_anchor_2`
- `localized_files = ["quote.py", "basket.py", "levy.py", "markdown.py"]`
- `focused_attempts[0].phase = "pattern-memory"`
- `focused_attempts[0].output_preview = "replayed verified pattern from \`fam_money_02_fb8c8aef\` into \`markdown.py\` (signature match 100%)"`

The replayed repair crossed renamed identifiers:

- source bug: `return cents - cents * pct // 1000`
- source fix: `return cents - (cents * pct) // 100`
- holdout bug: `return amount - amount * rate // 1000`
- holdout fix: `return amount - (amount * rate) // 100`

### 2. Interval-family anchor

Second, a different real source fix was recorded with `qwen3:8b-q4_K_M`:

- source record: `artifacts/focused-repair/2026-07-17/focused-repair-012958-9c6f0efe.json`
- changed source file: `schedule.py`

The holdout `fam_interval_anchor_4` also failed under the old exact matcher:

- pre-fix failure artifact: `artifacts/repo-fix/2026-07-17/repo-fix-012959-713b85be.json`
- result: `0/1`
- again, no `pattern-memory` phase appeared

After the matcher extension and newline-fragility fix, the same holdout passed with the fake model:

- success artifact: `artifacts/repo-fix/2026-07-17/repo-fix-013153-bc67f441.json`
- result: `1/1`
- task id: `fam_interval_anchor_4`
- `localized_files = ["planner.py", "spans.py"]`
- `focused_attempts[0].phase = "pattern-memory"`
- `focused_attempts[0].output_preview = "replayed verified pattern from \`fam_interval_04_fb8c8aef\` into \`planner.py\` (signature match 100%)"`

The replay again crossed renamed identifiers:

- source bug: `return sum(s - e for s, e in consolidate(ivs))`
- source fix: `return sum(e - s for s, e in consolidate(ivs))`
- holdout bug: `return sum(s - e for s, e in consolidate(items))`
- holdout fix: `return sum(e - s for s, e in consolidate(items))`

## Why this matters

This is stronger than the earlier `variant_matrix` proof.

The harness is no longer limited to:

- exact same-file replay
- changed-region replay where the local variable names are identical

It can now reuse a verified repair pattern across renamed files and renamed local APIs when the failure
signature matches and the changed line block is still structurally isomorphic.

That is a real step toward behavior-keyed retrieval, even though it is still much narrower than general
structural transfer.

## Limits

This is still not broad transfer.

The validated regime is still:

- same behavioral signature
- near-isomorphic local bug shape
- one uniquely matchable changed line/block
- simple identifier renaming rather than deeper structural rewriting

So the next honest gap remains:

- harder structural holdouts
- replay that needs more than a single local line/block
- retrieval keyed by behavior/mechanism rather than mostly by local syntax shape

## Verification

- `cargo test --quiet repo_fix_pattern_replay_candidates`
- result: `3 passed; 0 failed`

## Status

As of 2026-07-17, verified-pattern memory has three demonstrated levels:

1. exact verified-file replay
2. changed-block replay across renamed files
3. changed-block replay across renamed files with renamed identifiers

That is real transfer, but still bounded transfer.
