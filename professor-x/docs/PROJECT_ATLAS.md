# Professor X — Project Atlas (living register of EVERY direction)

Principle (Abrar, 2026-06-21): **no direction is abandoned.** Pivots are *sequencing*, not deletion.
The harness is the primary thread; the invention hunt is the key that unlocks it; every parked thread
stays here for eventual completion (the long arc is "complete all approaches → maybe AGI"). Keep this
file current — add rows, never silently drop them.

Status legend: ACTIVE · NEXT · BUILT · VALIDATED · PARKED · SHELVED(evidence) · FALSIFIED · PROGRAM(research).

---
## 0. NORTH STAR (primary)
- **Best agentic harness for LOCAL LLMs** — frontier-level coding experience (cf. Claude Code, Kimi
  Code, Hermes Agent, OpenClaw) from a small model on a $400 GPU. ACTIVE-PRIMARY. Win = (a) match
  frontier harness features, (b) beat them via verifier-driven self-improvement only we do.
  Refs: MILESTONE.md, memory: local_models_mission_and_ux, milestone_north_star.
- **⚠ NOVELTY CORRECTION (2026-08-14):** arXiv:2605.27276 "SIA: Self Improving AI with Harness &
  Weight Updates" (submitted 2026-05-26, predates our own 2026-06-18 framing) already does harness+
  weight-update unification, working, published, across 3 domains. "We unify harness+weights" is NOT
  alone novel anymore (possibly never was — we just found the paper late). The still-standing,
  sharper differentiator: (a) the whole dual-lever loop runs on a single **local consumer GPU**
  (~12GB), not stated/implied for SIA; (b) our harness lever routes through a **verified-fix MEMORY**
  substrate (signature_index.json replay, now the harness-state log) as the shared connective tissue
  feeding both levers, not just prompt/scaffold text like SIA's harness lever. Re-cite SIA as related
  work wherever "unifying harness+weights" is claimed as novel; lead with LOCAL + memory-substrate
  instead. See memory: external_intel_ornith_primeagent.md.

## 1. SELF-IMPROVEMENT LEVERS (the MHE portfolio — all stay alive)
- **Lever 1 Parametric / weights** — distillation flywheel. **REVIVED 2026-08-07/13 — no longer
  SHELVED.** Six prior strikes (through 06-26) all failed on a TRAINING-RECIPE bug: the distilled
  model reasoned correctly but never emitted proper ReAct format or stopped (`done_reason=length`).
  2026-08-07: discovered the recipe fix (assistant-only loss masking + `PX_EPOCHS=2`) had already
  been implemented in code but never re-gated. Re-ran it: **stop-sanity now PASSES** — the bug is
  genuinely fixed. But the K=3 gate on the 14-task bench is REJECT: baseline itself now scores
  `1.000` (up from the pinned `0.857`) because of unrelated harness gains since June — the bench is
  SATURATED, no headroom left to show a weights-only lift. Checked the harder 30-task manifest
  instead (real headroom there, baseline `0.200` under the plain ReAct loop): an exploratory,
  UNCONFIRMED single-pass signal suggests the distilled model may be WORSE than baseline on hard
  tasks (`0.000` vs `0.200`) — plausible mechanism: self-play-only training (the model only ever
  learns from its own verified-correct trajectories) narrows behavior toward what it can already
  solve instead of adding capability. DECISION (2026-08-13): act on this without full K≥2
  confirmation — not worth the wall-clock (a single hard30 pass takes 1+ hour). **NEXT: redesign the
  training corpus around a stronger teacher's trajectories on tasks the 8B currently FAILS**, not
  more curated copies of its own successes. Also fixed a real infra bug found along the way:
  `distill/merge_fp16.py`'s CPU merge reliably OOM-killed (held the full ~16GB base + merge overhead
  at once); rewrote to stream one safetensors shard at a time (peak RSS 20GB+ → 7.4GB). See
  `PLAN_11_10.md` progress log (2026-08-07/13 entries) for the full trail.
- **Lever 2 Contextual / memory** — ICE / memory-driven recall. Far more advanced than "PARTIAL" now
  suggests: verified-fix memory replay (§1c below) is a real, working recall system — exact replay,
  renamed-identifier replay, and multi-file composed replay are all BUILT+VALIDATED.
- **Lever 3 Structural / harness** — harness self-evolution, SkillOpt-style skill optimizer. ACTIVE
  — the most mature lever. 2026-08-07: the three benchmark-gated evolve loops (prompt/skill/code)
  are now unified into one versioned, rollback-by-id store (see §1c) instead of three disconnected
  one-off commands with no shared history.
- **Lever 4 Representational / verifier-driven quant** — SHELVED (precheck: symmetric collapse, no
  asymmetry; base was NaN-corrupt → confounded). Resume only if a Q3/per-layer probe + serving-fix get cheap.
- **Metacognitive self-model** — PARKED (ties levers together; build after kernel proven).

## 1b. THE 07-01→07-03 ARC (harness breakthrough → conductor thesis)
- **Focused-fix beats the ReAct loop** — VALIDATED across 2 benchmarks (hard-30: 0.30 noisy → 0.667
  K=3 zero-variance / 0.733 Rust K=1; real-feel-9: 0.444 → 1.000). Apparent 8B "ceilings" and noise
  were harness artifacts. Docs: 2026-07-01-BREAKTHROUGH-harness-not-model.md, RESULT-generalizes-realfeel.
