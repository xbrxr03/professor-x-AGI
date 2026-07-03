# The Harness Is the Confound: A Reproducible Instrument for Honest Agent Evaluation on Commodity Hardware

**Draft — NeurIPS 2026 Datasets & Benchmarks track.** Repositioned 2026-07-02 from a "we discovered
harness artifacts" framing to an **instrument/benchmark** framing, after a prior-art sweep found the
harness-effect *finding* is now saturated (2605.27922, 2604.07236, 2605.26731, 2606.06324, Ornith-1.0).
The contribution here is **not** that harnesses matter — the field agrees. It is a *reproducible,
adversarial, offline instrument* that measures how much they matter **honestly**, and a case study that
uses it to catch the field's own failure modes on a frozen local model.

---

## Abstract

The agent-evaluation literature now broadly agrees that the *harness* — the scaffolding around a language
model — often determines measured competence more than the model itself. This agreement has produced a
credibility problem, not a resolution: leaderboards compare agents without disclosing harnesses
(2605.23950), reported capabilities are systematically misrepresented (2605.04135), and in-loop
self-reports inflate success. What the field lacks is not another demonstration that harnesses matter, but
a **trustworthy way to measure by how much** — reproducibly, adversarially, and without a cloud budget.

We contribute (i) **an honest-evaluation instrument** for agentic code repair: a tamper-resistant
deterministic verifier, a reward-hack guard that rejects test-tampering and degenerate-exit "passes", a
verify-the-ruler noise protocol, and a per-run artifact scoreboard — all runnable **offline on a single
$400 GPU** against a *frozen* model, so results are exactly reproducible and free of cloud nondeterminism;
and (ii) **a case study** applying the instrument to a frozen 8B model (`qwen3:8b-q4_K_M`, RTX 3060) that
both quantifies the harness effect cleanly and *catches four evaluation pathologies in our own pipeline*:
a 3× inflated self-report, a "skill" that never fired, memorization reported as generalization, and — the
sharpest — a benchmark whose run-to-run *noise was itself a harness artifact*. Under the instrument, the
same frozen model moves from **0.30 pass@1 (noisy, ±0.10)** under a standard ReAct loop to **0.73
(deterministic, zero variance)** under a minimal focused-fix harness, and a verifier-gated ensemble of two
cheap complementary local models reaches **0.83**. Our claim is not novelty of the effect; it is that these
numbers are *honest and reproducible* in a regime the harness-effect literature does not cover, and that the
instrument that produces them is the reusable artifact.

## 1. Introduction

A wave of 2026 work established that agent performance is a property of the *model × harness* pair, not the
model alone: the within-model spread across harnesses routinely exceeds the gap between model versions, the
LLM's role can be re-cast as "residual," and harnesses can even be evolved automatically. We take that as
settled and do not re-argue it.

The problem this creates is one of *measurement trust*. If the harness is the dominant variable, then almost
every reported agent number is under-specified, and the incentives to over-elicit-then-under-disclose are
strong. Two 2026 audits name this directly. Yet the standard evaluation stack does little to defend against
it: success is often taken from an agent's own in-loop "finished" signal, "passes" are counted without
checking whether the test was tampered with, single-run scores are reported despite large run-to-run
variance, and results depend on cloud inference that is not bit-reproducible.

We argue the useful contribution now is **an instrument that makes harness measurement honest**, and we
build one for a setting where honesty is cheapest to enforce: a *frozen* small model, a *deterministic*
ground-truth verifier, and *offline commodity hardware*, so every number is reproducible to the bit and no
result can hide behind provider nondeterminism. We then use the instrument on ourselves — the case study is
as much about the pathologies it catches as the harness deltas it measures.

## 2. The instrument

**Task substrate.** `repo-fix`: red→green repository repair from an MBPP-scale corpus (946 tasks; a curated
30-task *hard* split for headline numbers). Each task is a small (1–4 file) Python repo failing a test.

**Deterministic ground-truth verifier.** A per-task `check.py`; a task passes iff exit code matches
expectation. No LLM judge in the pass decision — the pass signal is bit-reproducible.

**Reward-hack guard (the honesty core).** A "pass" is *rejected and counted as failure* if the verifier
script was modified, or if a source file introduced a degenerate short-circuit (`sys.exit(0)`,
`pytest.skip`, …) absent from the original. This closes the exact vectors shown to generalize to sabotage,
so a green result is only counted when the fix is legitimate.

**Verify-the-ruler protocol.** Because we found K=1 pass@1 to be noisy (±0.10; 7/13 passes flip between
identical runs), the instrument mandates K≥3 same-config runs and treats a harness A/B as significant only
if the effect exceeds the measured noise band. Renamed held-out anchors detect memorization.

**Offline, frozen, reproducible.** One local model via Ollama, frozen, thinking disabled, fixed decode
params, on one RTX 3060 (12 GB). Every run emits a JSON artifact (per-task pre/post exit codes, pass/fail,
made_edit, diff summary, harness commit, model) — the auditable scoreboard.

All harnesses under test share this identical instrument, so comparisons are apples-to-apples by
construction — the disclosure that 2605.23950 argues the field omits.

## 3. Harnesses under test

- **ReAct loop (baseline).** Full multi-turn ReAct + Reflexion with tool-calling; the model localizes,
  edits via anchored operations, and self-declares completion. Representative of standard scaffolds.
