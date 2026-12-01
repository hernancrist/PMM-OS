---
description: "Stage 02 Market Intelligence: competitive research, market trends, customer insights."
argument-hint: "[--initiative <slug>] [--deliverable <slug>]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:intelligence

Run Stage 02 Market Intelligence: competitive research, market trends, customer insights.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`. **Format:** `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/docs/document-format.md`.

## Usage

```
/pmm-os:intelligence
/pmm-os:intelligence --initiative <slug>
/pmm-os:intelligence --deliverable market-landscape
```

In a chat, "start market intelligence" or "do stage 2" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `market-landscape`, `competitor-profiles`, `discovery-plan`, `interview-guide`, `customer-insight-synthesis`, `trend-brief` |

## Deliverables

| Deliverable | Template | Saved as |
|-------------|----------|----------|
| Market Landscape | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/02-market-intelligence/market-landscape.md` | `initiatives/<slug>/02-market-intelligence/market-landscape.md` |
| Competitor Profiles | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/02-market-intelligence/competitor-profiles.md` | `initiatives/<slug>/02-market-intelligence/competitor-profiles.md` |
| Discovery Plan | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/02-market-intelligence/discovery-plan.md` | `initiatives/<slug>/02-market-intelligence/discovery-plan.md` |
| Interview Guide | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/02-market-intelligence/interview-guide.md` | `initiatives/<slug>/02-market-intelligence/interview-guide.md` |
| Customer Insight Synthesis | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/02-market-intelligence/customer-insight-synthesis.md` | `initiatives/<slug>/02-market-intelligence/customer-insight-synthesis.md` |
| Trend Brief | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/02-market-intelligence/trend-brief.md` | `initiatives/<slug>/02-market-intelligence/trend-brief.md` |

**Output:** Structured evidence that informs audience definition and positioning.

**Reads:** approved deliverables from 01. **Informs:** 03, 04.

## What It Does

1. Reads `progress.yaml` and the approved deliverables this stage builds on; offers any open items due at this stage
2. Says which deliverables it will make, in order, and about how long each takes
3. For each deliverable, the agent asks its guided questions (at most 5), drafts it, then asks a second round
4. Marks every gap as a named TBD and records it in `open_items`; sources every claim or labels it an assumption
5. Shows the draft for review; on the PMM's approval, runs Governance Check, then offers `/pmm-os:publish`

Can run in parallel with 03 Audience & ICP once 01 is done.

## Agents

- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/market-research-analyst.md` (Market Research Analyst): Market Landscape and Trend Brief
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/competitive-intelligence-analyst.md` (Competitive Intelligence Analyst): the competitive analysis and the Competitor Profiles
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/discovery-researcher.md` (Discovery Researcher): Discovery Plan and Interview Guide (also `/pmm-os:discovery`)
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/customer-insights-agent.md` (Customer Insights Agent): Customer Insight Synthesis
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/governance-check.md` (Governance Check): checks each deliverable before approval

## Approval

Each deliverable stays a Draft until the PMM approves it. Nothing is published until the PMM approves the publish plan.

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:next`: the next recommended step
