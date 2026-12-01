---
description: "Show and update the live Campaign Tracker: every campaign of every type with its status, owner, dates, budget and results from real data."
argument-hint: "[--initiative <slug>] [--type <type>] [--update]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:campaigns

Show the Campaign Tracker, or update it with new results. It covers every campaign type: email, paid, social, video, content, events, webinars, ABM, PR and partner.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`.

## Usage

```
/pmm-os:campaigns
/pmm-os:campaigns --type webinar
/pmm-os:campaigns --update
```

In a chat, "how are the campaigns doing?" or "update the tracker" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--type` | No | One campaign type only: `email`, `paid`, `social`, `video`, `content`, `event`, `webinar`, `abm`, `pr`, `partner` |
| `--update` | No | Read new results from connected tools or the exports you share |

## What It Does

1. In Claude, opens the tracker page (a live page with a shared database), or creates it on first use from `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/09-measure-optimize/campaign-tracker.md`
2. Elsewhere, shows the tracker from `initiatives/<slug>/09-measure-optimize/campaign-tracker.md`
3. With `--update`, reads results with their source and date; a campaign without data shows "Not measured" and why
4. Lists the decisions campaigns need, each with an owner

## Rules

1. Every result names its data source and the date read. No estimates.
2. Pausing, extending or moving budget is the PMM's and the budget owner's decision.

## Agents

- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/campaign-tracker.md`: the Campaign Tracker
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/campaign-manager.md`: campaign rows and decisions

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands
