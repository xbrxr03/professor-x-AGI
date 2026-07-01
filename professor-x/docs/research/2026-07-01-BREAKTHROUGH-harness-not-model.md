# BREAKTHROUGH — the wall is the HARNESS, not the model (2026-07-01)

The session's "8B is the ceiling" verdict was CONFOUNDED. A loop-isolated probe overturns it.

## The measurement
Same frozen qwen3:8b, same renamed variant (worker.py off-by-one), same principle:
| setting | transfer pass |
|---|---|
| FULL agentic loop (behavior-retrieval injects the principle) | **0/8** |
| MODEL ONLY (hand it the buggy file + principle, ask for corrected file, no loop) | **10/10** |

The 8B transfers the principle PERFECTLY (10/10) when it just has to reason+output. The agentic loop
destroys that capability. The wall is the HARNESS, not the model.

## Why the loop fails (diagnosed from transcripts earlier)
- Localization: the loop edits the WRONG file (client.py instead of retry.py) — the probe was HANDED the file.
- Edit-mechanics: fs.hash_edit rejected/duplicate-thrash; fs.write corrupts the body (hallucinates unrelated
  code) — the probe used WHOLE-FILE output (parse-checked), which the model does reliably.
- Thrash/loop-control: duplicate-action blocks burn steps.

## The reframe (earned, openclaw-shaped)
"The cheap model is ALREADY good enough. The harness is what's failing it. Build a MINIMAL, constrained
harness that doesn't corrupt the model's output, and a $400-GPU model becomes a reliable agent."
This is not speculation — it is 10/10 vs 0/8 on the exact transfer that 'failed'. The whole session's
negatives (levers null, skill no-transfer, '8B is the ceiling') were the HARNESS confounding the ruler —
which is itself the honest-eval thesis: most 'model' limitations are mis-measured harness limitations.

## The concrete next build (closes the loop)
The probe's winning recipe = (localization given) + (whole-file corrected output, parse-checked). Port that
INTO the loop: a "rewrite-file" edit mode where, for a small target file, the agent outputs the COMPLETE
corrected file (validated: parses + is a minimal diff), instead of error-prone surgical hash_edit; plus
better localization (point the agent at the buggy file). Then re-run the FULL loop on the variant:
does 0/8 -> high? If yes, the harness fix RECOVERS the model's demonstrated capability in the real agentic
setting -> the vision is alive and buildable on a 3060.

Caveat: 10/10 is one task (off-by-one, single file, localization given). It is strong but narrow; the next
build + re-test in the full loop is what confirms it generalizes to the real agentic setting.
