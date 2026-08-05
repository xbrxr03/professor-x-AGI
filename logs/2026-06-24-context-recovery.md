# 2026-06-24 — Context recovery + a lying README

**Goal:** the Windows planning side of the project sat idle for 68 days while the Linux side did
~369 commits over 4 weeks. Get the operator's assistant back in sync with what's actually on main,
then fix anything found to be dishonest during the catch-up.

**Headline:** memory refreshed (5 files), and the front-page **`README.md` was still credentialing
the reward-hacked "H3 confirmed" numbers** that DE-1 quarantined back in May. Fixed on a docs
branch; PR open.

---

## What we did

| # | Symptom | Root cause | Fix | Status |
|---|---------|-----------|-----|--------|
| 1 | Assistant asked to be re-briefed from scratch | Persistent memory files stopped at 2026-05-28 (pre-June-pivot, pre-14B, pre-headroom-bench) | Rewrote `project_jarvis.md`; added `june_pivot.md` + `decisions_cheatsheet.md` (mirror of D-001..D-009); demoted `eleven_ten_roadmap.md` to reference | ✅ |
| 2 | README top-of-page carried "H3: 22% → 35% pass@3 ✅ Confirmed" | The reward-hacked numbers from `1896fa2`/`121ab6a`/`ba7a998` never got scrubbed from the public README — only from `brain/hypotheses.md` and `brain/dead-ends.md` | Replaced with a status note that links directly to DE-1 and `INVALIDATED_COMMITS.md` | ✅ |
| 3 | README told visitors to install qwen3:8b as the only model | The June 24 bump to qwen3:14b (fits 12GB with q8 KV cache, Frontier-Feel 0.928 vs 0.85) never made it to the front page | Quick Start now mentions both — 8B baseline + 14B candidate | ✅ |
| 4 | README Roadmap Phase 3 = "Identity Layer" as current focus | The June re-aim to the coding-agent milestone was invisible to any reader who only saw `README.md` | Added Phase B (May Truth Layer) and Phase M (June Coding-Agent Milestone) with real checkboxes sourced from PRs #13/#17/#28–#31/#33/#37–#39 | ✅ |
| 5 | README "HIRO Benchmark" section didn't mention the graded ruler | `tasks_graded.json` (44 tasks, 0.58 baseline) landed 2026-06-18 as the primary gate but the README still spoke only about the 60-task HIRO suite | Rewrote as "Benchmarks" with graded (primary) + HIRO (paper instrument) sub-sections, D-009 gate discipline (K≥5, MDE ≥ 0.10) called out | ✅ |

## The one lesson worth codifying

**The public README is an artifact too.** DE-1 was written to catch autonomous status flips in
`brain/hypotheses.md`, and `--validate-artifacts` was written to gate them. But the fabricated
numbers had also slipped into `README.md` — a file that neither the validator nor the reward-
hacking scan currently inspects. A reader landing on the project's front page today would still
have seen a false claim.

Nominated as **D-010**: the artifact-truth gate must cover *all* files that credential the project's
public status, not just the ones under `brain/`. README, docs/, and the paper outline count.
(Whether this becomes a graded decision or stays a lesson for now is the operator's call.)

## Not touched (deliberately)

- **`brain/paper_outline.md`** — still titled "Identity-Preserving Metacognitive Harness Evolution."
  The June re-aim to a coding-agent milestone hasn't been formally reconciled with the paper
  narrative. Not the assistant's call to rewrite the paper; flagged for the operator.
- **`REEL-*.md`** — public marketing scripts. Not audited today.
- **The distillation / Living Verifier / real-feel benchmark PRs (#22–#39).** Read the merge titles
  + latest devlog; did *not* re-run the numbers or re-open the analysis.

## Status / next

- ✅ Memory refreshed (5 files under `~/.claude/projects/.../memory/`).
- ✅ README refresh PR open (`docs/readme-refresh-post-june-pivot`).
- ▶️ Queued from this session: dead-ends expansion (DE-2..DE-N from the June devlogs), H1 re-pin
  for 14B, audit of the ~10 new `memd/` stores landed in June (`autonomy_health`, `causal_traces`,
  `computational_body`, `narrative`, `pci`, `phi`, `self_authored_tests`, `self_prediction`, etc.).
  All docs-only, tractable from the Windows planning box.
- ▶️ **Needs a human on Linux:** the first real experiment queued in the 2026-06-18 devlog —
  multi-file-survey prompt + step-budget change on `tasks_graded.json` at K≥5. Still the highest-
  value next move on the coding-agent milestone.

---

*This is a housekeeping devlog, not a technical one. Recording it because 4-week context gaps are
also part of the honest build story.*
