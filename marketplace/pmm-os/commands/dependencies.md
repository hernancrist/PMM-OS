---
description: "Show and update what the initiative needs from other teams (Product, Sales, Customer Success, Legal): what, from whom, by when, and what it blocks."
argument-hint: "[--initiative <slug>] [--blocking]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:dependencies

Show the cross-team dependencies, blocking ones first, and draft the asks to send.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`.

## Usage

```
/pmm-os:dependencies
/pmm-os:dependencies --blocking
```

In a chat, "what are we waiting on?" or "what do we need from legal?" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--blocking` | No | Only dependencies that block the next stage |

## What It Does

1. Reads the dependency list from progress (or the board)
2. Lists each with team, owner, needed by, what it blocks and status
3. Drafts a short ask for each blocking item, for the PMM to send

## Rules

1. PMM OS never contacts other teams. The PMM sends every ask.
2. A dependency is marked met only when the PMM confirms it.

## Agent

- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/dependency-tracker.md`: the dependency list

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands
