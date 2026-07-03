# THESIS — The Conductor: the harness is the agent, the model is a part (2026-07-03)

The openclaw-shaped invention, assembled from this project's own validated results. Reached by the
PARADIGM generator (2026-06-30): not a new mechanism — a reframe + a crossed threshold + packaging.

## The inversion
Every frontier-class harness (Claude Code, OpenClaw, Hermes) has one architecture: **the model drives**
— it plans, localizes, edits, decides when it's done; the harness is a shell of tools around a frontier
brain. Our entire empirical arc is one repeated measurement: **local models can't drive, but they can
fix.** 0/8 driving the ReAct loop vs 10/10 handed a focused unit (BREAKTHROUGH 07-01); 0.30→0.733 by
removing the loop; 0.444→1.000 on real-feel.

> Frontier harness: model = driver, harness = car.
> The Conductor: **harness = driver, models = engine parts it swaps at will.**

The harness owns the loop — decompose → localize → dispatch a focused call → verify → escalate through
the roster → remember. A model only ever sees a small, focused, single-shot problem: the one interaction
shape local models handle at frontier reliability.

## The five primitives (each individually validated in this repo)
| Primitive | Evidence | Shipped by anyone? |
|---|---|---|
| Focused calls, not agent turns | 0.30→0.733 hard-30; 0.444→1.000 real-feel; noise eliminated | No — local-first CLIs (nanocoder, open-codex, OpenClaw+Ollama) all run chat/agent loops |
| Model roster (verifier-gated ensemble escalation) | 0.867/0.833; 8B + MoE fail DISJOINT sets | No — every tool makes you pick one model |
| Syndrome routing (order roster by rename-invariant failure signature, learned per-repo) | the 0.93 embedding asset (validated, shelved) | No — existing "routing" = pre-hoc complexity classifiers (RouteLLM-style) |
| Trust receipts (proof: tests ran, guard confirmed no tampering, diff summary) | reward-hack guard + honest-eval instrument | **Nobody** — the unlock for unattended use |
| Verified-fix memory (recurring failures skip the model) | 3/8→8/8 exact repeats | No |

## Prior-art boundary (honest)
- **Agentless (2024)** proved pipeline > agent-loop — as a frontier-API benchmark pipeline, never a
  local product. We independently rediscovered + extended it (determinism, ensembling, receipts) in the
  local regime. The mechanism is claimed; the CATEGORY (local daily-driver conductor) is not.
- **Best-of-N under a verifier** = known benchmark technique; never a shipped execution primitive with
  a persistent roster.
- **RouteLLM-style routing** classifies query difficulty BEFORE running; syndrome routing keys on
  verifier failure STRUCTURE, post-hoc, per-repo, with ground truth. Different object.
- By the PARADIGM test (new category, obvious in hindsight, unpackaged, disproportionate value): PASSES
  the same way OpenClaw did (ReAct+tools existed; "the LLM acts" was the invention).

## Scope honesty
- v1 = **red→green work**: failing test, type error, build break, lint — the ubiquitous verifiers
  developers already have. That is most daily agentic-coding value and ALL of our evidence.
- Browser/web/unverifiable tasks: external skills via MCP, explicitly marked UNVERIFIED tier. The moat
  is that we distinguish verified from unverified work; no other harness has the concept.
- Big repos need the localization stage (repo-graph + code embeddings feeding focused calls) — the
  known gap; it is the conductor's missing stage, not a bolt-on feature (M1.2/M1.3).

## v1 build spec (mostly deletion + wiring; components exist)
1. `profx fix` (working name): take a failing check (test/build/type), run conductor pipeline =
   localize (v1: small-repo all-files, v1.1: repo-graph) → focused call → verify → roster escalation
   (`REPO_FIX_ENSEMBLE_MODELS` generalized to a configured roster) → receipt.
2. Receipt format: JSON artifact (already exists per-run) + human-readable summary (what ran, what
   passed, guard verdict, diff stat).
3. Verified-fix memory wired into dispatch (signature match → replay before spending a model call).
4. Syndrome routing v1: static roster order → v2: per-signature ordering learned from artifact history.
5. UX parity items that carry no loop risk: streaming, plan display, session resume.

## The open loop (decides how big this is)
Every "no transfer / grow-competence FALSIFIED" negative was measured INSIDE the old ReAct loop;
model-only was 10/10. **Skill/pattern transfer through focused-fix has never been re-run.** If pattern
skills transfer in the minimal harness, the conductor compounds (define correctness → grow competence is
alive); if not, the conductor still stands on the frozen-model numbers. Run this experiment next
(week-1); it selects between "instrument paper" and "self-improvement-curve paper" too.

## Current status
- M1.4 bake-off ACTIVE (2026-07-03 overnight): qwen3:14b, gpt-oss:20b, qwen3-coder:30b,
  nemotron-cascade-2:30b through focused-fix; complementarity vs the 8B residual {001,003,005,009,028}
  is the metric that matters (roster value), not solo score.
- Venue: NeurIPS 2026 E&D deadline PASSED (May 6). Path: arXiv preprint → ICLR 2027 (Sep 24) →
  NeurIPS 2027 E&D. The paper (instrument) = the conductor's receipts layer; one artifact, three outputs.
