---
description: "Stage 09 Measure & Optimize: adoption, pipeline influence, conversion, performance insights."
argument-hint: "[--initiative <slug>] [--deliverable <slug>]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:measure

Run Stage 09 Measure & Optimize: adoption, pipeline influence, conversion, performance insights.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`. **Format:** `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/docs/document-format.md`.

## Usage

```
/pmm-os:measure
/pmm-os:measure --initiative <slug>
/pmm-os:measure --deliverable kpi-framework
```

In a chat, "start measure & optimize" or "do stage 9" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `kpi-framework`, `performance-dashboard-spec`, `experiment-plan`, `campaign-tracker`, `results-readout` |

## Deliverables

| Deliverable | Template | Saved as |
|-------------|----------|----------|
| KPI Framework | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/09-measure-optimize/kpi-framework.md` | `initiatives/<slug>/09-measure-optimize/kpi-framework.md` |
| Performance Dashboard Spec | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/09-measure-optimize/performance-dashboard-spec.md` | `initiatives/<slug>/09-measure-optimize/performance-dashboard-spec.md` |
| Experiment Plan | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/09-measure-optimize/experiment-plan.md` | `initiatives/<slug>/09-measure-optimize/experiment-plan.md` |
| Campaign Tracker | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/09-measure-optimize/campaign-tracker.md` | `initiatives/<slug>/09-measure-optimize/campaign-tracker.md` |
| Results Readout | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/09-measure-optimize/results-readout.md` | `initiatives/<slug>/09-measure-optimize/results-readout.md` |

**Output:** Evidence of what is working, feeding the learning loop.

**Reads:** approved deliverables from 07, 08. **Informs:** 10.

## What It Does

1. Reads `progress.yaml` and the approved deliverables this stage builds on; offers any open items due at this stage
2. Says which deliverables it will make, in order, and about how long each takes
3. For each deliverable, the agent asks its guided questions (at most 5), drafts it, then asks a second round
4. Marks every gap as a named TBD and records it in `open_items`; sources every claim or labels it an assumption
5. Shows the draft for review; on the PMM's approval, runs Governance Check, then offers `/pmm-os:publish`

Baselines, targets and results come only from data the PMM provides or a named source. Missing numbers are named TBDs.

## Agents

- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/performance-analyst.md` (Performance Analyst): KPI Framework, Performance Dashboard Spec and Results Readout
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/experimentation-lead.md` (Experimentation Lead): Experiment Plan
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/campaign-tracker.md` (Campaign Tracker): the live Campaign Tracker (also `/pmm-os:campaigns`)
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/adoption-insights-agent.md` (Adoption Insights Agent): contributes adoption insight to the KPI Framework, Performance Dashboard Spec and Results Readout
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/governance-check.md` (Governance Check): checks each deliverable before approval

## Approval

Each deliverable stays a Draft until the PMM approves it. Nothing is published until the PMM approves the publish plan.

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:next`: the next recommended step
