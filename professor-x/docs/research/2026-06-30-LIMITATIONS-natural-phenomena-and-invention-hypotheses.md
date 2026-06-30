# AI/LLM/Harness limitations → natural phenomena → nature's solutions → invention hypotheses (2026-06-30)

A research lap aimed at TRUE invention (not combination). Method: (1) categorize the field's hard
limitations, (2) reduce each to a basic mechanism expressible as a natural phenomenon, (3) find what NATURE
already does, (4) devise hypotheses, (5) novelty-pressure-test each honestly (rhetorical addition ⇒ kill).

## Part 1 — The limitations, reduced to a basic step + natural phenomenon
| # | Limitation (AI/LLM/harness) | Basic step (what fails) | Natural phenomenon it = |
|---|---|---|---|
| L1 | **Static weights** — frozen at deploy; no lifelong adaptation without costly retrain | the system cannot change its own substrate after "birth" | **fixed genome** (an organism can't rewrite its DNA in its lifetime) |
| L2 | **Catastrophic forgetting** — new learning overwrites old | global, undifferentiated overwrite of shared parameters | **memory interference / stability–plasticity dilemma** |
| L3 | **Verifier/reward bottleneck** — can't improve past what the evaluator reveals; sparse, delayed credit (arXiv 2510.04399) | the learning signal is a thin, lossy scalar channel | **low-bandwidth sensory channel / the "dark room"** |
| L4 | **Sample inefficiency** — needs ~millions of examples | weak priors + slow, diffuse credit assignment | **one-shot learning** (imprinting, fear conditioning, immune memory) |
| L5 | **Energy/compute scaling** — dense, global, quadratic | every unit talks to every unit; no locality/sparsity | **brain's 20 W**: sparse, local, event-driven compute |
| L6 | **Goodhart / reward hacking** — optimizing a proxy corrupts the goal | the proxy decouples from the true objective under pressure | **runaway selection / arms race / Campbell's law** |
| L7 | **Brittle compositional generalization + hallucination** | interpolation in a learned manifold, not rule composition | **lack of a grounded causal/world model** |
| L8 | **No intrinsic goals / open-ended exploration** | optimizes a fixed external objective; no self-generated curriculum | **play, curiosity, evolutionary open-endedness** |

## Part 2 — What NATURE already does (with intel), and whether AI already copied it
| Phenomenon | Nature's solution | Already imported to AI? (the honest part) |
|---|---|---|
| stability–plasticity (L2) | metaplasticity, complementary learning systems, sleep replay, neuromodulatory gating (dopamine×theta) | **YES** — EWC, Bayesian metaplasticity, CLS, stochastic consolidation. We have a "sleep" + CLS seed. |
| dark-room channel (L3) | **active sensing** — organisms MOVE to gain information (saccades, whisking); **active inference** (act to minimize expected surprise) | **YES** — active inference for agents (2512.21129); active testing/experiment-design; SBFL test-gen. |
| one-shot (L4) | **clonal selection**: generate diversity (somatic hypermutation) → select on antigen → store **memory cells** for instant recall | **YES (old)** — Artificial Immune Systems / clonal-selection algorithms. |
| 20 W (L5) | predictive coding, sparse/spiking, **local** learning (no global backprop), dendritic compute | **YES** — predictive-coding nets, SNNs, direct feedback alignment. |
| runaway selection (L6) | multi-level selection, **costly signaling** (handicap principle), homeostasis, predator–prey coupling | **PARTLY** — adversarial reward auditing; our TGC/AACE seeds. |
| open-endedness (L8) | intrinsic motivation (epistemic drive), **niche construction creating new niches**, diversification | **PARTLY** — POET/PAIRED auto-curricula, ZPD self-play, novelty search. |
| fixed genome (L1) | **phenotypic plasticity + niche construction + ecological inheritance** (adapt WITHOUT changing the genome) | **NO — for our regime.** Claimed for evolving embodied robots/A-life; NOT for frozen-weight LLM self-improvement (confirmed by sweep). |

## Part 3 — The meta-pattern (why most of this is a trap)
**Every obvious bio-import is already claimed** (neural nets, GAs, SNNs, predictive coding, AIS, active
inference, CLS, novelty search). Bio-inspired computing is a mature field; "use predictive coding / immune
systems" is NOT invention. The novelty-pressure-test kills L2/L3/L4/L5/L8 imports as rhetorical for us.
**But our binding constraint selects ONE phenomenon the field hasn't mapped to us:** frozen weights = a
**fixed genome**, which *eliminates every plasticity-based solution* (we cannot change synapses) and points
uniquely at **niche construction / ecological inheritance** — adaptation that lives ENTIRELY in the
constructed environment, not the genome. And a structural twist nature almost never shows: normal evolution
eventually **assimilates** plastic gains into the genome (Baldwin/Waddington); our frozen weights make
assimilation **impossible**, so we are a *pure ecological-inheritance system* — a clean degenerate case.

## Part 4 — Devised hypotheses (novelty-tagged)
- **H-A (LEADING): Niche-Construction Self-Improvement (NCSI).** Treat the harness (skills + verifier-code +
  curriculum + memory + repo state) as the agent's **constructed niche**, the SOLE heritable channel for a
  frozen genome. Self-improvement = niche construction; transfer to a fresh agent instance = ecological
  inheritance. Non-rhetorical additions a plain "skill-library + memory" framing does NOT give:
  1. **A unified control law for Goodhart.** Niche construction's defining feature (vs extended phenotype)
     is that the organism modifies *its own selection pressure*. So reward-hacking = **maladaptive niche
     construction** (the agent makes its environment/verifier too easy) and productive self-improvement =
     **constructive niche construction** (it makes its ZPD harder). The control principle: *the constructed
     niche must keep selection pressure coupled to ground truth* — which is exactly our TGC gate, now
     DERIVED, not bolted on. One law explains reward-hacking AND improvement AND why the gate is necessary.
  2. **A new measurable: ecological-inheritance fidelity** — the fraction of a verified improvement that
     survives transfer to a *fresh, identical frozen model* via the niche alone (no weights). Predicts which
     gains are "heritable" (in the niche) vs "somatic" (one-run flukes).
  3. **The pure-inheritance prediction:** because we cannot assimilate to weights, gains can ONLY compound if
     the niche is *cumulatively* inheritable (each version builds on the last's niche). This predicts a
     *failure mode unique to us*: niche bloat/erosion (the constructed environment degrades over versions) —
     and a design constraint (niche must be append-stable + curated), testable.
  - **Honest novelty boundary:** the biology (niche construction, ecological inheritance, the variational
    treatment, genetic assimilation) is mature; A-life/embodied-robot imports exist; auto-curricula (POET)
    construct environments. The unclaimed delta = *frozen-LLM regime + niche-as-only-heritable-channel +
    self-constructed-but-ground-truth-coupled selection pressure + inheritance-fidelity metric + the
    no-assimilation structural prediction.* This is a **unifying theory + control law + metric**, not yet a
    clean new primitive — framing risk remains; the additions (1–3) are the non-rhetorical core that must
    carry it. STATUS: strongest devised hypothesis; needs a focused sweep vs POET/PAIRED/open-endedness +
    the variational-niche-construction paper before any claim.
- **H-B: Immune-style one-shot harness.** Frozen model's stochasticity = somatic hypermutation; deterministic
  verifier = antigen/selection; failure-signature = the antigen key; validated behaviors stored as **memory
  cells** (exemplar skills) for instant recall on the same signature. NOVELTY: AIS is old; the specific
  frozen-LLM + deterministic-verifier-as-selection + failure-signature-as-antigen mapping is fresher but
  adjacent. (Also bounded by E2: natural verifiers are info-thin.)
- **H-C: Costly-signaling verifier (handicap principle).** A "pass" must require a costly-to-fake signal
  (renamed held-out anchors = a seed) + a co-evolved predator that keeps the verifier honest. NOVELTY:
  adjacent to adversarial reward auditing / our TGC. Subsumed by H-A's control law.
- **H-D / H-E / H-F (KILLED as rhetorical for us):** metaplasticity-for-skills (=CLS, claimed),
  active-inference-readout (=active testing/SBFL, claimed), predictive-coding/SNN (architecture we don't
  control). Recorded, not pursued.

## Verdict
The systematic map confirms the earlier finding (the technique-space is saturated) AND isolates the one
phenomenon uniquely fitted to our constraint: **niche construction under a frozen genome (H-A / NCSI).** It
is the only hypothesis that (a) is unclaimed for our regime, (b) UNIFIES the project's scattered threads
(harness lever, verifier co-design, reward-hacking, TGC, skills, memory) under one natural law, (c) yields a
non-rhetorical control principle + a new metric + a falsifiable failure-mode prediction. It is a candidate
THEORY, not yet a proven primitive. Next disciplined step (do NOT write the plan first): sweep H-A vs
POET/PAIRED/open-endedness + variational niche construction; if the delta survives, design the
inheritance-fidelity experiment (cheap: transfer a niche to a fresh frozen-model instance, measure carried gain).

---
## H-A (NCSI) — KILLED 2026-06-30 (novelty-pressure-test, survival standard)
Coverage: A "harness=heritable channel for a frozen model" = **Externalization review (arXiv 2604.08224)** —
the project's exact thesis, now a NAMED SURVEYED SUBFIELD. B cumulative skill inheritance = CASCADE
(2512.23880), TERRALINGUA (2603.16910), agent-skill surveys. C agent shapes own selection pressure =
UED/PAIRED/ACCEL regret (already balances too-easy/too-hard). Formalism = variational niche construction +
"variational ratchet" (Friston, Royal Society 2017). My three additions collapse: Goodhart-law≈UED regret;
inheritance-fidelity≈skill transferability (SkillOpt); niche-bloat≈memory/skill pruning. **Additions
rhetorical ⇒ KILL.**

## INVENTION HUNT — FINAL CONCLUSION (after 4+ sweeps, 2026-06-30)
Every mechanism AND every framing generated this session maps to claimed 2026 work. The conceptual space
(skill optimization, externalization, cumulative cultural evolution, niche construction, verifier capacity,
self-improvement bounds, test-time evolution, info-theoretic verifiers) is SATURATED. **Honest verdict: there
is no cheap conceptual "first" here — and manufacturing one violates verify-the-ruler.** Strategic intel: the
project's "harness is the lever" thesis is now the surveyed subfield "Externalization in LLM Agents"
(2604.08224) — READ IT; the project is NOT first to the thesis. The DEFENSIBLE first is EMPIRICAL + REGIME +
DISCIPLINE: be first to MEASURE/DEMONSTRATE a result in the regime only we occupy (frozen sub-frontier local
model + deterministic verifier + honest-eval + public + $400 GPU). Redirect: ship the de-risked levers
(Phase 1 A/B running now) and lead with rigor, not a claimed primitive. The negative knowledge (a complete
kill-map) is the real, honest output of the hunt.
