---
description: "Write a short status update for leadership or stakeholders from the PMM OS Board: status, approvals, decisions needed, top risks. Not launch comms."
argument-hint: "[--initiative <slug>] [--audience leadership|team|<name>] [--format message|doc|email]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:update

Write a short stakeholder update from the board, ready for the PMM to send.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`.

## Usage

```
/pmm-os:update
/pmm-os:update --audience leadership --format email
```

In a chat, "write a status update for my VP" or "weekly update" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--audience` | No | `leadership` (default), `team`, or a stakeholder's name |
| `--format` | No | `message` to paste (default), `doc`, `email` draft |

## What It Does

1. Reads the board: status, approvals since the last update, decisions needed, risks, the next milestone
2. Asks the Stakeholder Update Writer's questions that progress does not answer: audience, format, period
3. Writes the update and shows it to the PMM

## Rules

1. Every count comes from the board. Drafts are called drafts.
2. The PMM sends the update; PMM OS never does.

## Agent

- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/stakeholder-update-writer.md`: the update

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands
