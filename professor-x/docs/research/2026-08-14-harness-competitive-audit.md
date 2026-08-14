# Harness Competitive Audit — what's actually built vs. what's still missing (2026-08-14)

The 2026-06-10 Frankenstein master plan (`2026-06-10-frankenstein-harness-master-plan.md`) cloned and
cataloged 7 real harnesses (jcode, codex, goose, aider, SWE-agent, OpenHands, cline) by the E/T/C/S/L/V
taxonomy and flagged 7 concrete gaps. That doc was never updated after the gaps got built. This audit:
(1) re-checks each gap against the current codebase, (2) folds in three harnesses discovered this week
(Hermes Agent, DeepSeek Harness v0.1, Prime Agent) that didn't exist in June, (3) gives an honest,
current "what to build next" list.

## Part 1 — the June gaps, re-checked against current code (2026-08-14)

| Gap (from June plan) | June status | ACTUAL status now | Evidence |
|---|---|---|---|
| Hash-anchored / fuzzy edits | ✗ missing | ✅ BUILT | `src/toolbridge/hashedit.rs`, `apply_patch.rs` |
| Windowed file ACI | ✗ missing | ✅ BUILT | `src/toolbridge/window.rs` |
| Loop / repeated-failure detection | ✗ missing | ✅ BUILT | `react.rs` `consecutive_duplicates` — escalates temperature, forces a different action |
| Context compaction | ✗ missing | ✅ BUILT | `react.rs` `<compaction older_steps recent_full>`, tested |
| Checkpoints / shadow-git undo | ✗ missing | ✅ BUILT | `git.undo` in `executor.rs`, restores a pre-edit checkpoint |
| Judge-gated trajectory collection | ◐ partial | ✅ BUILT | `collect_trajectory` explicitly NOT called on agent-finish — only after HIRO/judge verification |
| Skills-as-context injection | ◐ partial | ✅ BUILT | `skill_loader.rs`; plus this week's generalized `HarnessComponent::SkillDefinition` CRUD store |
| Plan/Act hard enforcement | ◐ partial | ◐ STILL PARTIAL | `scratchpad.write`/`plan.write` exists as self-managed working memory, but nothing blocks edits before a plan exists — still advisory, not enforced |
| CodeAct (code-as-action) | ✗ missing | ✗ STILL MISSING | Deliberate — contradicts our own "minimal beats complex ReAct" finding; treat as an ablation, not an assumed win (also what Prime Agent's execution model is betting on — worth testing together) |
| Tool minimalism | ✗ missing (~16 tools) | ✗ WORSE (~25-33 tools now) | `registry.rs`; tools have only been added, never pruned or dynamically surfaced |

**Headline: 7 of the original 10 gaps are already closed.** The two genuinely still-open items from June
are Plan/Act enforcement and tool minimalism/dynamic surfacing. CodeAct is open by choice, not oversight.

## Part 2 — three harnesses added to the catalog this week

| Harness | Why it's good | Concrete feature(s) to add to Professor X |
|---|---|---|
| **Hermes Agent** (Nous Research, MIT, 230.6k★) | Autonomously mines a reusable skill from ANY successful task, not just one tuned procedure; skills self-patch mid-run; typed subagent result exchange; cache-bounded 3-layer memory | **Generalized skill-mining** — the gap we're building next (see below). Also worth a smaller follow-up: typed (not text-summary) subagent handoff for `agent.delegate`. |
| **DeepSeek Harness v0.1** (DeepSeek, MIT, released 2026-08-13) | "Everything is a plugin" (Cordis): model/tools/sandbox/orchestration/UI all swappable via config, no source changes; one append-only event log backs resume/fork/replay | Architecturally interesting, not a quick add — a from-scratch service-tree refactor. File as long-term direction. The "fork a session from any point" UX is a smaller, cheaper idea worth lifting on top of our existing `EventStore` (we already have the append-only substrate). |
| **Prime Agent** (Prime Intellect, MIT, released 2026-08-05) | Self-modifying "Continual Harness" (CRUD skills/memories/prompts, immutable core, rollback-by-id); persistent-IPython-kernel/CodeAct execution model | CRUD+rollback pattern already actioned → `src/evolved/harness_state.rs` (2026-08-07). The CodeAct execution model is NOT actioned — real ablation candidate, pairs with the CodeAct gap above. |

## Part 3 — what to actually build next (priority order)

1. **Generalized skill-mining** (Hermes-inspired, extends Lever 3 / `harness_state.rs`) — building now, see implementation plan below.
2. **Plan/Act hard enforcement** — smallest of the two remaining June gaps; promote `scratchpad.write`/ToT into a real read-only planning phase that structurally blocks `fs.write`/`patch.apply`/`fs.hash_edit` until a plan exists for multi-step tasks.
3. **Tool minimalism + dynamic surfacing** — audit the ~25-33 registered tools against actual usage frequency in trajectories; gate rarely-used ones behind a `tool_search`-style discovery step instead of exposing all of them by default (mirrors codex's `tool_search.rs`, and directly answers the Vercel "-80% tools beat a model upgrade" finding this project has known about since June and never acted on).
4. **CodeAct vs. ReAct ablation** — a real, cheap A/B on repo-fix bench, informed by both Prime Agent's bet and our own contrary "minimal beats complex" finding. Do not commit to a rewrite without measuring first.
5. **Session fork/replay UX** — cheap, since the `EventStore` substrate already exists; lower priority than 1-4.

Note: items 2-5 are scoped but NOT started. Only item 1 is being built this session per explicit direction.