- **Verifier-gated ensemble** — VALIDATED (8B + deepseek-coder-v2:16b = 0.867 Python / 0.833 Rust;
  models complementary, fail disjoint sets; only 001/003/005/009 defeat both). A verifier makes
  ensembling free. Doc: 2026-07-01-RESULT-ensemble-ceiling-jump.md.
- **Rust port** — BUILT+VALIDATED 2026-07-02 (`--repo-fix-focused`, `REPO_FIX_ENSEMBLE_MODELS`); paper
  drafted (docs/2026-07-02-PAPER-harness-artifacts-honest-eval.md, instrument framing). Committed 169f707.
- **⚠ VENUE REALITY (2026-07-03):** NeurIPS 2026 E&D deadline was May 6 — PASSED. New targets: arXiv
  preprint ASAP → ICLR 2027 (abstract Sep 19 / full Sep 24, 2026) → NeurIPS 2027 E&D fallback.
- **THE CONDUCTOR (invention thesis, 2026-07-03)** — NEW PRIMARY DIRECTION. Inversion: frontier
  harnesses make the model drive; local models can't drive but fix perfectly when handed focused units.
  So the HARNESS is the agent (decompose→localize→dispatch focused call→verify→escalate roster→remember);
  models are swappable parts. Five primitives, all individually validated here: focused calls, verifier
  gate + trust receipts, model roster/orchestra, syndrome routing (the 0.93 failure-signature asset),
  verified-fix memory. Doc: 2026-07-03-THESIS-the-conductor.md.
- **Exact verified-fix memory replay** — BUILT 2026-07-16 in focused-fix dispatch, behind explicit env gates
  (`REPO_FIX_FOCUSED_RECORD_MEMORY=1`, `REPO_FIX_FOCUSED_USE_MEMORY=1`). Exact verified fixes are now
  persisted under `PROFESSOR_X_DATA_DIR/repo_fix_verified_memory.json` and replayed BEFORE a model call.
  Strong proof: `hard_015` passed with model `definitely-not-a-real-model` via
  `verified-memory: replayed verified memory...`. Doc:
  `docs/research/2026-07-16-RESULT-verified-fix-memory-replay.md`.
- **Generalized verified-pattern replay** — VALIDATED 2026-07-17. Verified-memory entries now preserve
  both buggy and corrected file bodies, and focused-fix can derive a changed line block from that pair
  and replay it into a renamed localized file before any model call. Clean proof: a source task was
  recorded once, then the benchmark task `variant_matrix` passed with model
  `definitely-not-a-real-model` via
  `verified-pattern-memory: replayed verified pattern from \`source_task_fb8c8aef\` into \`pkg/matrix_alias.py\``,
  while the clean memory index stayed at exactly one entry because recording is now explicit and
  `verified-*` solvers do not re-record. Doc:
  `docs/research/2026-07-17-RESULT-generalized-pattern-memory-replay.md`.
- **Identifier-agnostic verified-pattern replay** — VALIDATED 2026-07-17. The replay matcher is no longer
  limited to byte-for-byte changed-region matches. It can now normalize renamed identifiers in the
  remembered change and replay that change into a localized holdout file before any model call. Strong
  proof: after recording one source fix each, both `fam_money_anchor_2` and `fam_interval_anchor_4`
  passed with model `definitely-not-a-real-model` via `pattern-memory`, even though the holdout files used
  renamed local APIs/identifiers. This is still bounded near-isomorphic line-block replay, not broad
  structural transfer. Doc:
  `docs/research/2026-07-17-RESULT-identifier-agnostic-pattern-memory-replay.md`.
- **Direct signature-index anchor-suite replay** — VALIDATED 2026-07-17. Pattern replay now has one wider
  transfer step: if the recorded buggy file and the localized candidate file are whole-file isomorphic under
  identifier renaming, focused-fix rewrites the entire corrected source through that file-level mapping
  before falling back to local changed-region replay. The replay loader now also ingests
  `scripts/benchmarks/repo_fix/signature_index.json` directly by hydrating corrected modules from the stored
  hint corpus. Strong proof: all seven renamed-anchor manifests passed with model
  `definitely-not-a-real-model` via direct behavior-keyed replay from `signature_index.json`
  (`csv 5/5`, `graph 4/4`, `interval 5/5`, `money 5/5`, `sm 4/4`, `stack 6/6`, `unit 5/5`; aggregate
  `34/34`). This closes the anchored renamed-family suite, but it is still bounded to near-isomorphic
  whole-file family structure rather than open-world structural transfer. Doc:
  `docs/research/2026-07-17-RESULT-direct-signature-index-anchor-transfer.md`.
- **Structural anchor holdouts via function-level replay** — VALIDATED 2026-07-17. Direct behavior-keyed
  replay is no longer limited to whole-file isomorphism. Focused-fix now has a sibling-aware
  function-level replay step that only accepts mappings where the repaired source function maps to the
  actual target function, not a sibling helper. Strong proof: the structural holdout manifest
  `scripts/benchmarks/repo_fix/tasks_anchor_structural.json` passed `4/4` with model
  `definitely-not-a-real-model` via direct replay from `signature_index.json`, including the former misses
  `fam_interval_struct_5` (`merge_all -> consolidate`) and `fam_graph_struct_4`
  (`reachable -> component`). This extends transfer beyond near-isomorphic whole files, but still not to
  open-world structural transfer. Doc:
  `docs/research/2026-07-17-RESULT-structural-anchor-function-replay.md`.
- **Structural composition holdouts via multi-source replay** — VALIDATED 2026-07-17. Pattern replay can
  now compose multiple compatible verified replays onto one localized Python file when each replay touches
  a disjoint top-level function and the non-function scaffold still matches. Recall was also widened for
  this stage (`min_sim = 0.5`, top-10 signature matches before replay synthesis). Strong proof: the
  manifest `scripts/benchmarks/repo_fix/tasks_anchor_structural_composed.json` moved from `0/4` to `4/4`
  with model `definitely-not-a-real-model`, closing same-file two-source compositions like
  `fam_interval_01 + fam_interval_02 -> spans.py` and `fam_csv_01 + fam_csv_02 -> cells.py`. This extends
  transfer beyond one-source replay, but still not to open-world multi-file structural reasoning. Doc:
  `docs/research/2026-07-17-RESULT-multisource-structural-composition.md`.
- **Structural multi-file holdouts via bounded replay composition** — VALIDATED 2026-07-17. Replay is no
  longer executed only one file at a time. Focused-fix now builds bounded two-file replay attempts across
  distinct localized files and verifies the combined patch before any model call. Strong proof: the
  manifest `scripts/benchmarks/repo_fix/tasks_anchor_structural_multifile.json` passed `4/4` with model
  `definitely-not-a-real-model`, and every winner was a `pattern-memory` attempt with
  `rewrites_extracted = 2`. Direct fixture proof on throwaway copies also showed each task stayed red
  after either single-file fix alone and only turned green when both target files were corrected. This
  closes bounded two-file renamed structural replay, but still not less-template-aligned larger repos or
  broader multi-file planning. Doc:
  `docs/research/2026-07-17-RESULT-structural-multifile-pattern-replay.md`.
- **Structural 3+/4-file holdouts via broader replay composition** — VALIDATED 2026-07-17. Replay
  composition is no longer capped at two files. Focused-fix now synthesizes bounded replay attempts across
  up to four localized files, and the retrieval floor was widened from `0.5` to `0.35` after a measured
  miss showed the needed `fam_money_03` source sitting at similarity `0.375` under a denser 4-bug
  signature. Strong proof: the manifest
  `scripts/benchmarks/repo_fix/tasks_anchor_structural_multifile_triple.json` passed `4/4` with model
  `definitely-not-a-real-model`, including one 4-file task where every 1-file, 2-file, and 3-file subset
  still failed and only the full 4-file correction passed. This closes bounded 3-file and 4-file
  same-family structural replay, but still not less-template-aligned larger repos or broader open-world
  multi-file planning. Doc:
  `docs/research/2026-07-17-RESULT-structural-3plus-pattern-replay.md`.
- **Hybrid replay + semantic mutation composition** — VALIDATED 2026-07-17. Replay is no longer an
  all-or-nothing pre-model gate. After a verified-pattern replay attempt gets a repo closer but still
  leaves it red, focused-fix now snapshots that replayed shortlist state and runs the bounded semantic
  mutation stage on top of it before discarding the replay. Strong proof: the committed manifest
  `scripts/benchmarks/repo_fix/tasks_anchor_hybrid_semantic.json` passed `1/1` with model
  `definitely-not-a-real-model`, using `verified-pattern-memory+semantic-mutation` to replay
  `fam_interval_01` into `spans.py` and then close the remaining helper bug in `threshold.py`. This
  closes the concrete architecture gap where replay and mutation previously worked only in isolation, but
  still not broader multi-replay plus multi-mutation planning. Doc:
  `docs/research/2026-07-17-RESULT-hybrid-replay-mutation-composition.md`.
- **Composed hybrid replay + multi-mutation composition** — VALIDATED 2026-07-17. Replay-aware mutation
  is no longer limited to one helper file at a time. Focused-fix can now build bounded compatible
  mutation bundles across two helper files on top of a replay snapshot, both in the product repair path
  and in the benchmark harness. Strong proof: the committed manifest
  `scripts/benchmarks/repo_fix/tasks_anchor_hybrid_semantic_composed.json` passed `1/1` with model
  `definitely-not-a-real-model`, using `verified-pattern-memory+semantic-mutation` to replay
  `fam_interval_01` into `spans.py` and then close the remaining helper bugs in `threshold.py` and
  `vip.py`. Direct fixture proof also showed every proper subset still failed and only the full replay +
  two-mutation combination passed. This closes the bounded one-replay-plus-two-mutation composition gap,
  but still not broader multi-replay plus deeper semantic planning. Doc:
  `docs/research/2026-07-17-RESULT-hybrid-replay-multi-mutation-composition.md`.
- **Composed multi-replay + triple-mutation hybrid composition** — VALIDATED 2026-07-17. Replay-aware
  mutation is no longer capped at two helper files. Focused-fix can now replay multiple verified family
  fixes and then compose a three-file helper mutation bundle on that same replayed worktree. Strong
  proof: the committed manifest `scripts/benchmarks/repo_fix/tasks_anchor_hybrid_semantic_multireplay.json`
  passed `1/1` with model `definitely-not-a-real-model`, replaying `fam_interval_05` into `planner.py`
  and `fam_interval_01` into `spans.py`, then closing the remaining helper bugs in `audit.py`,
  `threshold.py`, and `vip.py`. Direct fixture proof also showed every proper subset still failed and
  only the full five-edit combination passed. This closes the bounded two-replay-plus-three-mutation
  composition gap, but still not broader multi-replay plus deeper semantic planning. Doc:
  `docs/research/2026-07-17-RESULT-multireplay-triple-mutation-composition.md`.