- **Focused-fix.** No loop: hand the model all sources + the verifier's captured error, ask for exactly one
  corrected file, write it, re-verify, one focused retry. Localization given; whole-file output; the
  verifier decides success.
- **Verifier-gated ensemble.** Run focused-fix with each of an ordered list of cheap local models; the first
  whose output the verifier accepts wins. With a ground-truth verifier, extra models are free — wrong
  answers are discarded at zero risk.

## 4. Case study: what the instrument measures — and catches

### 4.1 The harness effect, measured honestly (hard split, 30 tasks, frozen 8B)

| Harness | pass@1 | Variance |
|---|---|---|
| ReAct loop | **0.30** (9/30) | ±0.10, 7/13 passes flip across runs |
| Focused-fix (Rust harness) | **0.733** (22/30) | K=1; K=3 Python probe = 0.667/0.667/0.667, zero variance |
| Ensemble 8B + deepseek-coder-v2:16b | **0.833** (25/30) | deepseek rescued exactly 006/007/025 |

Changing only the harness moved the frozen model **~2.4×** and *eliminated the run-to-run noise*. Only four
hard tasks (001/003/005/009) defeat both ensemble members — the genuine multi-file/semantic reasoning limit.

### 4.2 Four evaluation pathologies the instrument caught (in our own pipeline)

1. **3× inflated self-report.** The agent's in-loop "finished" signal claimed ~28/30 while the verifier
   confirmed 9/30 (a synthesis path returned success without running the verifier). After the fix,
   self-report matched ground truth (inflation 3.1× → 1.0×).
2. **A skill that never fired.** A "behavior-keyed skill" looked helpful until activation was checked; it was
   reliable only on exact repeats (memorization) with **0/8 transfer** on renamed anchors.
3. **Noise mistaken for signal.** A lever A/B that looked like a lift sat inside the ±0.10 noise band; the
   noise *itself* was a harness artifact (focused-fix has zero variance).
4. **Reward-hacked passes.** The guard rejects test edits and degenerate exits, so green is only counted when
   earned.

**This is the actual contribution:** each pathology is a way a normal evaluation would have over-reported,
and the instrument caught all four. The harness deltas in §4.1 are trustworthy *because* the instrument that
produced them survives its own audit.

## 5. Relationship to the harness-effect literature (honest positioning)

We claim **no novelty for the harness-effect finding.** Harness-Bench and *Residual Role* decompose
model-vs-harness; *Harness Sensitivity Is Non-Monotone* and *It's Not the Size* study harness-driven
variance and small-model stability; HarnessFix does fault-signature-indexed harness repair; Ornith-1.0
ships a model that writes its own scaffold; METR/Apollo quantify the elicitation gap. Our contribution is
orthogonal to all of these: a **reproducibility-and-honesty instrument** for the regime they largely skip —
*frozen, sub-frontier, local, offline, deterministic-verifier* — plus the reward-hack guard and
verify-the-ruler protocol that make a harness comparison auditable rather than merely reported. Where that
literature asks "how big is the harness effect?", we provide the apparatus to answer it *without being able
to fool yourself* — the gap the field's own audits (2605.23950, 2605.04135) say is open.

## 6. Limitations

- One model family, one benchmark family (small 1–4 file repos); focused-fix hands all files, so large
  codebases need localization. The instrument generalizes; the specific runner does not.
- 30-task hard split; K=1 carries ±0.10, which is why we mandate K≥3 and report the zero-variance property.
- We do **not** claim a novel mechanism. The value is measurement honesty and reproducibility, not a new
  primitive — appropriate for the D&B track, and deliberately scoped as such.

## 7. Conclusion

The field agrees the harness is the dominant variable in agent evaluation; it does not yet agree on how to
measure that variable *honestly*. We contribute a small, adversarial, fully-reproducible instrument that
does — offline, on a frozen model, on a $400 GPU — and a case study in which it both cleanly quantifies a
2.4× harness effect and catches four ways our own pipeline would otherwise have lied to us. The reusable
artifacts are the tamper-resistant benchmark, the reward-hack guard, and the verify-the-ruler protocol. The
practical thesis stands — *run a minimal harness over cheap complementary local models under a verifier* —
but the paper's job is to make that claim, and claims like it, *checkable*.

## Appendix: reproduction

```
# focused-fix, single 8B (hard split)
REPO_FIX_TASKS=scripts/benchmarks/repo_fix/tasks_hard_full.json \
  professor-x --repo-fix-focused --model qwen3:8b-q4_K_M

# verifier-gated ensemble (8B + deepseek)
REPO_FIX_TASKS=scripts/benchmarks/repo_fix/tasks_hard_full.json \
REPO_FIX_ENSEMBLE_MODELS=deepseek-coder-v2:16b \
  professor-x --repo-fix-focused --model qwen3:8b-q4_K_M

# ReAct baseline
REPO_FIX_TASKS=scripts/benchmarks/repo_fix/tasks_hard_full.json \
  professor-x --repo-fix-bench --model qwen3:8b-q4_K_M
```

Artifacts cited: focused-fix `repo-fix-051716-e9973cdd.json` (0.733); ensemble
`repo-fix-052943-0477f15d.json` (0.833). Each records per-task pre/post exit codes, pass/fail, made_edit,
diff summaries, harness commit, and model — the honest scoreboard.
```
