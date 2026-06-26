# DEFINITIVE VERDICT: distillation does NOT beat stock on a 3060-offline setup (2026-06-26)

After 6 honest attempts across every tractable recipe and teacher, the weights lever does not beat the
base. This is the earned conclusion (verify-the-ruler; no fabricated wins). Distillation is SHELVED as
hardware/data-blocked — NOT deleted (resumable if the constraints change).

## The 6 strikes
| # | candidate | recipe | result vs stock |
|---|---|---|---|
| 1 | turn-1 | off-policy SFT | degenerate (won't emit ReAct/stop) |
| 2 | distilled-clean | re-quant | 0.133 < 0.40 (hard) |
| 3 | p3 | off-policy teacher SFT | held-out 0.238 < 0.500; NO-EDIT 33% |
| 4 | p4 | on-policy @78 | made_edit 19% |
| 5 | p5 | on-policy @135 | made_edit 50% but pass@1 capped 0.062 |
| 6 | **p6** | **on-policy@135 + gold-teacher@400** | **made_edit 100% but pass@1 0.438 < stock 0.562 (held-out MBPP-16)** |

## p6 is the decisive one
p6 SOLVED adherence completely (made_edit 19%→50%→**100%** across p4→p5→p6) using the gold-teacher +
on-policy mix. But on held-out, unseen MBPP tasks its pass@1 (0.438) is **below stock (0.562)** —
measured cleanly on the identical 16 tasks, stock in both native and raw modes (0.562 each). So even
with adherence fully fixed and the strongest tractable teacher signal (the dataset's own gold
solutions), small-corpus SFT **degrades the base's capability** rather than adding to it.

## Why (the fundamental reason)
**Stock qwen3:8b is ALREADY a heavily-distilled model** (Qwen distilled it from far larger teachers on
millions of examples). On a 3060 we can only do small-corpus SFT (hundreds of examples) with a teacher
no stronger than the 8b itself (the only ones that fit/run: the 8b's own passes, or static gold). You
cannot out-distill Qwen's pipeline with 535 examples and no stronger live teacher. The teacher wall is
structural: 32b (~46min/task) and 14b-coder (~21min/task) are both intractable via the agentic harness
on 12GB. **The base model is the capability ceiling for this hardware/data regime.**

## What this is NOT
Not a recipe bug — the fixes (assistant-only mask, on-policy, EPOCHS=2, alpha=2r, NaN/stop guards) are
all correct and p6 proves the recipe controls adherence perfectly. It's a data/compute-scale wall.

## What WORKS (the real contributions — ship these)
- **Trustworthy eval + the TGC trust-gate:** honestly rejected all 6 distillation candidates, including
  catching p6 (which LOOKED like a win until the controlled stock comparison). "Self-improvement that
  refuses fake wins" is the demonstrated, defensible contribution.
- **Living Verifier / verifier-as-code:** failure-signature 0.93 rename-invariant, codebook-growth +
  auto-minter validated.
- **The 946-task MBPP offline benchmark + the harness** (frontier-feature parity on a local 8B).
- **The honest-eval discipline itself** — it caught its own would-be fabricated p6 win.

## Recommendation
SHELVE distillation (hardware-blocked, 6-strike evidence). Lead with the moat. Resume the weights lever
ONLY if a stronger live teacher becomes affordable (one 24GB GPU runs the 32b teacher fully on-GPU) or
a much larger diverse corpus is available. Update PROJECT_ATLAS Lever-1 accordingly.