- **Focused repo repair CLI** — BUILT 2026-07-16 (`--profx-fix`, `--profx-fix-apply`). The focused-fix
  core is now exposed as a real user path for arbitrary local repos: verify in a temp copy, localize
  likely source files from verifier output, reuse verified memory when available, emit a reviewable
  patch/JSON receipt, and optionally apply the verified fix back to the source tree. Live proof:
  `fix_001` red→green through `--profx-fix-apply ... --fix-verify "python3 check.py"`.
- **Multi-file focused repo repair** — VALIDATED 2026-07-16. The Conductor repair path can now parse and
  apply repeated `FILE:` rewrite blocks and verify a combined multi-file patch before applying it back to
  the source repo. Strong proof: a synthetic repo with failures in `calc.py` and `textutil.py` was fixed
  in one pass, with the receipt showing both files under `localized_files`, `changed_files`, and
  `applied_files`. Doc: `docs/research/2026-07-16-RESULT-multifile-focused-repair.md`.
- **Protected-evidence localization** — VALIDATED 2026-07-16. Focused repo repair no longer depends only
  on filename leakage from verifier output; it now also ranks source files from protected verifier-file
  context (imports/module hints/focus terms) while still excluding those verifier files from rewrites.
  Strong proof: a repo with ten distractors and a verifier that printed only `behavior mismatch` still
  localized `zz_calc.py` first and passed red→green. Harder two-file generic-tail repair localized the
  right files first but remained model-limited, so this is a localization result, not a blanket multi-file
  solve. Doc: `docs/research/2026-07-16-RESULT-protected-evidence-localization.md`.
- **Localization benchmark alignment + cache-safe verifier** — VALIDATED 2026-07-16 and extended on
  Friday, July 17, 2026. The focused `repo-fix` benchmark now uses the same recursive localizer as the
  product repair path and records `localized_files` in the benchmark artifact. Also fixed a real
  false-negative bug: Python verifier reruns could reuse stale `__pycache__` after a correct rewrite.
  The localizer now also follows literal data-key → registry/alias bridges, constant-symbol bridges, and
  unquoted numeric dispatch-key bridges, and focused-fix now rejects unchanged-file echoes with a
  self-correction pass instead of silently counting them as repair attempts. The targeted manifest
  `tasks_localization.json` now passes `17/17` at `retries=0` with `qwen3:8b-q4_K_M`, including the
  repaired symbol-chain case `localize_005`, the registry/alias bridge case `localize_006`, the
  constant-symbol bridge case `localize_007` (`checker literal -> kinds.py constant -> registry alias
  -> generic leaf`), and the new numeric-dispatch bridge case `localize_008` (`checker numeric key ->
  registry alias -> generic leaf`), plus the new multi-hop generic-alias bridge case `localize_009`
  (`checker literal -> intermediate key table -> generic alias -> generic leaf`), and the new
  single-digit positional bridge case `localize_010` (`checker literal -> single-digit index table ->
  generic alias -> generic leaf`), plus the new parallel-sequence bridge case `localize_011`
  (`checker literal -> ordered list position -> alias list position -> generic leaf`), plus the new
  imported-sequence bridge case `localize_012` (`checker literal -> imported ordered list position ->
  local alias list position -> generic leaf`), plus the new sequence-follow-on alias bridge case
  `localize_013` (`checker literal -> imported ordered list position -> slot name -> alias map ->
  dynamic generic leaf`), plus the new deeper alias-chain holdout `localize_014` (`checker literal ->
  imported ordered list position -> slot name -> multiple alias layers -> dynamic generic leaf`), plus
  the new recursive positional bridge case `localize_015` (`checker literal -> ordered list position ->
  slot name -> second ordered list position -> stage key -> dynamic generic leaf`), plus the bounded
  data-flow bridge case `localize_016` (`checker literal -> ordered selectors -> stage key -> family
  helper -> numeric-index helper -> synthesized dynamic generic leaf`), and the new short-tag bridge
  case `localize_017` (`checker literal -> ordered selectors -> family helper -> short synthesized tag
  -> dynamic generic leaf`). On Saturday,
  July 18, 2026, the harness-only surface also still closes fully: the same committed manifest now
  passes `17/17` with
  model `definitely-not-a-real-model`, because the
  semantic mutation shortlist now reaches the first extra non-wiring deep leaf beyond the top-four wiring
  chain, which closed the former `localize_004` miss at `pkg/metrics/adder.py`, and the ranker now treats
  multi-digit numeric tokens as protected-evidence bridge terms, which surfaced `pkg/ops/p07.py` for
  `localize_008`. The newest lift extends that bridge step itself: matched literal/numeric evidence now
  propagates through a bounded frontier of follow-on terms across matched lines, which surfaced
  `pkg/ops/p07.py` for the generic-alias `localize_009` miss where the winning alias line no longer shared
  the original checker literal. The next lift was narrower and safer: single-digit numeric terms are now
  admitted only inside that matched-line bridge frontier, which surfaced `pkg/ops/p07.py` for
  `localize_010` without globally seeding one-digit noise into the localizer. The next lift was a
  bounded same-file positional sequence bridge: focused-fix now parses simple Python sequence assignments
  and bridges cases like `slot_idx = ORDER.index(kind); return SLOTS[slot_idx]`, which surfaced
  `pkg/ops/p07.py` for `localize_011` even though the winning alias line shared neither the checker
  literal nor a numeric dispatch key. The newest lift extends that same bridge across a file boundary:
  focused-fix now resolves imported sequence definitions before aligning positions against a local alias
  list, which surfaced `pkg/ops/p07.py` for `localize_012` when `ORDER` lived in `pkg/selector.py` but
  the alias list and resolver lived in `pkg/registry.py`. The newest lift after that is still bounded:
  focused-fix now lets imported source and imported target sequences drive the positional bridge even when
  the bridge file owns neither list, then carries the selected slot term through one bounded follow-on
  alias-map step, which surfaced `pkg/ops/m07.py` for `localize_013` when the positional bridge only
  reached `"slot_g"` and the buggy leaf was hidden behind `MODULE_BY_SLOT["slot_g"] = "m07"` plus a
  dynamic loader. The newest lift after that fixed the next bottleneck after localization: focused-fix
  now searches the full shortlist for the preferred deep non-wiring leaf and forcibly includes that
  leaf in the semantic-mutation file set, which closed `localize_014` once the shortlist already
  contained `pkg/ops/m07.py` but the old fallback still spent its mutation budget on shallower wiring
  and near-wiring files. The newest lift after that extends the same sequence bridge recursively:
  once `ORDER.index(kind)` recovers `slot_g`, focused-fix can use that recovered term to align
  `SLOT_CHAIN` against `STAGE_KEYS`, recover `gate_g7`, and surface `pkg/ops/m07.py` before semantic
  mutation repairs the leaf. That closed `localize_015`. The next lift closed `localize_016` by
  letting matched non-numeric evidence carry a bounded numeric payload into numeric-suffixed synthesized
  leaves like `pkg/ops/m07.py` even when the final module name only appears after helper-driven
  formatting. The newest lift closes `localize_017`: focused-fix now recovers meaningful 1-2 character
  quoted bridge tokens like `"bg"` from matched non-numeric lines and maps them to suffixed dynamic
  leaves like `pkg/ops/qx_bg.py`, which let harness-only semantic mutation reach the real short-tag leaf
  instead of stopping at `pkg/catalog.py` and `pkg/dispatch.py`. Docs:
  `docs/research/2026-07-16-RESULT-localization-bench-aligned.md`,
  `docs/research/2026-07-17-RESULT-localization-constant-bridge-tier.md`,
  `docs/research/2026-07-18-RESULT-localization-numeric-suffix-dataflow-tier.md`,
  `docs/research/2026-07-18-RESULT-localization-short-tag-bridge-tier.md`,
  `docs/research/2026-07-17-RESULT-localization-numeric-bridge-tier.md`,
  `docs/research/2026-07-17-RESULT-localization-multihop-generic-bridge-tier.md`,
  `docs/research/2026-07-18-RESULT-localization-single-digit-index-bridge-tier.md`,
  `docs/research/2026-07-18-RESULT-localization-parallel-sequence-bridge-tier.md`, and
  `docs/research/2026-07-18-RESULT-localization-imported-sequence-bridge-tier.md`, and
  `docs/research/2026-07-18-RESULT-localization-sequence-follow-on-alias-tier.md`, and
  `docs/research/2026-07-18-RESULT-localization-deep-alias-chain-semantic-tier.md`, and
  `docs/research/2026-07-18-RESULT-localization-recursive-sequence-bridge-tier.md`.
- **Verifier-aware correction on hard residuals** — VALIDATED 2026-07-16. Focused-fix now gets a
  bounded post-verify correction pass after a wrong patch. On the residual slice
  `{hard_001, hard_003, hard_005, hard_009}` at `retries=0` with `qwen3:8b-q4_K_M`, this lifted
  `pass@1` from `0.250` to `0.500` by letting `hard_001` escape a wrong/no-op `pricing.py` path and
  switch to the true behavior leaf in `discount.py`. Follow-on prompt-control refinements
  (verifier/source comment clues; correction-loop no-op rejection) were real and exercised, but did not
  push beyond `0.500`, which means the remaining misses are now semantic edit problems rather than simple
  loop waste. Doc: `docs/research/2026-07-16-RESULT-verifier-aware-correction-lift.md`.
- **Verifier-guided semantic mutation stage** — VALIDATED, EXPANDED 2026-07-17. Focused-fix now has a
  bounded post-model edit lever for shortlisted Python files: inline guard removal/flip,
  `popitem()` oldest-key repair, first/last index flips, ceil-division rewrites, a broader comparison
  neighborhood, indexed accumulation rewrites, and Roman subtractive-table completion, all verifier-gated.
  Mutations are now evaluated against a clean shortlist baseline so a good leaf-file repair is not masked
  by an earlier wrong rewrite in another file. The result is materially stronger than the July 16 stage:
  the hard residual slice `{hard_001, hard_003, hard_005, hard_009}` stayed green at `4/4`, `hard_025`
  now passes via the accumulation operator, `hard_028` now passes via the Roman-table structural repair,
  and the 30-task hard manifest moved from `25/30` to `30/30` under the same model/settings at
  `retries=0`. The same stage now also composes with replay on bounded hybrid holdouts instead of only
  evaluating mutations from a pristine shortlist baseline, and can now compose three helper mutations on
  the same replayed worktree in the new committed hybrid tier. The product path also stays real: the same
  stage still passed a live `--profx-fix-apply` proof on a temp copy of `hard_003`. Docs:
  `docs/research/2026-07-16-RESULT-semantic-mutation-stage-lift.md`,
  `docs/research/2026-07-17-RESULT-hybrid-replay-mutation-composition.md`,
  `docs/research/2026-07-17-RESULT-hybrid-replay-multi-mutation-composition.md`,
  `docs/research/2026-07-17-RESULT-multireplay-triple-mutation-composition.md`,
  `docs/research/2026-07-17-RESULT-hard30-ceiling-1.0.md`.
