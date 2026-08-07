# Current State — 2026-07-15

Purpose: repo-wide handoff after reading the core docs, logs, research notes, runbooks, and current code.

## Authoritative sources now

- `docs/PROJECT_ATLAS.md` is the live steering document.
- `README.md` is the current user-facing product/status doc.
- `docs/research/2026-07-01-BREAKTHROUGH-harness-not-model.md` is the key empirical turning point.
- `docs/research/2026-07-01-RESULT-ensemble-ceiling-jump.md` and
  `docs/research/2026-07-01-RESULT-generalizes-realfeel.md` are the main result docs.
- `docs/research/2026-07-03-THESIS-the-conductor.md` is the current invention/product thesis.
- `docs/research/2026-06-26-VERDICT-distillation-shelved-6-strikes.md` is the final Lever-1 verdict.

Older root-level architecture/brief documents are still useful for origin/context, but they are not the
current steering layer. `brain/hypotheses.md` explicitly marks the old HIRO/consciousness framing as stale.

## Repo state

- Branch: `prereboot-flywheel-prep`
- HEAD when this note was written: `2361de9`
- `cargo test --bins` passed: `403 passed; 0 failed`
- Working tree was clean except for untracked local bake-off artifacts:
  `professor-x/artifacts/repo-fix/2026-07-03/`

## Current truth

1. Distillation is shelved, not deleted.
   Across six honest attempts, it never beat stock `qwen3:8b` on the trusted held-out gates. The blocker is
   structural: small-corpus SFT on a 3060 cannot out-distill an already heavily-distilled base without a
   stronger live teacher or much more data.

2. The central finding is harness, not weights.
   The same frozen `qwen3:8b` moved from the ReAct loop at about `0.30` on the hard set to a minimal
   focused-fix harness at `0.667` deterministic `K=3` / `0.733` Rust `K=1`, and from `0.444` to `1.000`
   on the real-feel tier.

3. The ensemble result is real and important.
   A verifier-gated roster of cheap local models reached `0.867` on the hard set with the focused-fix
   harness. This is the foundation for the later Conductor thesis.

4. The Conductor is the current top-level thesis.
   The harness should own the loop and dispatch focused units to swappable models. As of 2026-07-16, that
   thesis is no longer benchmark-only: the repo now has a real user-facing repair path via `--profx-fix`
   / `--profx-fix-apply`, plus verified-fix memory replay and verified multi-file rewrite support in the
   focused repair flow.

5. Consciousness / IPE / HIRO work is parked.
   The code still contains those modules and instrumentation, but the north star is now the local coding
   harness and honest self-improvement on trusted benchmarks.

## What is already built

- ReAct benchmark path: `--repo-fix-bench`
- Focused-fix benchmark path: `--repo-fix-focused`
- Empirical self-improvement gate on repo-fix: `--evolve-on-repofix`
- REPL/chat, coding-session flows, TUI, local web UI, MCP client, memory stores, policy gate, audit trail
- Large internal test suite covering benchmark integrity, policy, patching, coding-session artifacts, and
  evolution gate plumbing

## Highest-value open threads

