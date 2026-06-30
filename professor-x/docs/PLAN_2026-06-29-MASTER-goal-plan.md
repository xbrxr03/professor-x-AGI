# Professor X — Master Goal Plan (2026-06-29)

Supersedes the M0→M5 ladder in `MILESTONE.md`/`NEXT_STEPS.md` and the Phase-3 distillation plan
(`PLAN_PHASE3_2026-06-22.md`). Those are not deleted — this re-sequences them around two facts that
changed everything since 06-22:

1. **Distillation (the weights lever) is SHELVED** (2026-06-26, 6-strike evidence): stock qwen3:8b is
   already heavily Qwen-distilled; small-corpus SFT degrades it, and no stronger live teacher is tractable
   on a 3060 (32b ~46min/task, 14b-coder ~21min/task). The base 8B is the capability ceiling for this
   hardware. See `docs/research/2026-06-26-VERDICT-distillation-shelved-6-strikes.md`.
2. **The field has converged on exactly the post-distillation pivot we need** (web scrape 2026-06-29):
   text-space / test-time / verifier-gated self-improvement that needs NO weight training. This *vindicates*
   the shelving — we were ahead of the curve, blocked only on the wrong (weights) lever.

The thesis is unchanged: **the best agentic harness for LOCAL LLMs, that measurably improves itself on a
$400 GPU.** What changes is the *primary lever*: from weights (distillation) → **harness/skill text-space +
test-time self-improvement, all gated on a reward-hack-hardened verifier.**

---