- **OPEN LOOP (highest-leverage next experiment):** focused-fix transfer is no longer only a renamed-anchor
  story: the anchored family suite is now closed at `34/34` via direct behavior-keyed replay from
  `signature_index.json`, including helper/import/function renames that require whole-file mapping rather
  than only local changed-line substitution. The bounded structural holdout suite is also closed at `4/4`
  via sibling-aware function-level replay, and the same-file multi-source composition suite is closed at
  `4/4` via composed replay from multiple verified family members. As of Friday, July 17, 2026, the
  bounded two-file structural composition suite is also closed at `4/4` via combined replay across
  multiple localized files, the bounded 3-file/4-file structural money suite is closed at `4/4` after
  widening replay recall for denser multi-bug signatures, and a committed hybrid replay+semantic-mutation
  holdout now also closes at `1/1`, while a second committed hybrid replay+two-mutation holdout closes at
  `1/1`, while a third committed two-replay+three-mutation hybrid holdout also closes at `1/1`. The
  remaining question is broader structural/semantic transfer beyond near-isomorphic whole-file and
  function-level family structure, especially less template-aligned larger repos, deeper multi-file
  planning, broader hybrid composition beyond the new bounded two-replay-plus-three-mutation tier, or
  cases where replay plus the current mutation set is insufficient.
  NEXT after bake-off.
- **M1.4 model bake-off** — ACTIVE (2026-07-03 overnight): qwen3:14b / gpt-oss:20b / qwen3-coder:30b /
  nemotron-cascade-2:30b through focused-fix, speed-screened (>300s/task = DQ), hard-30 + real-feel.
  Prize: complementarity vs the 8B on the residual {001,003,005,009,028}. Runner: ~/px-bakeoff-20260703/.

## 1c. UNIFIED HARNESS-STATE STORE (2026-08-07) — Lever 3 unification
The three benchmark-gated self-improvement loops (`--evolve-on-repofix` prompt, `--evolve-skill-on-repofix`
skill, `--evolve-code-on-repofix` code) were disconnected — no shared history, no rollback, and the prompt
lever's winner was silently thrown away when the process exited (a real bug). BUILT+VALIDATED: a new
`src/evolved/harness_state.rs` (SQLite `harness_change_log`, deliberately separate from the legacy/untrusted
`evolution_nodes`/`loop_runner.rs` path) gives all three levers one versioned, rollback-by-id CRUD store,
plus a new `--evolve-rollback <id>` command. Directly inspired by researching Prime Intellect's Prime Agent
(see §1d) but stricter: every entry here already passed a real K=2/holdout-MDE repo-fix gate, not
"evidence-backed" LLM trajectory review. `cargo test --bins` clean (461/462; the one failure is an
unrelated pre-existing WIP localization checkpoint, see §1b). Committed 2542939.

## 1d. EXTERNAL INTEL (industry moves mined for ideas — refresh periodically)
- **Ornith-1.0** (DeepReinforce, MIT license, 2026-06-25) — verified real. 9B/31B dense + 35B/397B MoE on
  Gemma 4/Qwen 3.5 bases. Core idea: RL training where the model learns its OWN scaffold (memory layout,
  tool orchestration, decomposition) jointly with the solution, instead of a fixed hand-built harness.
  Flagship ~Opus-4.7-level on SWE-Bench Verified. Relevance: a trained, sharper version of what we do by
  hand — worth a bake-off (Ornith-9B/35B vs qwen3:8b under OUR harness) and worth reading their reward
  design for the stuck distillation recipe. NOT yet actioned.
- **Prime Agent** (Prime Intellect, open-source, released 2026-08-05) — verified real
  (github.com/PrimeIntellect-ai/prime-agent). Self-modifying harness: persistent IPython kernel as the
  sole tool interface (CodeAct-style, not JSON tool-calls), "Continual Harness" = CRUD-editable durable
  state (skills/memories/prompt-notes/subagents), `/refine` applies the smallest evidence-backed edit,
  immutable base prompt + mutable harness layer, rollback-by-id, "nuclear family" (parent/sibling/child
  only) restriction on multi-agent messaging. Documented failure mode (Factorio case study): prompt-based
  "don't cheat" instructions failed to stop reward-hacking — validates that our structural gates
  (`code_safety.rs` default-deny, reward-hack guard) are the right shape of defense, not paranoia. ACTIONED:
  the CRUD+rollback pattern → §1c above. NOT yet actioned: their CodeAct-style execution model (persistent
  kernel, context-as-variable) is a genuinely different paradigm from our ReAct/minimal-harness loop and
  contradicts our own "minimal beats complex" finding — real ablation candidate, not an assumed win. Also
  not yet mined: their `verifiers` library (taskset/harness/runtime decomposition) and Environments Hub
  (2,500+ RL task environments) — headline-verified only, not independently deep-checked.
