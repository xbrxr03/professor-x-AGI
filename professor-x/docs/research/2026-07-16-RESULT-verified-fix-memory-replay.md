# Result — Verified-Fix Memory Replays Before the Model Call (2026-07-16)

Question: is "verified-fix memory" only a prompt-hint mechanism, or is it wired into focused-fix
dispatch as an actual replay primitive?

## What was built

Focused-fix now has two explicit memory controls:

- `REPO_FIX_FOCUSED_RECORD_MEMORY=1`
  - on a verified focused-fix pass, persist a signature-keyed memory entry to
    `PROFESSOR_X_DATA_DIR/repo_fix_verified_memory.json`
- `REPO_FIX_FOCUSED_USE_MEMORY=1`
  - before spending a model call, try a direct replay from the memory index
  - if replay does not solve the task, fall back to the normal focused-fix prompt path

The stored entry includes:

- failure signature
- corrected module name
- exact corrected file contents
- source task metadata
- model and harness commit

## Strong proof

Used an isolated temp data dir:

- `PROFESSOR_X_DATA_DIR=/tmp/px-memdemo`
- manifest: only `hard_015`

Step 1: record a verified fix

```bash
PROFESSOR_X_DATA_DIR=/tmp/px-memdemo \
REPO_FIX_TASKS=/tmp/px-hard015-only.json \
REPO_FIX_FOCUSED_RECORD_MEMORY=1 \
cargo run --quiet --bin professor-x -- --repo-fix-focused --model qwen3:8b-q4_K_M
```

Result:

- pass `1/1`
- memory file created at `/tmp/px-memdemo/repo_fix_verified_memory.json`
- stored entry:
  - `id = hard_015_verified`
  - `signature = 0`
  - `buggy_module = retry.py`
  - corrected file body stored verbatim

Step 2: replay with a bogus model name

```bash
PROFESSOR_X_DATA_DIR=/tmp/px-memdemo \
REPO_FIX_TASKS=/tmp/px-hard015-only.json \
REPO_FIX_FOCUSED_USE_MEMORY=1 \
cargo run --quiet --bin professor-x -- --repo-fix-focused --model definitely-not-a-real-model
```

Result:

- pass `1/1`
- solver line:

> `PASS [verified-memory: replayed verified memory into retry.py (signature match 100%)]`

This matters because `definitely-not-a-real-model` is not usable for generation. The run passed anyway,
so the harness must have solved the task by replaying verified memory before any model call.

Artifact from the replay proof:

- `artifacts/repo-fix/2026-07-16/repo-fix-204906-6341ad62.json`

## Interpretation

This is a real Conductor primitive, not just prompt decoration.

The harness can now:

1. remember a verified exact fix
2. route by failure signature
3. replay the fix before paying model latency or risking model error
4. fall back to focused-fix generation if replay is absent or insufficient

That is narrower than general skill transfer, but it is operationally important:

- exact recurring problems become near-free
- small models stop paying repeated inference costs on solved fault families
- the memory layer now exists in the harness, not only in experiment scripts

## Limits

- replay is currently explicit/env-gated, not yet the default product path
- benchmark contamination is still a real risk if memory is enabled carelessly during eval
- replay currently targets exact module matches; renamed/structural adaptation still depends on the
  focused model path

## Next

1. Add a non-benchmark user path that enables this memory by default.
2. Keep benchmark mode clean by default.
3. Combine replay memory with the next missing Conductor stage: localization.
