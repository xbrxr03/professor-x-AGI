# SPEC — the "fail → competent" demo loop (the paradigm proof-point) (2026-06-30)

The openclaw-moment GIF for "Define correctness, grow competence": a **frozen** qwen3:8b that **reliably
fails** task T, given only T's verifier, runs a self-improvement loop touching **no weights**, and crosses to
**reliable pass** — offline. This spec turns that into a buildable run on existing machinery.

## Why this loop and not the levers
The Phase-1 A/B (result 4afb1b4) proved STATIC harness tweaks (edit-mechanics levers) do NOT cross the 8B
ceiling (0.333→0.300, noise). Crossing requires **learning** something durable from the verifier. The 8B is
too weak to AUTHOR a fix-skill from scratch (M4 finding: weak proposer). So the loop must induce the skill
from the model's OWN verified successes — bootstrap, not teach.

## The loop (explore → distill → gate → install → measure)
```
INPUT: task family T (buggy repo + check.py verifier). Frozen 8B. No weights touched.
0. BEFORE: pass@5(stock 8B on T) must be ~0/5 (reliable fail = unambiguous "before").
1. REACHABILITY/EXPLORE: sample N diverse attempts (high temp + varied context) on T.
     - if >=1 sample PASSES the verifier  -> T is CONTEXT-reachable (the fix is in the model's reach;
       it just doesn't find it by default) -> proceed.
     - if 0/N pass even at N~50 high-temp  -> T is MODEL-bound (8B literally can't produce the fix)
       -> NOT a valid demo task; pick another. (This is the reachability gate from the E1 reframe.)
2. DISTILL: take a passing trajectory; extract the MINIMAL successful edit/insight into a TEXT skill keyed by
   T's FAILURE-SIGNATURE: "When <signature>, the fix pattern is <X>." (rename-invariant key -> generalizes
   to variants, per the 0.93 result). Skill is plain auditable text; NO weights.
3. GATE (honest-eval / TGC): accept the skill ONLY if, on HELD-OUT RENAMED variants of T (the anchors),
   injecting it raises pass@K by > the ~+-0.10 K=1 noise floor. This is the moat: the skill must GENERALIZE,
   not memorize T. Reject otherwise (verify-the-ruler).
4. INSTALL the skill into the agent's skill store (behavior-keyed retrieval injects it on matching signature).
5. AFTER: pass@5(stock 8B + installed skill on T AND on held-out variants). 
SUCCESS = BEFORE ~0/5 -> AFTER >=4/5, on held-out too, frozen model, offline.
```

## Existing pieces it reuses (mostly wiring, little new code)
- Verifier-graded runner: `--repo-fix-bench` (+ REPO_FIX_TASKS custom manifest). [have]
- Failure-signature + behavior-keyed retrieval: `fault_signature.rs`, `signature_index.json`,
  flag `PROFESSOR_X_BEHAVIOR_RETRIEVAL`, the hint format. [have]
- Codebook/skill autominter: `living_verifier_autominter.py`. [have]
- Held-out renamed anchors + TGC gate: `tasks_anchor_*.json`, `tgc_gate.py`. [have]
- Skill store + injection: skills system. [have]
What's NEW (small): (a) an EXPLORE mode (high-temp N-sample until a verified pass), (b) a DISTILL step
(passing trajectory -> skill text keyed by signature), (c) glue: explore→distill→gate→install→measure.

## Candidate demo tasks (legible, reliably-failed 2/2 in the A/B; red→green fix CONFIRMED)
- **hard_015** (`retry.py`): `range(max_attempts-1)` does one fewer attempt — off-by-one, with a literal
  `# BUG:` comment pointing at it. Fix: `-1` removed. ← STRONGEST GIF ("it can't fix the *labeled* bug").
- **hard_004** (`parity.py`): mutual recursion; `is_odd(0)` returns True (should be False). Fix: base case.
- **hard_007** (`basic.py`): `mean` divides by `len(xs)+1`. Off-by-one; multi-file (stats.py depends on it).
Confirming reliable failure now via K=5 stock run (the "before" must be ~0/5). Pick the one that fails 5/5 AND
is context-reachable (step 1 finds a passing sample).

## Success criteria (honest, beats the noisy ruler)
- BEFORE: 0/5 (or 1/5) on T — unambiguous fail.
- AFTER: >=4/5 on T AND >=ceiling+MDE on held-out renamed variants (generalizes, not memorized).
- Artifact: the skill (text), the before/after transcripts, the held-out gate log. Reproducible, offline,
  no weights, no cloud. THAT is the demo — and the empirical-first ("how far does verifier-driven
  self-improvement push a frozen local model?") is the same run, measured.

## Risks / kill criteria
- If NO reliably-failed task is context-reachable (all model-bound) -> the demo isn't possible on the 8B's
  hard set; widen to MBPP or an easier tier where reachable-but-unelicited tasks exist. Honest either way.
- If the skill passes T but FAILS the held-out gate -> it memorized T; reject, report (no fake demo).