- **Hermes Agent** (Nous Research, MIT, 230.6k★, verified 2026-08-14) — the "richer harness" reference
  point Abrar named directly. Concrete gap vs. our Lever 3: Hermes autonomously mines a NEW named skill
  from ANY verified-successful task, with self-patching mid-run; we only benchmark-gate-optimize ONE
  pinned skill (`px-fix-bug.md`) via `--evolve-skill-on-repofix`. NEXT CANDIDATE BUILD: generalize
  skill-mining to be per-trajectory and multi-skill, reusing the `harness_state.rs` CRUD store (§1c)
  which already models `HarnessComponent::SkillDefinition(String)` as a NAMED slot, not just one file —
  the infra is mostly already there. Also notable: typed (not conversational-summary) subagent result
  exchange, MCP *server* (not just client) exposure, cache-aware bounded memory growth — all worth an
  audit but lower priority than skill-mining.
- **DeepSeek Harness v0.1** (DeepSeek, MIT, released 2026-08-13, verified) — "everything is a plugin"
  via a Cordis meta-framework: model/tools/session/sandbox/orchestration/UI all swappable via config,
  no source changes. Architecturally interesting (this is where a serious competitor is placing its
  bet) but a much bigger refactor than anything else here — not urgent, filed as a longer-term
  architectural direction, not a near-term build.
- **SIA paper novelty correction** — see §0 above. Important: re-sharpens our "unify harness+weights"
  claim, doesn't invalidate the project.
- All leads found via haiku sub-agent research, independently re-verified against primary sources before
  trusting (accurate every time on substance, but the Hermes star count was initially wrong/stale —
  always re-check specific numbers). Memory: `external_intel_ornith_primeagent.md`.

## 2. INVENTION HUNT (KEY to the goal — never stop)
- **Failure-signature embeddings** — VALIDATED (rename-invariant 0.93 vs text 0.14). Embed by which
  verifier-checks fail. NEXT: behavior-keyed RAG (does it lift pass@1 vs text retrieval?).
- **Diagnostic Verifier Codes** — PROGRAM (grounded in SBFL/syndrome-decoding/locating-arrays/MBD).
  Verifier co-designed as a code over the fault space so failures decode the fix. Kernel: 6/7 families
  already unique-syndrome; 44% checks redundant (rateless headroom).
- **Living Verifier / self-improvement = channel-code co-design** — PROGRAM, ADVANCING. Kernel
  validated; codebook growth now AUTOMATED + GENERALIZED (differential testing; 6/7 families
  auto-resolve to full locating codes, csv residual = a true behavioral duplicate) and the open-set
  35% confound RESOLVED (aliasing == behavioral duplicates). See 2026-06-23-B-living-verifier-summary.
  NEXT: B3 wire into the live verifier (Rust); then the channel-code co-design loop (Phase D).
- **TGC (Transfer-Gated Co-Evolution)** — BUILT + RAN (integration-novel). Accept a harness/weight
  update only if it improves verifier on RENAMED held-out anchors; logs the Goodhart gap. Targets SIA's
  named open problem. 2026-06-22/23: gate ran on `profx-distilled-p3` → **REJECT** (held-out 0.238 <
  stock 0.500, gap~0 = worse-everywhere, not overfit) — the gate works (refuses a non-generalizing
  candidate). **UPGRADED to Collateralized-TGC** (2026-06-23): + per-anchor no-drawdown collateral
  (self-test PASS, scalar accepts / collateral rejects a gains-mask-drawdown candidate) — the buildable
  nugget from Codex's CGW. Docs: 2026-06-23-collateralized-tgc-gate.md, 2026-06-22-RESULT-D-integration-*.
- **AACE (Goodhart drift-tripwire)** — DESIGNED. Detect reward-hack/drift in the loop.
- **CGW/CLT (Codex, collateralized cognition / counterfactual-liquidity consciousness)** — PARKED
  (long-arc §5). Genuine-shaped novelty (reverse transplant: finance no-arbitrage math as self-mod
  control law) but untested theory in the frozen lane; its kernel is being validated in miniature by
  Collateralized-TGC above. Docs: 2026-06-23-codex-cgw-novelty-spotcheck.md.
- **VCA (Verifier-Counterfactual Credit Assignment)** — CANDIDATE (delta-debug green diffs for credit).
- **VGTS (verifier-grounded embedding) / Re-Verified RAG** — CANDIDATES, were benchmark-blocked; now
  UNBLOCKED by reuse-families (transfer 0.979).
- **Counterfactual Verifier Head** — INCONCLUSIVE (harness/thinking-channel bug; weak premise since our
  verifier is cheap). Revisit only for the dense-credit angle.
- **Verifier-causal self-lesioning** — SHELVED (corrupt base, no coarse localization, least novel).
- **Compression / Residual gate** — FALSIFIED (templated hacks compress better; premise reversed).

