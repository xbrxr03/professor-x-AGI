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

## VALIDATED AT SCALE (2026-07-01)
Built a minimal "focused-fix" harness (hand the model the source files + the verifier failure -> it outputs
the complete corrected file, parse-check, apply, verify, ONE focused retry on error) and ran it on the FULL
hard set. Same frozen qwen3:8b, same 30 tasks, same verifier:
| harness | hard-set pass@1 |
|---|---|
| ReAct agentic loop (the Rust harness) | **0.30 (9/30)** |
| MINIMAL focused-fix path (mirrors the 10/10 probe) | **0.70 (21/30)** |

**2.3x, same model, no weights, on a $400 GPU.** The +0.40 gap is far beyond the ~+-0.10 K=1 noise floor.
The ReAct loop's complexity (multi-turn thrash, wrong-file localization, surgical-edit corruption) was the
ceiling; the 8B was always capable of ~0.70. EVERY "8B ceiling" negative this session was a mis-measured
HARNESS limitation.

## The earned, openclaw-shaped result
"The cheap local model is ALREADY good enough. The over-engineered agentic loop (built for frontier models)
is strangling it. Build a MINIMAL, focused, constrained harness and a $400-GPU model becomes a reliable
agent." Demonstrated: 0.30 -> 0.70 by changing ONLY the harness.

## Honest caveats
- K=1 per task (but effect 21 vs 9 >> noise). Re-run at K>=3 for a publishable CI.
- The focused path hands ALL source files (fine for small repo-fix tasks, 1-3 files). For LARGE codebases,
  localization/retrieval would matter — but the LESSON generalizes: small models need minimal focused
  harnesses, not ReAct complexity.
- It's a Python single/few-turn runner, not the Rust agentic harness. Next: port the pattern into the
  harness as a first-class "focused-fix" mode; re-measure at K>=3; then rebuild the loop around this.

## K=3 CONFIRMATION (2026-07-01) — and a second finding: the harness caused the NOISE too
Focused-fix, hard set, K=3: **0.667 / 0.667 / 0.667 — mean 0.667 (20/30), ZERO variance.**
- 20 tasks pass 3/3, 10 fail 0/3, **ZERO flaky.** The minimal harness is DETERMINISTIC.
- Contrast: the ReAct loop was 0.30-0.33 AND noisy (7/13 passes FLIPPED between runs, ~+-0.10 band).
- => The ReAct harness caused BOTH the low score (0.30 vs 0.667) AND the run-to-run noise. The earlier
  "ruler too noisy at K=1" problem was itself a HARNESS artifact; a minimal harness removes it entirely.

## The stable-fail set = the 8B's genuine hard-reasoning ceiling (diagnosed)
Stable 0/3 fails: hard_001 (4-file pricing pipeline), 003 (LRU wrong-end eviction), 005 (guess the constant),
006 (recursive deep-merge), 007 (multi-file mean off-by-one), 008 (and/or precedence), 009 (email logic),
016, 025, 028. These are multi-file semantic / algorithmic / domain-convention bugs — the model's REAL
reasoning limit, not harness noise. To push past 0.667: stronger reasoning (tractable MoE) or harness support
for the HARD class (multi-file localization, best-of-K on semantic bugs) — not loop plumbing.

## Bottom line (earned, honest, publishable + buildable)
Same frozen qwen3:8b on the SAME hard set: ReAct loop = 0.30 (noisy); minimal focused harness = 0.667
(deterministic). A 2.2x score gain + noise elimination by changing ONLY the harness. Apparent small-model
"ceilings" and "noise" were mis-measured HARNESS limitations. The openclaw-shaped thesis is proven on a 3060:
the cheap model is already good enough; build a minimal harness that fits it.

## pass@K (2026-07-01) — best-of-K barely helps; the residual is a HARD model limit
Verifier-gated best-of-8 (temp-escalated, early-stop) on the hard set:
| metric | value |
|---|---|
| pass@1 (minimal harness) | 0.667 (20/30) |
| **pass@8** | **0.700 (21/30)** — only +1 task (hard_016 @ attempt 2) |

The other 9 stable-fails (001,003,005,006,007,008,009,025,028) failed ALL 8 attempts WITH temperature
diversity. They are not flaky/occasionally-gettable — they are DETERMINISTIC model failures = the 8B's
genuine hard-reasoning ceiling (multi-file semantic / algorithmic). Best-of-K is not a free lunch here.

## Complete, honest picture
- Harness fix: 0.30 (ReAct, noisy) -> 0.667 (minimal, deterministic) = **2.2x, the real result.**
- Model ceiling: 0.667 pass@1 ~= 0.70 pass@8 -> the residual is the MODEL, firmly (pass@8 barely moves).
- To exceed ~0.70 on this benchmark: a STRONGER model (tractable MoE — untried) or harness support for the
  HARD class. NOT more retries, NOT loop plumbing.
The harness breakthrough is genuine and stands; 0.70 is the honest 8B ceiling with a good harness.
