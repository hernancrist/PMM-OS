---
description: "Stage 05 Pricing & Packaging: value-based pricing, offers, packaging strategy."
argument-hint: "[--initiative <slug>] [--deliverable <slug>]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:pricing

Run Stage 05 Pricing & Packaging: value-based pricing, offers, packaging strategy.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`. **Format:** `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/docs/document-format.md`.

## Usage

```
/pmm-os:pricing
/pmm-os:pricing --initiative <slug>
/pmm-os:pricing --deliverable value-metric-analysis
```

In a chat, "start pricing & packaging" or "do stage 5" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `value-metric-analysis`, `packaging-options`, `pricing-rationale`, `offer-architecture` |

## Deliverables

| Deliverable | Template | Saved as |
|-------------|----------|----------|
| Value Metric Analysis | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/05-pricing-packaging/value-metric-analysis.md` | `initiatives/<slug>/05-pricing-packaging/value-metric-analysis.md` |
| Packaging Options | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/05-pricing-packaging/packaging-options.md` | `initiatives/<slug>/05-pricing-packaging/packaging-options.md` |
| Pricing Rationale | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/05-pricing-packaging/pricing-rationale.md` | `initiatives/<slug>/05-pricing-packaging/pricing-rationale.md` |
| Offer Architecture | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/05-pricing-packaging/offer-architecture.md` | `initiatives/<slug>/05-pricing-packaging/offer-architecture.md` |

**Output:** Commercial structure aligned to customer value, ready for GTM planning.

**Reads:** approved deliverables from 03, 04. **Informs:** 06, 07.

## What It Does

1. Reads `progress.yaml` and the approved deliverables this stage builds on; offers any open items due at this stage
2. Says which deliverables it will make, in order, and about how long each takes
3. For each deliverable, the agent asks its guided questions (at most 5), drafts it, then asks a second round
4. Marks every gap as a named TBD and records it in `open_items`; sources every claim or labels it an assumption
5. Shows the draft for review; on the PMM's approval, runs Governance Check, then offers `/pmm-os:publish`

No price, discount or revenue figure is written unless the PMM provides it or a named source states it.

## Agents

- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/pricing-strategist.md` (Pricing Strategist): Pricing Rationale and Offer Architecture
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/packaging-analyst.md` (Packaging Analyst): Packaging Options; contributes tiers and add-ons to the Offer Architecture
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/value-modeling-agent.md` (Value Modeling Agent): Value Metric Analysis
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/governance-check.md` (Governance Check): checks each deliverable before approval

## Approval

Each deliverable stays a Draft until the PMM approves it. Nothing is published until the PMM approves the publish plan.

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:next`: the next recommended step