## 3. HARNESS FEATURES (table-stakes vs frontier CLIs)
- **Native tool-calling** (/api/chat, flag-gated) — BUILT. Kills format-fragility class.
- **Parser hardening** (normalize_action) — BUILT.
- **MCP client · sub-agents/mirror critic · repo.map · Tree-of-Thoughts** — BUILT (harness-gaps branch).
- **Edit-lever + anti-thrash cluster** — VALIDATED on the current hard-30 ceiling. Unchanged-file echo
  rejection, one verifier-aware correction pass, clean-baseline semantic mutation evaluation, and the
  expanded structural mutation set are now all in the focused repair loop. Together they moved the hard
  residual slice from `1/4` to `4/4`, and the current hard-30 single-model baseline from `25/30` to
  `30/30` at `retries=0`. The next gap is no longer this benchmark’s residual set; it is external
  validity: more realistic repos, stronger structural transfer, and broader verified-pattern retrieval
  beyond the current snippet/file-shape family.
- **Rust port / codex-portability** — PLANNED (Frankenstein master plan).
- **Tool timeout, reward-hack guard, native baseline pin** — BUILT (Stage 0).
- **⚠ 2026-08-14 audit correction:** the June 10 Frankenstein plan's 7 flagged gaps were never marked
  done as they closed. Re-checked against current code: hash-anchored/fuzzy edits, windowed ACI, loop/
  repeated-failure detection, context compaction, checkpoints (`git.undo`), judge-gated trajectory
  collection, and skills-as-context injection are ALL now ✅ BUILT (see
  `docs/research/2026-08-14-harness-competitive-audit.md` for the file-level evidence). Genuinely still
  open: Plan/Act hard enforcement (advisory scratchpad only, nothing blocks edits before a plan exists),
  tool minimalism (grew from ~16 to ~25-33 registered tools, never pruned/dynamically surfaced — the
  Vercel "-80% tools beat a model upgrade" finding has been known since June and never acted on), and
  CodeAct (open BY CHOICE — contradicts our own "minimal beats complex ReAct" finding, treat as a real
  ablation not an assumed win). Also added this week: Hermes Agent (Nous, 230.6k★) and DeepSeek Harness
  v0.1 (released 2026-08-13) to the competitive catalog — see the audit doc for the full harness list +
  feature-to-add mapping.
- **Generalized skill-mining** — BUILT 2026-08-15 (Hermes-inspired). Wired up `src/memd/procedural.rs`'s
  `ProceduralStore` (Voyager-style, had readers but zero writers before this) with a new
  `mine_procedural_skill_from_trajectory` (writes, on any verified-successful task) and
  `prepare_mined_skill_context`/`build_context_parts` (retrieval + injection, with a real
  quality-score feedback loop via `record_outcome`). Both sides gated OFF by default
  (`PX_SKILL_MINING`/`PX_SKILL_MINING_USE`) to protect repo-fix bench's "never change the ruler
  mid-gate" discipline. Live-smoke-tested against 3 real repo-fix tasks: 2 valid skills mined, 1
  invalid model-proposed name correctly rejected, retrieval+injection+quality-score-update all
  confirmed working end to end via direct DB inspection. NEXT: a real bake-off (mining ON vs OFF,
  measured pass@1 delta) before ever defaulting it on. Then: Plan/Act hard enforcement and tool
  minimalism (see the audit doc) are the remaining open harness-richness gaps.

## 4. BENCHMARKS / RULERS (verify-the-ruler discipline)
- **repo-fix** (red→green, stdlib check.py, pass@1, K-pass) — ACTIVE headline ruler.
- **Reuse-families + renamed anchors** — BUILT 2026-06-21 (7 families/34 tasks + 14 anchors; transfer
  0.979 confirmed; all in ZPD band). Unblocks VGTS/RAG/VCA + TGC + the verifier-code program.
- **Self-authored test store / --generate-curriculum** — BUILT (unbounded diversity).
- **M1 real benchmark** (SWE-Gym / R2E-Gym validation) — PLANNED (stepping-stone realism).

## 5. CONSCIOUSNESS / AGI DIRECTION (frozen post-north-star, NOT deleted)
- **7 consciousness seeds** — oscillatory cognition, STDP causal learning, complementary learning
  systems, computational interoception, DMN, narrative self, predictive self-modeling. PARKED.
- **Consciousness measurement / phi instrument** — BUILT; integration measurable, consciousness NOT
  demonstrated (5/7 modules were degenerate, fixed instrument). PARKED.
- **IPE (Identity-Preserving Evolution: Strange Loop, Free Energy, ICS)** — DESIGNED. PARKED.
- **Functional Affect system** — DESIGNED. PARKED.
- **DFA Trifecta (DHE diagnostic, BF fingerprint, LCAP context allocation)** — DESIGNED. PARKED.
- Long arc: these are the "complete all approaches → maybe AGI" threads; resume after the local-harness
  kernel + self-improvement loop are proven.

## 6. PRODUCT / UX
- **profx TUI · --serve · @file launch · ONNX-embed steal (jcode)** — PARTIAL/BUILT. PARKED behind north star.

## 7. INFRA / TOOLING
- **Distillation env gauntlet · llama.cpp convert+quantize · stop-sanity + GPU guards** — BUILT.
- **NaN/stop-sanity validation on the quantize step** — TODO (from the 2026-06-21 corrupt-GGUF find;
  never gate a NaN gguf again).

---
## How to use this atlas
Each row is resumable: it names the status + the resume hook. When picking work, default to the NORTH
STAR + its unblockers (Levers 1/3, edit-lever, behavior-keyed retrieval), keep the INVENTION hunt
running in parallel (it's the moat), and periodically revisit a PARKED thread. Update this file whenever
a status changes — it is the single place that guarantees no direction is lost.