## North star (restated)
Ship **#2 → #1**: (#2) a daily-driver local coding agent a stranger installs and runs *fully offline* on a
consumer GPU; (#2 becomes #1) it **measurably improves itself** on the tasks people use it for — a
reproducible, honest pass-rate curve with no human in the loop. The publishable D&B artifact is the curve +
the honest-eval discipline that makes it credible. Consciousness/AGI is the deferred deep-research layer.

## Where we are right now (honest baseline, 2026-06-30)
- Trunk consolidated & green: every branch's content merged, edit-mechanics levers integrated, 403 tests.
- **Hard-set repo-fix, qwen3:8b + levers: authoritative pass@1 = 0.30 (9/30).** made_edit 22/30; dominant
  failure = wrong-edit-verified-fail (14/21) + no-edit (7/21).
- **Just fixed the scoreboard's biggest lie:** the forced-synthesis path reported `outcome_score=1.0` on
  still-red workspaces (self-report 28/30 vs verified 9/30). Now verifier-gated (`b4c246f`). This is the
  precondition for *any* honest self-improvement loop.
- The moat is real and field-validated: TGC trust-gate (refuses fake wins), Living-Verifier / failure-
  signature codes (0.93 rename-invariant), 946-task MBPP offline bench.

---

## Strategic map: levers, after the pivot
| Lever | Status | New direction |
|---|---|---|
| **L1 Weights** (distillation/GRPO) | SHELVED (HW ceiling) | Resume only with 24GB GPU or much larger corpus. Not the path now. |
| **L3 Harness / skills (text-space)** | **PRIMARY** | SkillOpt + CoEvoSkills: skill docs are the trainable state; bounded edits accepted only on held-out verifier gain. Weights-free, reversible, auditable, local. |
| **L2 Memory / context** | SUPPORTING | CLS frame: episodic + repo-graph + code-embeddings + JitRL-style non-parametric advantage memory (prompt-steered, no logits). |
| **Test-time self-evolution** | NEW | Live-SWE-agent: adapt prompt/tool/harness mid-run on subtask feedback. |
| **Honest-eval / safety** | MOAT | Reward-hack-hardened verifier + TGC gate = the credibility layer the whole curve rests on. |

---

# Phases & milestones (each gate is a NUMBER, not a vibe)

## Phase 0 — Trustworthy scoreboard (≈90% done; FINISH FIRST, gates everything)
The autonomous loop is only as honest as its ruler. We just closed the synthesis self-report gap; finish the
reward-hack surface before any self-improvement runs.
- **M0.1 ✅ Synthesis-finish verifier gate** (`b4c246f`) — outcome_score now tracks authoritative verify.
  - *Gate:* self-reported success == authoritative verify within ±MDE. **VERIFY on the re-bench** (expect
    task.succeeded to drop 28→~9).
- **M0.2 Reward-hack hardening (NP3).** Sandbox the fix so it can't edit `check.py`/tests; re-run a held-out
  variant of each check; reward-auditor flags trivial passes (no real diff, exit-without-assert, test mtime
  changed, `sys.exit(0)`). Inoculation prompting. *Steal:* Anthropic emergent-misalignment, Reward-Hacking-
  Benchmark (2605.02964), GLM-5.2's anti-hack RL design. (`repo_fix_pass_violation` is the seed — extend it.)
  - *Gate:* a deliberately-hacking agent scores 0 on the gate; auditor catches the known hack patterns.
- **M0.3 Never judge-self.** Keep the deterministic verifier as ground truth; if any LLM-judge is used for
  open-ended tasks, never the candidate model (self-preference +10–25%). *Steal:* Play-Favorites (2508.06709).
  - *Gate:* eval-trust.md updated; no model grades its own output on a gating path.

## Phase 1 — Capability: make the 8B loop actually fix bugs (raise the floor)
The levers are in; now grind the number with measurement, plus the cheap no-GPU wins.
- **M1.1 Re-bench + lever A/B.** Hard-set with levers ON vs OFF (`backup/pre-editlever-merge-20260629`) on 8B;
  measure real lift. *Gate:* signed A/B delta with K reps + MDE recorded.
- **M1.2 Repo-graph localization (NP7).** Upgrade `repo.map` → tree-sitter control/data-dependence graph for
  multi-hop localization. *Steal:* RepoGraph (+32.8% SWE-bench), Codebase-Memory KG. *Gate:* hard-tier
  multi-file pass@1 up > MDE.
- **M1.3 Code-specialized retrieval (NP7).** Swap embeddings → jina-code-embeddings 0.5B + reranker; Rust
  turbovec store. *Gate:* retrieval hit-rate on repo-fix localization up; no regression.
- **M1.4 Base-model bake-off.** qwen3:8b vs Qwen3-Coder-Next, GLM-5.x, DeepSeek-V4-Flash on the SAME harness
  (memory-bandwidth-bound; bigger MoE may fit). *Gate:* head-to-head hard-set pass@1; pick the local default.
  - *Target:* hard-set pass@1 **0.30 → 0.50+** by end of Phase 1.

## Phase 2 — The harness self-improvement lever (THE HEADLINE, post-distillation)
Rebuild skill-evolution as a disciplined text-space optimizer + co-evolved verifier. This is L3 done right and
is field-validated (SkillOpt best/tied on all 52 cells; CoEvoSkills = our Living-Verifier thesis published).
- **M2.1 SkillOpt-style optimizer.** Skill doc = trainable state of the frozen 8B. 14b = separate optimizer
  model → bounded add/delete/replace edits → **accept only if held-out repo-fix pass@1 strictly improves**.
  Textual learning-rate budget, rejected-edit buffer, epoch slow-update. *Steal:* SkillOpt (2605.23904).
  Reuses `evolve-skill-on-repofix` + held-out anchors + the (now-honest) gate.
  - *Gate:* over N rounds, held-out pass@1 rises > MDE; every accepted edit is reversible + logged.
- **M2.2 Co-evolved verifier (CoEvoSkills + our DVC program).** As skills improve, grow the verifier codebook
  (auto-minter already validated) so the held-out gate stays discriminative — skills + verifier improve
  together. *Steal:* CoEvoSkills (2604.01687), our Living-Verifier autominter. *Gate:* verifier rename-
  invariance holds while codebook grows; no Goodhart gap (TGC reports it).
- **M2.3 ZPD self-play corpus (NP4).** `--generate-curriculum` → a difficulty-adapting bug-generator that keeps
  tasks in the 8B's live ZPD band (pass ~40–60%); drop trivial passes. *Steal:* Anchored Self-Play for Code
  Repair, ProCuRL, EDGE data-selection. *Gate:* generated tasks measurably in-band; skill-evolution on them
  beats evolution on the static set.

## Phase 3 — Test-time self-evolution + weights-free adaptation (the "no-training" lever)
Improvement *within* a run, no offline step — the part of the field that's newest and most 3060-friendly.
- **M3.1 On-the-fly harness adaptation (Live-SWE-agent).** On repeated subtask failure, let the loop adapt its
  own prompt/tool-exposure mid-task, gated on subtask success (not a vibe). *Steal:* Live-SWE-agent (2511.13646),
  Satori-SWE. *Gate:* within-run pass@1 lift on tasks that currently forfeit at MAX_STEPS.
- **M3.2 Non-parametric advantage memory (JitRL-adapted).** Build a memory of (state, action, verified-outcome)
  and steer the next attempt toward high-advantage actions. JitRL modulates logits (we can't on Ollama) → adapt
  to **retrieval-augmented prompt-steering**: inject the highest-advantage prior trajectory for the current
  failure-signature. *Steal:* JitRL (2601.18510) advantage estimation; pairs with our failure-signature
  embeddings (the retrieval key already exists). *Gate:* steered attempts beat unsteered on held-out > MDE.
- **M3.3 CLS framing (NP6).** Make L2/L3 an explicit Complementary Learning System: fast (harness+memory,
  reversible) / slow (skills, consolidated via "sleep" replay of verified episodes). *Gate:* consolidation pass
  turns verified episodes into skills that lift the next round.

## Phase 4 — The self-improvement CURVE (#2 becomes #1 — the publishable artifact)
The M4 engine, now that the gate is honest and the levers exist. Diagnose → propose → (human-approve for code) →
measure, run autonomously over rounds.
- **M4.1 `--diagnose`** — run the bench, aggregate trajectory failure-signatures → structured report (dominant
  mode + implicated component). Read-only, safe. *(The achievable next increment per m4 design doc.)*
- **M4.2 Autonomous skill/harness rounds.** Run Phase-2/3 levers unattended over N rounds on the real bench,
  TGC+reward-hack gate accepting only measured wins, identity/ICS keeping it safe. *Steal:* Self-Improving
  Coding Agent (17→53% SWE-bench Verified), Huxley-Gödel metaproductivity selection, Darwin-Gödel archive.
  - *Gate (THE artifact):* reproducible pass-rate curve, round-0 vs round-N > MDE, honest log, zero fabrication.

## Phase 5 — The try-it product + an externally-recognized number (#2)
- **M5.1 Real external benchmark.** A small **SWE-bench-Verified-Lite** subset and/or the **Rust repo-issue
  bench (2602.22764)** — and dogfood on Prof X's *own* Rust repo. *Steal:* SWE-Gym (verifier+agent training,
  32B≈72B). *Gate:* an honest pass@1 strangers recognize.
- **M5.2 One-command offline try-it.** `profx <repo>` offline on an 8B; live TUI, diffs, `/undo`, `@file`.
  README leads with the M5.1 number + a no-network GIF. *Gate:* a non-Abrar user completes a real task offline.

## Phase 6 — Consciousness / AGI layer (PARKED, long arc — not cancelled)
Attach the measurement program (7 seeds, φ instrument, IPE, DFA Trifecta) to the *working, self-improving*
agent. The paper's depth, never the demo. Resume after Phase 4's curve is real.

---

## Sequencing & the one-line "why now"
**P0 (honest ruler) → P1 (raise the floor) → P2 (skill self-improvement) → P3 (test-time) → P4 (the curve) →
P5 (product+number) → P6 (consciousness).** P0 is nearly done. P1 and the no-GPU bits of P2/P3 can run in
parallel (they don't contend for the GPU the way distillation did). The white space nobody else occupies:
**this exact stack — text-space + test-time self-improvement, CLS-consolidated, under one reward-hack-hardened
verifier, on a $400 offline GPU, in public.** The field just proved every component works; we own the unification.

## New intel ledger (2026-06-29 scrape, append-only — companion to the 06-20 MASTER index)
- SkillOpt (2605.23904) — text-space skill optimizer, held-out-gated, +19–25pts, best/tied 52/52. → P2.1.
- CoEvoSkills (2604.01687) — co-evolve skills + verifier on held-out confidence; SkillsBench. → P2.2 (= our DVC).
- Live-SWE-agent (2511.13646) — test-time self-evolution of prompt/tool/harness on SWE-bench. → P3.1.
- Satori-SWE — population-based inference-time evolution. → P3.1 context.
- JitRL (2601.18510) — training-free test-time RL, non-parametric advantage memory → logit modulation
  (closed-form KL-opt); beats fine-tuning at 1/30 cost; needs logits (adapt to prompt-steering). → P3.2.
- A Self-Improving Coding Agent (2504.15228) — self-edits → SWE-bench Verified 17→53%. → P4.2 proof.
- SWE-Gym — agent+verifier training, 32B competitive with 72B; executable feedback. → P5.1.
- GLM-5.2 (Jun 2026) — first open model > GPT-5.5 on SWE-bench Pro; "Slime" RL infra + anti-hack RL. → M0.2 + M1.4.
- Rust repo-issue resolution bench (2602.22764) — Rust-native; dogfood target. → P5.1.
