# Result — Focused-Fix Pattern Transfer Revived (2026-07-15)

Question: does the old "grow competence" negative still hold once transfer is measured through the
focused-fix harness instead of the old ReAct loop?

## Method

- Harness: `--repo-fix-focused`
- Model: `qwen3:8b-q4_K_M`
- Runner: `cargo run --quiet --bin professor-x --`
- Focused-fix retries: `1`
- Source task: `hard_015`
- Hold-outs:
  - `hard_015_variant` — renamed/relocated version of the same bug family
  - `hard_015_transfer2` — same off-by-one pattern in a different semantic wrapper
- Injection mode: behavior-keyed hint via `REPO_FIX_FOCUSED_HINTS_JSON`
- Hint content: abstract pattern only, not copied code

Injected hint:

> Look for an off-by-one loop bound in the function that controls retries or repeated runs. If the
> code uses `range(limit - 1)` or otherwise performs one fewer iteration than requested, change it so
> the function executes exactly the requested number of attempts/runs.

Two runs were executed:

1. Smoke check at `K=1`
2. Main measurement at `K=3`

The focused-fix harness artifacts for the `K=3` run are:

- Baseline:
  - `artifacts/repo-fix/2026-07-15/repo-fix-202141-e82116d8.json`
  - `artifacts/repo-fix/2026-07-15/repo-fix-202148-69999438.json`
  - `artifacts/repo-fix/2026-07-15/repo-fix-202156-278171aa.json`
- Pattern-injected:
  - `artifacts/repo-fix/2026-07-15/repo-fix-202203-d2195383.json`
  - `artifacts/repo-fix/2026-07-15/repo-fix-202210-06877d13.json`
  - `artifacts/repo-fix/2026-07-15/repo-fix-202216-05812e22.json`

## Result

`K=3`:

| condition | hard_015 | hard_015_variant | hard_015_transfer2 |
| --- | --- | --- | --- |
| baseline focused-fix | 3/3 | 0/3 | 3/3 |
| focused-fix + abstract pattern | 3/3 | 3/3 | 3/3 |

`K=1` smoke check showed the same direction:

| condition | hard_015 | hard_015_variant | hard_015_transfer2 |
| --- | --- | --- | --- |
| baseline focused-fix | 1/1 | 0/1 | 1/1 |
| focused-fix + abstract pattern | 1/1 | 1/1 | 1/1 |

## Interpretation

The old negative does **not** survive unchanged. In the focused-fix harness, an abstract reusable fix
pattern cleanly transfers to the renamed hold-out task.

That matters because the earlier "no transfer / grow competence falsified" claim was measured inside
the old ReAct loop. On this family, the correct conclusion is narrower:

- ReAct-path transfer was negative.
- Focused-fix-path transfer is positive on the renamed hold-out.

This is still only a **partial closure** of the Atlas open loop:

- It is **not** a fail-to-competent crossing on the source task, because `hard_015` is already `3/3`
  at focused-fix baseline.
- It is **not** strong evidence for harder structural transfer, because `hard_015_transfer2` is also
  already `3/3` at baseline.

So the claim we can support now is:

> Focused-fix plus behavior-keyed abstract pattern injection can transfer on a held-out renamed task,
> even though the old ReAct-based grow-competence demo was negative.

## Decision

Atlas's highest-leverage open loop is now partially resolved in the positive direction.

Next experiment:

1. Repeat the same protocol on a family where focused-fix baseline is **not already perfect** on the
   source task and at least one structural hold-out.
2. Measure whether the injected pattern causes a real source crossing and/or a lift on a harder
   structural transfer task.
3. If that repeats, the self-improvement story should move from "possible" to "empirically alive under
   the Conductor harness."
