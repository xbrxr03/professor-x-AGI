# Invention sweep — what's claimed, what survives (2026-06-30)

Falsification-first hunt for a genuine never-done primitive (not a combination). ~15 web searches + deep
reads. **Discipline applied to ourselves: every candidate killed by prior art is recorded, not buried.**

## Candidates generated and KILLED (mechanism-level, all have close prior art)
| Candidate | Killed by |
|---|---|
| Verifier-capacity bound (ECC/min-distance) | **2510.04399** proves it exactly. |
| Verifier-Capacity Amplification (richer syndrome readout + info-gain test minting) | **SBFL** info-theoretic test generation (Campos ASE2013, Efilter, Inforence) + **RLRF** rich feedback. |
| Open-world rateless verifier co-design | Co-evolution wave: **CoEvoSkills, SkillSmith (2606.01314), EvoSkill, OpenSkill (2606.06741)**; adaptive-verifier-under-shift = conformal test-martingales / adaptive experiment design. Rateless tie is only an analogy. |
| Context-reachability ceiling of a frozen model | **pass@k-as-capability-ceiling** is standard (2510.05197, 2510.08325). |
| Reachability-guided skill induction (rejection-sample → skill, not weights) | **Skill-DisCo (2606.26669), Trace2Skill (2603.25158), SkillOpt**. |

## Honest meta-finding
The 2026 self-improving-agent space is **saturated**. Gap-search over this literature will not yield a new
*mechanism* — skill optimization, skill+tool+verifier co-evolution, open-world evolution, test-time evolution,
test-time RL, rich feedback, pass@k ceilings, rejection-into-skills are all claimed, mostly in the last ~8
weeks. The project's own Atlas already *names* most adjacent seeds (DVC, channel-code, rateless, AACE,
metacognition). **Inventing by "find the gap" is the wrong generator here.**

## What actually survives (framework-level, NOT yet mechanism-level firsts)
- **S1 — Two-sided per-task self-improvement bound.** Combine the *verifier-side* ceiling (2510.04399) with
  the *model-side* ceiling (pass@k reachability) into a measured **per-task attribution: model-bound vs
  verifier-bound vs context-bound**, used to ROUTE the lever (give up / fix verifier / fix harness). The
  three-way operational decomposition is *not* in the literature (confirmed by search), but it is a
  combination of two known bounds — a useful *framework*, not a new primitive. Cheap to build on our stack.

## The leading genuine-invention HYPOTHESIS (unverified; honest novelty boundary stated)
- **S2 — Verifier-bootstrapped metacognition that extends BEYOND the verifier's reach.** Our unique asset that
  *no surveyed paper shares*: a **deterministic, trustworthy, cheap ground-truth verifier running LIVE in the
  loop on a FROZEN model**, where we just *measured* the agent's self-belief diverging 3× from truth
  (28 self-reported vs 9 verified; fixed in `b4c246f`). Mechanism: train the agent's **calibration** (its
  self-prediction of success vs the live verifier) in text/skill space, then use the *calibrated self-model
  as an internal verifier on tasks the external verifier CANNOT cover* (open-world). This directly attacks
  2510.04399's explicitly-OPEN question — *"can auxiliary information circumvent the verifier bottleneck?"* —
  via a mechanism (metacognition transfer) different from VCA (readout richness = SBFL).
  - **Closest prior art (must out-distance, not reinvent):** self-rewarding LMs (train model to judge itself —
    but weights, no deterministic grounding), easy-to-hard / weak-to-strong generalization (verifier trained
    on easy, generalize to hard — but not framed as circumventing a *proven self-improvement capacity bound*,
    not grounded in a deterministic live verifier on a frozen model, not text-space).
  - **The unclaimed delta (the possible first):** *grounding an internal verifier in a deterministic external
    one via a calibration objective, in text-space on a frozen model, with the explicit goal and measurement
    of extending verified self-improvement PAST the external verifier's coverage* — turning 2510.04399's
    open question into a measured mechanism. **Status: HYPOTHESIS. Needs a prior-art sweep of self-rewarding /
    weak-to-strong / calibration-transfer BEFORE any claim.**
  - **Cheap first test (no GPU beyond what we run):** split repo-fix into verifiable (V) and held-out-hidden
    (H). Train calibration on V (skill-space). Measure: does the agent's self-verifier predict pass/fail on H
    better than chance, and does gating self-improvement on the *internal* verifier lift H pass@1 vs a no-
    metacognition baseline? If yes → the bound is circumvented in practice (a first). If no → confirmed wall.

## The right generator for real invention (next, if pursued)
Not gap-search. **Import a rigorous structure from a field the agent-ML crowd hasn't mined, validated as a
MECHANISM (causal, predictive) not an ANALOGY**, anchored to our unique constraint (frozen policy + live
deterministic ground truth + open-world + public-honest). The project already has one parked example (finance
no-arbitrage → collateralized cognition, CGW/CLT — "genuine-shaped, untested"). S2 is the strongest
verifier-grounded bet. Do the self-rewarding/weak-to-strong sweep first; pursue S2 only if the delta survives.

## Verdict (honest)
I did **not** find a verified never-done-before mechanism in this session — every candidate had close prior
art, and saying otherwise would be a fabricated win (the exact thing our moat refuses). The defensible outputs
are: a rigorous kill-list (negative knowledge has value), one new *framework* (S1), and one *hypothesis* with a
stated unclaimed delta and a cheap falsification test (S2). Real invention here needs the distant-import
generator + S2's prior-art sweep — not more gap-search.