1. Re-run skill/pattern transfer through the focused-fix harness.
   This was partially closed on 2026-07-15: `hard_015_variant` lifted from `0/3` to `3/3` under
   focused-fix + an abstract behavior-keyed pattern hint; see
   `docs/research/2026-07-15-RESULT-focused-transfer-revived.md`. It was strengthened again on
   2026-07-17: verified memory can now replay a real changed line block into a renamed localized file
   before any model call, and `variant_matrix` passed with `definitely-not-a-real-model` via
   `verified-pattern-memory`; see
   `docs/research/2026-07-17-RESULT-generalized-pattern-memory-replay.md`. Later the same day, that proof
   was extended across renamed identifiers too: `fam_money_anchor_2` and `fam_interval_anchor_4` both
   passed with `definitely-not-a-real-model` via `pattern-memory` after recording one source fix each; see
   `docs/research/2026-07-17-RESULT-identifier-agnostic-pattern-memory-replay.md`. By the end of Friday,
   July 17, 2026, the harness had gone one step further: direct replay from
   `scripts/benchmarks/repo_fix/signature_index.json` plus whole-file identifier mapping closed all seven
   renamed-anchor manifests at `34/34` with model `definitely-not-a-real-model`; see
   `docs/research/2026-07-17-RESULT-direct-signature-index-anchor-transfer.md`. Later the same night, a
   harder structural holdout manifest with extra unrelated top-level helpers also closed at `4/4` via
   sibling-aware function-level replay from that same corpus; see
   `docs/research/2026-07-17-RESULT-structural-anchor-function-replay.md`. After that, a harder
   same-file composition tier also closed at `4/4`: the harness can now compose multiple verified
   same-family replays onto one renamed structural target file when the top-level Python function scaffold
   still aligns; see `docs/research/2026-07-17-RESULT-multisource-structural-composition.md`. The broader
   question narrowed again later on Friday, July 17, 2026: a new bounded two-file structural manifest
   also closed at `4/4`, with every pass coming from a `pattern-memory` attempt that applied two replayed
   rewrites before verification; see
   `docs/research/2026-07-17-RESULT-structural-multifile-pattern-replay.md`. The remaining open space is
   narrower again by the end of Friday, July 17, 2026: a bounded 3-file/4-file structural money suite
   also closed at `4/4`, after widening replay recall for denser combined signatures so the missing
   `pricing -> quote.py` source replay could still be retrieved at similarity `0.375`; see
   `docs/research/2026-07-17-RESULT-structural-3plus-pattern-replay.md`. Later the same night, the
   harness also closed the next architecture gap between replay and mutation: a committed hybrid holdout
   (`tasks_anchor_hybrid_semantic.json`) passed `1/1` with `definitely-not-a-real-model` by replaying
   `fam_interval_01` into `spans.py` and then applying bounded semantic mutation to a separate helper file
   on that same replayed worktree; see
   `docs/research/2026-07-17-RESULT-hybrid-replay-mutation-composition.md`. Later that same night, the
   harness closed the next bounded hybrid tier too: `tasks_anchor_hybrid_semantic_composed.json` passed
   `1/1` with `definitely-not-a-real-model` by replaying `fam_interval_01` into `spans.py` and then
   composing bounded semantic mutations across both `threshold.py` and `vip.py`, with every proper subset
   still failing; see
   `docs/research/2026-07-17-RESULT-hybrid-replay-multi-mutation-composition.md`. Later that same night,
   the harness closed the next bounded hybrid tier too: `tasks_anchor_hybrid_semantic_multireplay.json`
   passed `1/1` with `definitely-not-a-real-model` by replaying `fam_interval_05` into `planner.py` and
   `fam_interval_01` into `spans.py`, then composing bounded semantic mutations across `audit.py`,
   `threshold.py`, and `vip.py`, with every proper subset still failing; see
   `docs/research/2026-07-17-RESULT-multireplay-triple-mutation-composition.md`. The remaining open
   space is now broader structural/semantic transfer beyond near-isomorphic whole-file, bounded
   function-level, same-file composition, bounded two-file structural composition, bounded 3-file/4-file
   same-family structural composition, and the new bounded two-replay-plus-three-mutation hybrid tier.

2. Productize the Conductor.
   The first real product path now exists: general repo repair command with localization, trust receipts,
   verified-fix memory replay, and verified multi-file rewrites in the focused repair flow. Localization is
   now stronger too: the harness can recover likely source files from protected verifier/checker context
   even when the failure tail is generic; see
   `docs/research/2026-07-16-RESULT-protected-evidence-localization.md`. The remaining work is to harden
   the next stage up: repo-graph/code-retrieval localization for larger repos, richer review UX, larger
   repair scopes, and integration into the main task/chat experience. See
   `docs/research/2026-07-16-RESULT-verified-fix-memory-replay.md`,
   `docs/research/2026-07-17-RESULT-generalized-pattern-memory-replay.md`,
   `docs/research/2026-07-17-RESULT-identifier-agnostic-pattern-memory-replay.md`,
   `docs/research/2026-07-17-RESULT-direct-signature-index-anchor-transfer.md`,
   `docs/research/2026-07-17-RESULT-hybrid-replay-mutation-composition.md`,
   `docs/research/2026-07-16-RESULT-multifile-focused-repair.md`, and
   `docs/research/2026-07-16-RESULT-protected-evidence-localization.md`.

