# VERDICT: distillation is DATA-blocked — the "how" is a real benchmark (2026-06-24)

Consolidates the distillation investigation (PLAN_DISTILLATION_2026-06-23) after the on-policy p4
reject. Premise (Abrar): distillation HAS to work; the question is HOW. This is the honest answer.

## The evidence: 4 strikes + a synthetic-generation cap
| # | candidate | result |
|---|---|---|
| 1 | turn-1 distilled | degenerate (won't emit ReAct/stop) |
| 2 | distilled-clean | 0.133 < stock 0.400 (hard) |
| 3 | p3 (off-policy teacher SFT) | held-out 0.238 < 0.500; NO-EDIT 33% (eroded adherence) |
| 4 | p4 (ON-policy, 78 own passes) | made_edit **19%** (3/16), pass@1 0.06 — WORSE than p3 |

p4 is the decisive one: trained on the student's OWN verified passes (on-policy = the deep-dive's
adherence-preserving recipe), clean loss descent (0.41→0.18) — yet held-out made_edit **cratered to
19%**. The clean train loss was false comfort: a tiny corpus (78 ex) overfit; multi-step tool-use
degraded. **The common factor across all 4: not enough data.**

## Synthetic generation cannot fix it (confirmed 2026-06-24)
`gen_fixtures.py --per-template 8` → still only **30 generated + 14 curated = 44 tasks** (template-
capped; more `--per-template` doesn't scale it). So we cannot synthesize our way past the wall: the
fixture templates are a small fixed set, and more variations of the same templates add trajectories
the student already solves (no new capability signal).

## The mechanism (why small corpus + low diversity = distillation can't beat the base)
- On-policy self-distillation trains on tasks the student ALREADY solves → near-zero new capability.
- Off-policy teacher SFT adds capability signal but, at small scale, the 8b can't absorb the teacher's
  tool-driving → erodes adherence (p3's no-edit), and overfits (p4).
- ~44–92 tasks → ~78 unique trajectories is far below the scale SFT/OPD needs (labs use 10³–10⁶).

## The answer to "HOW distillation works"
**It needs a genuinely larger, more diverse, VERIFIED trajectory corpus — which only a real benchmark
provides.** Concretely (the M1/M5 path in MILESTONE / m1-real-benchmark-design):
1. Wire **SWE-Gym / R2E-Gym** (or a curated mini-SWE-bench) — hundreds-to-thousands of real,
   diverse, test-verified tasks runnable offline on the 3060.
2. Collect on-policy (student passes) + teacher-on-frontier (qwen2.5-coder:32b on the student's
   failures, rendered in the student's format) trajectories at SCALE → a corpus of hundreds+.
3. THEN the deep-dive recipe (on-policy adherence-preservation + small teacher-frontier capability +
   preservation mix + termination supervision) has the data to beat the base, TGC-gated.
Until the corpus crosses the saturation threshold, every small-corpus retrain repeats strikes 1–4.

## What is NOT blocked (the moat, both working)
- **TGC trust-gate:** correctly REJECTED 4 non-generalizing candidates on contamination-proof held-out
  — the trustable-self-improvement contribution stands (it refuses fake wins).
- **Living Verifier / verifier-as-code:** codebook-growth validated + auto-minter demonstrated.
These are the defensible novelty; distillation is the capability lever that must clear the TGC gate,
and it can't until it has the data.

## Recommendation (honest sequencing — distillation NOT abandoned, DATA-sequenced)
1. **Build the real-benchmark corpus (M1)** — the unblocker for the weights lever. Highest-ROI for
   "make distillation work." (Needs dataset fetch + an offline runner; a real build, not a tweak.)
2. Keep the moat (trust-gate + Living Verifier) as the headline while the corpus is built.
3. Re-run the deep-dive recipe on the big corpus, TGC-gated. That is the path where distillation works.