---
## S2 — KILLED 2026-06-30 (by the project's own novelty-pressure-test + prior data)
Applied `skills/runtime/invention-research/references/novelty-pressure-test.md` (steelman→attack):
- **Closest overlap = easy-to-hard / weak-to-strong verifier generalization.** Their core move IS "train a
  verifier on the verifiable region → generalize to the unverifiable." S2's additions (frozen, text-space,
  deterministic grounding, framing vs 2510.04399) are ENGINEERING/RHETORICAL, not a new mechanism. Rule:
  rhetorical addition ⇒ kill.
- **Already walled by our own data:** backlog records meta-d′ **AUROC ≈ 0.48** — the 8B's metacognitive
  resolution is at chance; it cannot self-verify, and a prior case-based fix backfired. S2's premise is
  empirically dead on this hardware and already-explored.
- **Verdict:** KILL. No mechanism-level first survives this session.

## Honest close
After ~15 searches + the project's own pressure-test, NO verified never-done mechanism survived. S1 (two-sided
per-task self-improvement bound) survives only as a *framework/measurement* (a combination of two known
bounds), useful but not a primitive. The defensible session output is **negative knowledge** (a rigorous
kill-list) — which IS valuable: it tells us where NOT to dig and that gap-search is the wrong generator.
Real invention here needs the distant-import-as-mechanism generator (multi-session), anchored to our genuinely
unique asset: a deterministic live ground-truth verifier on a frozen model in the open. Faking a "first" now
would violate verify-the-ruler — the project's core discipline.

---
## Observability candidate — KILLED 2026-06-30; reveals the real opening
Sweep verdict: KILL. "Is competence observable from test outcomes" = **Item Response Theory** (mature,
applied to LLM eval). "Self-improvement as control under partial observability w/ evaluator blind spots" is
explicitly framed in 2026 papers (Audited Skill-Graph 2512.23760). Control-observability tooling (Gramians,
neural state-space observability 2504.15758, SALSA-RL) is established; "agent observability" already means
software monitoring. No structural addition — and it COLLAPSES onto already-killed turf: verifier-capacity ⟷
SBFL test-diversity ⟷ IRT identifiability ⟷ control-under-partial-observability are the SAME object. That
theory axis is saturated AND interconnected — closed.

## The surviving defensible FIRST (empirical, not a new mechanism)
The theory is closed; the EMPIRICS are not. arXiv 2510.04399 explicitly lists open: "whether empirical
self-improvement fundamentally hits these limits in practice." No one has empirically mapped the
verifier-capacity self-improvement ceiling on a FROZEN sub-frontier model on consumer hardware (frontier
self-improvement results use big models, never measure vs the bound).
**CLAIM (achievable, honest, unclaimed):** *the first empirical characterization of the verifier-capacity
self-improvement ceiling on a frozen local model on a $400 GPU* — how the ceiling moves with verifier
richness, confirming/refuting 2510.04399 in practice. Reuses the VCA E1-E5 experiments, RE-FRAMED honestly
(not "we invented amplification" = SBFL, but "we measured the curve nobody has measured"). This is a D&B /
empirical-science contribution, sits in the honest-eval moat, and is fully de-risked on existing substrate.
The invention generator that worked was not "find a new mechanism" (theory saturated) but "be FIRST to
measure what the theory predicts, in the regime only we occupy."

---
## CAPSTONE 2026-06-30 — the theoretical BOUNDARY (why "more research" converges, not diverges)
Broad distant-field lap (mechanism design, cryptography, developmental biology, morphogenesis, evolution):
- GRN/morphogenesis import = CLAIMED (Artificial GRNs, Morphogenetic Engineering, neural cellular automata).
- Evolution analogies (punctuated equilibria, speciation) = being mined (2603.14664).
- **ICSI (incentive-compatible / strategy-proof "hack-proof verifier")** = KILLED two ways: (1) strong form is
  PROVABLY IMPOSSIBLE — "impossible to create a non-trivial proxy guaranteed unhackable" (arXiv 2310.09144);
  (2) achievable form (VCG/IC truthful agents) = CLAIMED (2512.00513 approx-VCG, blockchain-IC MARL, PoL).

**Two proven results WALL the exact territory this project circles:**
1. **arXiv 2510.04399** — self-improvement is bounded by verifier information-capacity (can't out-improve the verifier).
2. **arXiv 2310.09144** — no non-trivial proxy can be guaranteed unhackable (can't build a hack-proof verifier).

So the conceptual space is not merely saturated — it is THEORETICALLY CLOSED at the two corners we keep
probing. "Do so much research it becomes impossible not to find something new" is empirically FALSE here: more
depth surfaces (a) claimed work or (b) impossibility theorems. Breadth always yields unclaimed-but-obscure
analogies, but every one that MAPS to our constraint + yields a mechanism is claimed or capped.

**The liberating reframe:** these walls tell us to STOP hunting (a) a verifier-capacity-circumventing mechanism
and (b) a hack-proof verifier — both are closed. The defensible contribution is NOT conceptual; it is
EMPIRICAL + REGIME + DISCIPLINE: be FIRST to MEASURE/DEMONSTRATE, on a frozen sub-frontier local model on a
$400 GPU in public, the behavior the theory predicts (e.g. where the verifier-capacity ceiling actually bites;
how far honest harness self-improvement gets before Goodhart's threshold). The honest output of the entire hunt
is a complete KILL-MAP + the BOUNDARY proof — negative knowledge that redirects all future effort. Faking a
"first" against a proven impossibility would be the worst fabrication; we refuse it (verify-the-ruler).