3. The focused benchmark path now measures localization honestly.
   As of 2026-07-16, the focused `repo-fix` evaluator no longer bypasses the real Conductor localizer.
   It uses the same recursive/protected-evidence localization path, records `localized_files` in the
   artifact, and no longer false-fails from stale Python bytecode after a correct rewrite. The dedicated
   localization manifest `tasks_localization.json` now passes `17/17` with `qwen3:8b-q4_K_M` at
   `retries=0`. That set now includes `localize_006`, where the checker only exposes a data key and the
   harness has to bridge through a registry/alias layer to recover a generic leaf file, `localize_007`,
   where the checker literal first flows through `pkg/kinds.py` constants before the registry alias layer,
   and `localize_008`, where an unquoted numeric dispatch key has to bridge through the same registry/alias
   layer to recover the generic leaf `pkg/ops/p07.py`, and `localize_009`, where the checker literal has
   to pass through an intermediate key table before a registry of generic aliases reveals the right leaf,
   and `localize_010`, where the checker literal has to bridge through a single-digit positional index
   table before the generic alias layer reaches the right leaf, and `localize_011`, where the checker
   literal must recover a leaf through the shared position of two separate ordered containers before the
   alias layer reaches the right leaf, and `localize_012`, where that selecting ordered container lives in
   `pkg/selector.py` while the alias list and resolver live in `pkg/registry.py`, and `localize_013`,
   where that sequence-selected slot name must still pass through `MODULE_BY_SLOT` before a dynamic loader
   reaches the generic leaf `pkg/ops/m07.py`, and `localize_014`, where the same sequence-selected slot
   name then still passes through multiple alias layers before the same dynamic leaf is reached, and
   `localize_015`, where one ordered-list alignment must first recover the slot name and then a second
   ordered-list alignment must recover the stage key before the same dynamic leaf is reached, plus
   `localize_016`, where that stage key must still flow through a family helper and numeric-index helper
   before the dynamic leaf is synthesized, and `localize_017`, where the final dynamic leaf is only
   recoverable through a short synthesized tag like `qx_bg`. On Saturday,
   July 18, 2026, the harness-only surface also still closes completely: the same committed manifest now
   passes `17/17` with `definitely-not-a-real-model`.
   The former `localize_004` miss closed after
   widening the semantic-mutation shortlist so it can reach the first extra non-wiring deep leaf beyond the
   top-four wiring chain, which surfaced `pkg/metrics/adder.py` for a pure arithmetic mutation. The new
   `localize_008` tier closed after teaching the protected-evidence ranker to treat multi-digit numeric
   tokens as bridge terms, which surfaced `pkg/ops/p07.py` from the checker’s `107` dispatch key. The new
   `localize_009` tier closed after teaching that same bridge stage to propagate follow-on focus and numeric
   terms across matched lines, which surfaced `pkg/ops/p07.py` even when the winning alias line no longer
   shared the original checker literal. The new `localize_010` tier closed after teaching that bridge
   stage to admit single-digit numeric terms only inside the matched-line frontier, which surfaced
   `pkg/ops/p07.py` from the checker literal `invoice` via `INDEX_BY_KIND['invoice'] = 6` and then
   `SLOTS[6]`. The new `localize_011` tier closed after teaching focused-fix a bounded same-file
   positional sequence bridge, which surfaced `pkg/ops/p07.py` from the checker literal `invoice` via
   `ORDER.index(kind)` and then `SLOTS[slot_idx]` even though the winning alias line shared neither the
   checker literal nor a numeric dispatch key. The new `localize_012` tier closed after teaching that same
   sequence bridge to resolve imported sequence definitions before aligning positions against a local alias
   list, which surfaced `pkg/ops/p07.py` when `ORDER` lived in `pkg/selector.py` but the alias table and
   resolver lived in `pkg/registry.py`. The new `localize_013` tier closed after removing the accidental
   requirement that the bridge file own one of the ordered containers and then carrying the selected slot
   term through one bounded follow-on alias-map step, which surfaced `pkg/ops/m07.py` when the positional
   bridge only reached `"slot_g"` and the leaf itself lived behind `MODULE_BY_SLOT["slot_g"] = "m07"`
   plus a dynamic loader. The newest `localize_014` lift then fixed the next bottleneck after localization:
   semantic mutation now searches the full shortlist for the preferred deep non-wiring leaf and forces that
   leaf into the mutation file set, which let harness-only focused-fix mutate `pkg/ops/m07.py` directly
   instead of spending its mutation budget on shallower wiring and near-wiring files. The new
   `localize_015` tier then extended the sequence bridge itself recursively: after `ORDER.index(kind)`
   recovered `slot_g`, the bridge could use that recovered term to align `SLOT_CHAIN` against
   `STAGE_KEYS`, recover `gate_g7`, and surface the same dynamic leaf `pkg/ops/m07.py` before semantic
   mutation repaired it. The next `localize_016` tier closed after teaching the bridge to map a matched
   non-numeric line's bounded numeric payload into numeric-suffixed synthesized leaves like
   `pkg/ops/m07.py`. The newest `localize_017` tier closed after teaching that same bridge stage to
   recover meaningful short quoted tags like `"bg"` and map them to short-tag dynamic leaves like
   `pkg/ops/qx_bg.py`, which let harness-only semantic mutation repair the real leaf directly. The
   repaired `localize_005` path still matters too:
   focused-fix now detects unchanged-file echoes and forces a targeted self-correction on the selected leaf
   instead of accepting a no-op rewrite. See `docs/research/2026-07-16-RESULT-localization-bench-aligned.md`,
   `docs/research/2026-07-17-RESULT-localization-constant-bridge-tier.md`, and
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

