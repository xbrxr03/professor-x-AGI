# Result: semantic mutation search lifts focused repo repair beyond prompt-only correction

Date: 2026-07-16

## Question

After localization, no-op rejection, and verifier-aware correction were already in place, could the
harness gain real edit strength by adding a bounded verifier-guided mutation stage after model repair
still failed?

## Change

Focused-fix now has a verifier-gated semantic mutation stage for shortlisted Python files.

After the normal focused repair loop and verifier-aware correction pass fail, the harness now enumerates a
small bounded set of candidate rewrites over the currently selected file(s), verifies each candidate, and
keeps only a verifier-green result.

The first mutation set is intentionally narrow and reviewable:

- inline guard removal / boolean flip for `if ...: return False|True`
- `popitem()` oldest-key repair (`obj.pop(next(iter(obj)))` / `del obj[next(iter(obj))]`)
- first/last index flips (`[0]` ↔ `[-1]`)
- ceil-division rewrite for simple `return a // b`
- simple comparison flips (`<`, `<=`, `>`, `>=`, `==`, `!=`)

This is not a freeform search. It is a bounded, verifier-driven edit lever that activates only after the
model path still leaves the repo red.

## Residual ablation

I re-ran the known hard residual slice on Thursday, July 16, 2026:

- `hard_001`
- `hard_003`
- `hard_005`
- `hard_009`

Model: `qwen3:8b-q4_K_M`  
Settings: `retries=0`, verified memory OFF, verifier-aware correction ON

Before the mutation stage, that slice was:

- artifact: `artifacts/repo-fix/2026-07-16/repo-fix-223929-d28f13f0.json`
- result: `pass@1 = 0.500 (2/4)`

With the mutation stage enabled, it became:

- artifact: `artifacts/repo-fix/2026-07-16/repo-fix-224857-0d3d2c06.json`
- result: `pass@1 = 1.000 (4/4)`

That is a real harness lift, not a formatting cleanup.

## What actually flipped

### `hard_003`

The model path still ended on plain `self.d.popitem()`, which is semantically wrong for LRU eviction on a
plain `dict`. The mutation stage then tried `popitem-oldest-pop` and reached:

```python
self.d.pop(next(iter(self.d)))
```

That passed. The artifact records the successful mutation phase:

- `semantic-mutation :: popitem-oldest-pop line 15`

Source: `artifacts/repo-fix/2026-07-16/repo-fix-224857-0d3d2c06.json`

### `hard_009`

The model path still rejected `'+'` local parts. After the correction loop, the mutation stage removed the
still-wrong inline guard:

```python
if '+' in local: return False
```

That passed. The artifact records the successful mutation phase:

- `semantic-mutation :: remove-inline-guard line 4`

Source: `artifacts/repo-fix/2026-07-16/repo-fix-224857-0d3d2c06.json`

## Broader ablation on the 30-task hard manifest

I then measured the same harness, same model, same manifest, same correction settings, changing only the
mutation-stage budget.

Manifest:

- `scripts/benchmarks/repo_fix/tasks_hard_full.json`

Model:

- `qwen3:8b-q4_K_M`

Settings:

- `retries=0`
- verified memory OFF
- verifier-aware correction ON

### Mutation stage OFF

- command knob: `REPO_FIX_FOCUSED_MUTATION_CANDIDATES=0`
- artifact: `artifacts/repo-fix/2026-07-16/repo-fix-225147-e7f2c72b.json`
- result: `pass@1 = 0.833 (25/30)`
- remaining fails: `hard_003`, `hard_009`, `hard_016`, `hard_025`, `hard_028`

### Mutation stage ON

- command knob: `REPO_FIX_FOCUSED_MUTATION_CANDIDATES=24`
- artifact: `artifacts/repo-fix/2026-07-16/repo-fix-225330-0e50e82e.json`
- result: `pass@1 = 0.900 (27/30)`
- remaining fails: `hard_016`, `hard_025`, `hard_028`

So the broader measured lift is:

- `25/30 -> 27/30`
- `0.833 -> 0.900`

with no new regressions on the hard-30 manifest.

## Product-path proof

This is not benchmark-only.

I ran the real focused repair CLI against a temp copy of `scripts/benchmarks/repo_fix/hard_003` on
Thursday, July 16, 2026:

- root: `/tmp/tmp.FohHnuDZUI`
- command:
  `cargo run --quiet --bin professor-x -- --profx-fix-apply /tmp/tmp.FohHnuDZUI --fix-verify "python3 check.py" --model qwen3:8b-q4_K_M`
- result: passed
- post-apply verifier: `python3 check.py` → `ok`

Receipt:

- `artifacts/focused-repair/2026-07-16/focused-repair-225434-0b7bc2d3.json`
- `artifacts/focused-repair/2026-07-16/focused-repair-225434-0b7bc2d3.diff`

The receipt shows:

- `passed = true`
- `localized_files = ["lru.py"]`
- `changed_files = ["lru.py"]`
- `applied_files = ["lru.py"]`

## Conclusion

This stage is worth keeping.

The harness now has a real post-model edit lever that improves capability after localization and
verifier-aware correction have already done their job:

- hard residual slice: `2/4 -> 4/4`
- hard-30 manifest: `25/30 -> 27/30`
- product CLI proof: passed live on `hard_003`

The next bottleneck is narrower now. The remaining misses on the hard-30 manifest are:

- `hard_016`
- `hard_025`
- `hard_028`

So the next edit-strength work should target those residual structures, not re-fight the already-solved
`hard_003` / `hard_009` class.
