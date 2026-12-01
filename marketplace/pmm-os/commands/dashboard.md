---
description: "Build or refresh the live performance dashboard from the approved Performance Dashboard Spec and KPI Framework, with real data only."
argument-hint: "[--initiative <slug>] [--refresh]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:dashboard

Build the live performance dashboard as a Claude page, or refresh it with new data. Every metric without data shows an honest empty state.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`.

## Usage

```
/pmm-os:dashboard
/pmm-os:dashboard --refresh
```

In a chat, "build the dashboard" or "refresh the numbers" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--refresh` | No | Read the latest data into the existing dashboard |

## What It Does

1. Reads the approved Performance Dashboard Spec and KPI Framework, and the Campaign Tracker when the spec includes campaigns
2. Asks the Dashboard Builder's guided questions: data source, refresh, who sees it
3. Builds the dashboard as a Claude page (artifact); in Claude Code and Cursor, an HTML file in `initiatives/<slug>/09-measure-optimize/`
4. Shows each metric's source and date; a metric without data keeps its place with a note saying why

## Rules

1. No sample, demo or estimated numbers, ever.
2. The dashboard is shared only after the PMM approves it.

## Agents

- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/dashboard-builder.md`: the live dashboard
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/performance-analyst.md`: the Performance Dashboard Spec and KPI Framework it follows

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands
