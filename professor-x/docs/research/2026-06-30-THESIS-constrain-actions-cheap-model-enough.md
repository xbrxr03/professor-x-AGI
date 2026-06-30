# THESIS — "Constrain the actions, and a cheap local model is enough" (2026-06-30)

The openclaw-shaped candidate, reached by BUILDING (not literature gap-search). Emerged from the empirical
wall this session hit.

## The empirical chain that forced it
1. Distillation (weights) shelved — 8B is the 3060 ceiling.
2. Edit-mechanics levers (static harness) — null on pass@1 (A/B 0.333 vs 0.300).
3. Behavior-keyed skill injection — null; **even SHOWN the correct fix, the 8B applies it only 2/4.**
4. Bigger model (qwen2.5-coder:14b) — **intractable on the 3060 (728s/attempt, offloads) AND failed
   hard_015 attempt 1.** The big-model escape is CLOSED for this regime.
=> The wall is EDIT-APPLICATION RELIABILITY, and it is a HARNESS problem, not a model-capacity problem
   (consensus: Sourcegraph, SRI Lab, CODESTRUCT 2604.05407).

## The mechanism (research-backed, large effect on SMALL models)
- CODESTRUCT (arXiv 2604.05407): AST structured action space — edits = "select a valid AST op at a location",
  not "generate raw text". Eliminates string-match/indent/bracket failures. Helps 8B-scale disproportionately
  ("shifts the task from generate-correct-syntax to identify-location+operation — cognitively simpler").
- Grammar-constrained decoding: Qwen3-0.6B Bash pass 16.7%->59.2%; 13-small-model avg 62.5%->75.2% (NVIDIA).
  Correctness-Guaranteed Code Gen via Constrained Decoding (arXiv 2508.15866).
- Why it works: a big model's edge is producing valid complex output free-form. CONSTRAIN the output to
  only-valid actions and that edge evaporates -> every model emits valid edits, only REASONING matters,
  where small models are far closer to parity.

## The reframe (openclaw-shaped)
"Constrain the actions, and a cheap local model is ENOUGH — then GROW it on your verifier."
- Removes the assumed constraint: "you need a frontier model for reliable agentic edits."
- Opens the category: private, offline, COMPOUNDING agentic coding on a $400 GPU.
- The cheap-hardware constraint FORCES it (big models intractable here) rather than fighting it — the rare
  case where our limitation is the thesis's strength.
- The technique (constrained decoding / AST edits) is KNOWN; the INVENTION is the reframe + the combination
  with verifier-driven self-improvement in the cheap-local regime + making-it-work (exactly how agentic
  coding was invented from ReAct+tools — the use, not the algorithm).

## Buildable + testable NOW (the proof experiment)
Add a constrained / AST-grounded edit action to the harness (or a grammar-constrained APPLY step). Re-run the
grow-competence demo on the FROZEN 8B. Measure: does "applies known fix 2/4" become reliable (>=4/5)?
- If YES -> the edit-reliability wall falls, the grow-competence loop works, and the category has its proof.
- If NO  -> the wall is deeper than the edit interface; report honestly.
This is the single highest-leverage next build: it could unlock the entire "grow competence on cheap local
hardware" category — the openclaw-scale bet.

## Honest caveat
Constrained DECODING needs token-level logit control; Ollama exposes limited control. The cheap version is a
grammar-constrained APPLY: the model proposes a fix, then a structured/AST step validates + repairs it to a
guaranteed-valid edit before write (the project already has editverify/apply_patch seeds to build on). That
gives the reliability win without retraining or logit access. Scope the cheapest version first; measure at K>=8.
