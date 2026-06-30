# INVENTION research plan — Verifier-Capacity Amplification (2026-06-29)

> **STATUS 2026-06-30 — NOVELTY FALSIFIED (kept as an honest record).** Prior-art sweep killed the novelty:
> (1) the syndrome-measurement + information-gain test-minting half is **information-theoretic SBFL** (Campos
> ASE 2013; Efilter; Inforence) — they compute I(fault;test-vector) and mint tests to maximize it. (2) the
> "rich feedback beats scalar, removes the bottleneck" half is **RLRF (Rich-Feedback RL)**, a named paradigm.
> VCA = SBFL + RLRF = combination, not invention. The bound itself is 2510.04399. E1 confirmed the premise is
> real but trivial/SBFL-shaped (fail-count recovers 19–35%; full-syndrome 100% is a small-N injectivity
> artifact, perm p=0.12). **Do not pursue VCA as a "first."** The only residual white-space (see footer) is
> narrower and needs its own prior-art sweep before any claim. Lesson: pressure-test novelty against SBFL/MBD
> + RLRF + experiment-design literature BEFORE writing the plan, not after.

**Discipline note (the honest novelty boundary).** Before claiming novelty I checked the closest prior art.
[On The Statistical Limits of Self-Improving Agents (arXiv 2510.04399)](https://arxiv.org/pdf/2510.04399)
**already proves** the core bound I was tempted to "invent": a frozen agent cannot improve beyond what its
verifier can detect; improvement is capped by the verifier's *information capacity*; the verifier↔agent
relation is an error-correcting code where *minimum distance* limits safe self-modification. **Reinventing
that bound would be the integration trap.** The invention here is NOT the bound — it is the thing the paper
poses as **open**: a *mechanism* that **circumvents** the bottleneck and an *empirical law* that no one has
measured. We turn an impossibility theorem into an engineering control surface.

---

## 1. The problem, stated as physics
Self-improvement of a frozen model M against a verifier V is information transfer: V tells M where it is
wrong; M moves. The bound (2510.04399): the achievable ceiling `C*` is limited by how much V can *reveal*
about M's faults. The field reads this as "buy a better/bigger verifier" (stronger judge, more tests, PRM) —
all of which cost compute and are hackable. **Professor X cannot buy that** (8B is the 3060 ceiling; a learned
judge is hackable and self-preferring). So the project is forced onto the one move nobody has formalized.

## 2. The unclaimed observation (the seed of the invention)
Every self-improvement loop in the literature trains on a **scalar** reward (pass@1, exit code). But the
verifier emits a **vector**: the *syndrome* = which individual checks/assertions failed, in what pattern, with
what error text. Collapsing the syndrome to a scalar **discards** `I(fault ; syndrome) − I(fault ; scalar)`
bits of fault-information **that the existing, cheap, deterministic verifier already produced for free**.

> **Core claim:** the observed self-improvement "plateau" of a frozen model is partly an *artifact of
> scalar-reward myopia*, not a fundamental model-capacity wall. The discarded syndrome bits are a free,
> un-spent slice of verifier capacity — and recovering them raises the ceiling `C*` with **no stronger model,
> no extra test cases, no learned grader on the gating path** (so it stays cheap and non-hackable).

This is new: (a) it's the empirical law 2510.04399 leaves untested; (b) "recover lost verifier bits via a
structured syndrome readout to lift a frozen model's ceiling" is the *circumvention mechanism* the paper poses
as open; (c) it is the "optimal verifier design under compute budget" question answered as *read the cheap
verifier better, then co-design checks to maximize marginal fault-information* — not *spend more*.

## 3. Central invention (one sentence)
**Verifier-Capacity Amplification (VCA):** for a frozen local model, the self-improvement ceiling is a
measurable, monotone function of `I(fault ; observed-syndrome)`; this quantity is *cheaply amplifiable* — by
(a) reading the existing checks as an embedded syndrome instead of a scalar, and (b) auto-minting checks that
maximize *marginal* fault-information over the model's **residual** fault distribution — so a frozen 8B can be
driven **past its empirical plateau by raising verifier capacity alone.**

Why this is invention, not combination: a **new measured quantity** (agentic `I(fault;syndrome)`), a **new
predictive law** (`C* = g(I)`), and a **new control surface** (amplify `I` for free) — answering a posed-open
question with a mechanism nobody has built or measured. It also *explains* the project's own pivot: weights
capacity is capped (distillation shelved), so the only remaining capacity term is the verifier's — and we show
that term is the larger, cheaper, untapped lever.

## 4. Falsifiable sub-hypotheses (each with a prediction and a kill-criterion)
**H1 — Lost bits exist (measurability).** `I(fault ; embedded-syndrome) > I(fault ; scalar)` on the repo-fix
corpus (ground-truth fault classes from the families; syndromes from the check-vector and from failure-
signature embeddings).
- *Predict:* embedded-syndrome MI ≥ check-vector MI ≫ scalar MI, by a measurable margin.
- *Kill:* if the richer readout adds no MI over the scalar, the whole premise is dead. Report it.

**H2 — The ceiling law (monotonicity).** With the model **frozen** and *only* the verifier readout varied,
the achieved ceiling (held-out repo-fix pass@1 after N SkillOpt rounds) is monotone in measured `I(fault;
syndrome)`.
- *Predict:* Spearman ρ(I, C*) > 0 across ≥4 readout configs, above noise.
- *Kill:* flat or non-monotone ⇒ no law; VCA falsified as stated.

**H3 — Cheap circumvention (the headline).** Amplifying `I` *without* a stronger model or extra test cases —
embed the syndrome + auto-mint distance-maximizing checks over residual faults — lifts the ceiling past the
raw-scalar plateau.
- *Predict:* a frozen 8B that plateaus at `p0` with scalar reward reaches `p0+Δ`, `Δ > MDE`, **same model,
  same test budget**, only the readout/codebook changed.
- *Kill:* no movement ⇒ the bottleneck is un-circumvent­able in practice on this stack — a strong, publishable
  *negative* that empirically confirms 2510.04399's wall (still a real result; verify-the-ruler).

**H4 — Predict-then-engineer (the law is useful).** `g(I)` predicts the plateau *before* it's hit, and the
greedy *max-marginal-MI* check is the one that most raises the ceiling.
- *Predict:* predicted `C*` within error of measured; greedy-MI check selection beats random check addition.
- *Kill:* prediction no better than chance ⇒ law is not actionable.

## 5. Minimal experiments (all run on the 3060 with EXISTING substrate)
- **E1 (no GPU): MI estimator.** Ground-truth fault labels already exist (repo-fix families / anchors).
  Compute `I(fault; X)` for X ∈ {scalar pass/fail, check-vector, embedded failure-signature}. Reuse
  `fault_signature.rs` + `signature_index.json` + the autominter. → tests H1.
- **E2 (no GPU): readout ladder.** Build ≥4 verifier readouts spanning low→high MI (scalar → check-vector →
  embedded → embedded+auto-minted). Freeze the MI value of each. → axis for H2.
- **E3 (bounded GPU): frozen-model ceiling vs readout.** Run the (now honest, post-`b4c246f`) SkillOpt loop to
  convergence at each readout point, model frozen, **reward-hack-hardened gate ON** (else fake ceilings). Plot
  `C*` vs `I`. → tests H2.
- **E4 (bounded GPU): amplification.** Take the scalar-plateau config; turn on syndrome readout + marginal-MI
  auto-minting; re-measure `C*`. → tests H3 (the headline `Δ>MDE`).
- **E5 (bounded GPU): prediction.** Fit `g(I)` on E3 points; predict a held-out config's ceiling; run it.
  Greedy-MI vs random check addition. → tests H4.

## 6. Why Professor X is the only lab positioned to run this
The mechanism needs, together: a *trustworthy deterministic ruler* (repo-fix, now self-honest), a *learned
syndrome readout* (failure-signature embeddings, 0.93 rename-invariant — already validated), a *codebook
grower* (auto-minter, validated), a *Goodhart meter* (TGC gate logs the gap so amplification can't be faked),
and a *frozen cheap model on fixed hardware* (the constraint that forces the verifier-capacity lever). No
frontier lab has this stack pointed at this question — they buy capacity; we have to *recover* it.

## 7. Safety / honesty rails (non-negotiable, or the result is fake)
- Reward-hack-harden the gate FIRST (Phase-0 M0.2). A richer readout is a *richer hacking surface*; an auditor
  must reject syndrome-Goodharting (e.g., minting checks the model trivially satisfies).
- Never let M judge itself; the deterministic verifier stays ground truth.
- TGC renamed-anchor gate guards every accepted amplification; log the Goodhart gap each round.
- Pre-register H1–H4 predictions + kill-criteria (this file). A dead hypothesis is reported, not buried.

## 8. The unprecedented artifact (what we'd be first to show)
> **The first measured law relating a verifier's fault-information capacity to a frozen agent's self-
> improvement ceiling — and a free amplification mechanism that pushes a frozen local model past its empirical
> plateau by recovering the verifier bits that scalar rewards throw away.** It converts 2510.04399's
> impossibility bound into an engineering knob, on a $400 offline GPU, in public. If H3 fails, we are instead
> the first to *empirically confirm* the wall on real agentic self-improvement — also a first.

## 9. Relationship to the master plan
VCA is the *scientific spine* under Phase 2 (skill self-improvement) and Phase 4 (the curve): SkillOpt is the
optimizer, but VCA says **what signal to optimize against** and **why the ceiling moves**. It subsumes the
DVC / Living-Verifier / TGC seeds into one measurable theory with a falsifiable prediction. Park nothing here
until H1/H2 are measured — they are cheap (E1/E2 are no-GPU) and decide whether the whole program is real.
