---
description: "Show the PMM OS Board, or open the live board page in Claude."
argument-hint: "[--initiative <slug>] [--compact]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:board

Show the PMM OS Board: Start and the 10 stages, each with its status and numbers, open items, workstreams, and connectors.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`.

## Usage

```
/pmm-os:board
/pmm-os:board --initiative <slug>
/pmm-os:board --compact
```

In a chat, reply `board`.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--compact` | No | The short board for a phone |

## Where the Board Lives

| Platform | The board |
|----------|-----------|
| Claude (web, desktop, mobile) | A live page built from `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/assets/pmm-os-board.txt` that Claude keeps up to date. It has Stages, Documents, Workstreams and Connected views |
| Claude Code, Cursor | Text, from `initiatives/<slug>/progress.yaml` |
| ChatGPT | Text, from the conversation |

## What It Does

1. In Claude: opens the board page, or creates it on the first use, and updates it from the current state
2. Elsewhere: prints the board (`${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-workflow.md` → "The Status Board")
3. Ends with the open question, if one is waiting, and its quick replies

## Rules

1. The numbers come from `progress.yaml` or the board, never from memory.
2. Each chat writes only its own workstream's part of the board (`${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/multi-chat.md`).
3. Never say the board is updated unless the write succeeded.

## Agent

Uses `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/board-keeper.md`, with `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/pmm-orchestrator.md` for the next step