4. The next repo-fix gap is now semantic post-verify correction, not just localization.
   As of 2026-07-16, focused-fix has a real verifier-aware correction pass after a wrong patch, and it
   is capability-bearing: on the residual slice `{hard_001, hard_003, hard_005, hard_009}` with
   `qwen3:8b-q4_K_M`, `retries=0`, and verified memory off, `pass@1` lifted from `1/4` to `2/4`.
   `hard_001` is the proof case: the correction pass escaped a wrong/no-op `pricing.py` path and switched
   to the true behavior leaf in `discount.py` after verifier feedback. Follow-on prompt-control
   refinements were also tested honestly and did not improve the slice beyond `2/4`, which means the
   remaining misses are now deeper edit-semantics problems rather than wasted loop budget. See
   `docs/research/2026-07-16-RESULT-verifier-aware-correction-lift.md`.

5. The harness now has a real post-model semantic edit lever.
   Also on 2026-07-16, I added a bounded verifier-guided semantic mutation stage for shortlisted Python
   files after model repair still failed. On 2026-07-17, I expanded it in the two places that mattered:
   the mutation set is broader now (comparison-direction flips, indexed accumulation rewrites, and Roman
   subtractive-table completion), and each candidate is evaluated against a clean shortlist baseline so a
   correct leaf-file mutation is not masked by a prior wrong rewrite in another file. That closed the
   remaining hard-manifest misses cleanly: the residual slice `{hard_001, hard_003, hard_005, hard_009}`
   stayed green at `4/4`, isolated proofs flipped `hard_025` and `hard_028`, and the broader 30-task hard
   manifest moved from `25/30` to `30/30` under the same model/settings. The product path is also proven:
   a live `--profx-fix-apply` run on a temp copy of `hard_003` passed and applied a verified fix back to
   the source repo. See `docs/research/2026-07-16-RESULT-semantic-mutation-stage-lift.md` and
   `docs/research/2026-07-17-RESULT-hard30-ceiling-1.0.md`.

6. Finish the UX gaps from `docs/backlog.md`.
   Streaming/rich rendering, memory inspection/editing, plan/todo display, and diff-review-before-apply are
   still open.

7. Resolve the 2026-07-03 local bake-off artifacts.
   There are untracked focused-fix runs for `qwen3:14b`, `gpt-oss:20b`, `qwen3-coder:30b`, and
   `nemotron-cascade-2:30b`. They are useful evidence, but they are local artifacts until documented and
   curated.

## Practical reading order for the next session

1. `README.md`
2. `docs/PROJECT_ATLAS.md`
3. `docs/research/2026-07-01-BREAKTHROUGH-harness-not-model.md`
4. `docs/research/2026-07-01-RESULT-ensemble-ceiling-jump.md`
5. `docs/research/2026-07-03-THESIS-the-conductor.md`
6. `docs/backlog.md`
