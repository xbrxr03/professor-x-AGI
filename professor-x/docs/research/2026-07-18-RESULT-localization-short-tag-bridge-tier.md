# Result — Localization Manifest Extends Through Short Synthesized Tag Bridges (2026-07-18)

## Question

After `localize_016`, can focused-fix still recover the right leaf when the final dynamic module name is
not exposed by a long literal or numeric suffix, but only by a meaningful 1-2 character synthesized tag?

## Why this mattered

Before this change, the bounded bridge stack could already recover:

1. Long literal and alias-table terms.
2. Numeric payloads that directly or indirectly surfaced numeric-suffixed dynamic leaves like `m07.py`.
3. Recursive sequence and alias chains whose winning lines still exposed bridge tokens of length at least 3
   or explicit numeric evidence.

It still had a blind spot: short quoted tags like `"bg"` were below the general term-extraction threshold,
so the localized shortlist stopped at the structural chain and never reached the real leaf file
`pkg/ops/qx_bg.py`.

## New committed tier

`localize_017` was added to `scripts/benchmarks/repo_fix/tasks_localization.json`.

Its structure is:

1. `check.py` calls `run_case("invoice", 2, 3)`.
2. Ordered selectors recover the right slot and then the right family.
3. `pkg/tags.py` maps `family_blue -> "bg"`.
4. `pkg/dispatch.py` synthesizes `module_name = f"qx_{module_tag}"`.
5. The real bug lives in `pkg/ops/qx_bg.py`, while sibling `qx_*` files are distractors with different
   behaviors.

## Pre-patch red proof

On Saturday, July 18, 2026, the isolated harness-only run failed:

- Artifact: `artifacts/repo-fix/2026-07-18/repo-fix-164415-24d468d8.json`
- Result: `pass@1 = 0.000 (0/1)`

The shortlist stopped at:

- `pkg/entry.py`
- `pkg/registry.py`
- `pkg/service.py`
- `pkg/router.py`
- `pkg/selector.py`
- `pkg/slots.py`
- `pkg/catalog.py`
- `pkg/dispatch.py`

`pkg/ops/qx_bg.py` was absent, so no semantic mutation reached the real buggy leaf.

## Patch

Focused-fix now does two bounded things:

1. It extracts compact quoted literals of length 1-2 when they contain alphabetic content.
2. On lines already matched by non-numeric bridge evidence, it resolves those compact tokens against
   suffixed file stems such as `qx_bg.py`.

This is intentionally narrower than general short-token seeding. It does not globally flood the localizer
with one- and two-character noise.

## Post-patch proof

The isolated harness-only rerun succeeded:

- Artifact: `artifacts/repo-fix/2026-07-18/repo-fix-164618-7920d84a.json`
- Result: `pass@1 = 1.000 (1/1)`

Key evidence from that artifact:

1. `localized_files` now includes `pkg/ops/qx_bg.py`.
2. `focused_attempts = [primary-error, semantic-mutation]`.
3. The winning mutation is `pkg/ops/qx_bg.py :: arith-minus-to-plus line 2`.

## Full committed manifests

Harness-only committed localization manifest:

- Artifact: `artifacts/repo-fix/2026-07-18/repo-fix-164820-caf9b717.json`
- Result: `pass@1 = 1.000 (17/17)`
- Model: `definitely-not-a-real-model`

Model-backed committed localization manifest:

- Artifact: `artifacts/repo-fix/2026-07-18/repo-fix-165004-65d823aa.json`
- Result: `pass@1 = 1.000 (17/17)`
- Model: `qwen3:8b-q4_K_M`

## Interpretation

This extends the focused localizer past the numeric-suffix tier from `localize_016`.

The new capability is:

1. Recover short synthesized bridge tokens that are semantically meaningful but too short for the general
   focus-term extractor.
2. Map those tokens into the right dynamic leaf when the leaf stem encodes the tag structurally.

That is enough to close `localize_017` without regressing the earlier manifest tiers.

## Next honest gap

The next meaningful miss should not be another simple short-tag variant.

The next tier should force a case where:

1. The true leaf is not recoverable from explicit matched-line terms.
2. No numeric suffix or short stem token directly names the leaf.
3. The harness has to rely on weaker structural/data-flow evidence, or move into less template-aligned
   larger repos.
