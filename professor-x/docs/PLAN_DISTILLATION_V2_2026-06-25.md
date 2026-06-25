# PLAN v2: Make distillation work on the 946-task offline corpus (2026-06-25)

Goal: a distilled qwen3:8b that BEATS stock on held-out renamed anchors, TGC-gated — the first
trustworthy weights-lever win. Constraints: self-contained on the 3060 + internet, no Docker, no
renting. Anchor: the data-blocked verdict (4 strikes ≤78 trajectories) + the new MBPP 946-task corpus.
Every phase ends in a MEASURED gate; every reject triggers a diagnose→adjust feedback loop. No
fabricated wins (verify-the-ruler).

## Leading indicator vs gate (the two-tier feedback loop)
- **Leading indicator (cheap, fast): made_edit%** on a held-out slice. p4 cratered to 19%; a candidate
  must clear made_edit ≥ 0.90 (toward stock ~0.98) BEFORE we spend the expensive gate. If it fails
  here → diagnose-from-trajectory → fix recipe → retry. This is the inner loop.
- **Gate (decisive): TGC** — held-out renamed-anchor pass@1 ≥ stock + MDE AND bounded Goodhart gap.
  ACCEPT = distillation works. This is the outer loop.

## Phase A — DATA (running)
- A1 ✓ MBPP→946 validated red→green offline corpus (`tasks_mbpp.json`); reward-hack leak closed.
- A2 (running) on-policy collection: qwen3:8b over 946 → verified trajectories (~10–16h, appends to
  `artifacts/trajectories/2026-06-25/`).
- **M-A (gate):** ≥ 250 verified on-policy trajectories curated.
  - FEEDBACK: if < 250 after one full pass (8b pass-rate too low) → add a 2nd pass and/or pull in
    families+hard; if still thin → start Phase C (teacher) earlier to fill the corpus.

## Phase B — ON-POLICY p5 (does corpus-scale fix the overfit?)
- B1 curate the pure on-policy corpus → `distill/data/curated.jsonl`.
- B2 QLoRA train p5 (assistant-only mask, EPOCHS=2, alpha=2r) → merge → quantize (NaN-guard) →
  stop-sanity → serve `profx-distilled-p5`.
- **M-B1 (leading indicator):** made_edit% on a 16-task held-out MBPP slice ≥ 0.90.
  - FEEDBACK if < 0.90: diagnose-from-trajectory (no-edit? format? overfit?) →
    (a) more data (Phase A2 extra pass), (b) lower LR / 1 epoch if overfit, (c) Phase C teacher mix.
- **M-B2 (gate):** TGC on held-out renamed anchors: p5 pass@1 ≥ stock 0.500 + MDE 0.10, gap ≤ 0.20.
  - ACCEPT → **distillation works** → Phase E. REJECT but M-B1 passed (adherence fixed, capability
    short) → Phase C. REJECT and M-B1 failed → loop on B with the diagnosed fix.

## Phase C — TEACHER-FRONTIER capability boost (if B is adherence-OK but capability-short)
- C1 collect qwen2.5-coder:32b correct solutions on the tasks the 8b FAILS (the frontier), rendered in
  the student's raw-ReAct format; keep small fraction (DGPO-style: teacher only where student failed).
- C2 retrain p6 = on-policy (adherence) + teacher-frontier (capability) + preservation mix.
- **M-C (gate):** TGC held-out pass@1 ≥ stock + MDE. ACCEPT → Phase E; REJECT → diagnose → iterate
  (more frontier data / mix ratio).

## Phase D — SCALE & ITERATE (the outer flywheel)
- If a candidate clears the gate, scale the corpus (multi-pass over 946 + families + hard; add
  HumanEval/LiveCodeBench the same offline way) → retrain from the new higher baseline → re-gate.
- Each turn: diagnose the dominant remaining failure → one targeted change → re-measure. Never accept
  an unmeasured change.

## Phase E — LOCK & DOCUMENT
- Serve the accepted model as the default; record the win (made_edit%, held-out delta, gap) honestly;
  update PROJECT_ATLAS Lever-1 (distillation WORKS, with the number); it becomes the new flywheel
  baseline. The TGC gate + Living Verifier remain the moat.

## Autonomous execution mechanism
Each GPU stage runs detached (nohup) with a tracked waiter; on completion I (Claude) wake, read the
measured number, apply the phase's gate, and either advance or run the diagnose→adjust feedback loop.
One GPU job at a time. State + every result committed on the branch. Kill criterion for the whole
plan: if p5 AND a teacher-boosted p6 both fail the gate even at corpus scale, distillation is honestly
not achievable on a 3060-offline setup → record that and lead with the moat (the verdict already
drafted) — but only after the corpus-scale + teacher attempts, not before.
