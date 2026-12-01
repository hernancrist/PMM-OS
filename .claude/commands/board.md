---
description: "Show the PMM OS Board, or open the live board page in Claude."
argument-hint: "[--initiative <slug>] [--compact]"
---
# /pmm-os:board

Show the PMM OS Board: Start and the 10 stages, each with its status and numbers, open items, workstreams, and connectors.

**Output Style:** Follow `.claude/skills/clear-output.md`.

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
| Claude (web, desktop, mobile) | A live page built from `artifact/pmm-os-board.html` that Claude keeps up to date. It has Stages, Documents, Workstreams and Connected views |
| Claude Code, Cursor | Text, from `initiatives/<slug>/progress.yaml` |
| ChatGPT | Text, from the conversation |

## What It Does

1. In Claude: opens the board page, or creates it on the first use, and updates it from the current state
2. Elsewhere: prints the board (`.claude/skills/guided-workflow.md` → "The Status Board")
3. Ends with the open question, if one is waiting, and its quick replies

## Rules

1. The numbers come from `progress.yaml` or the board, never from memory.
2. Each chat writes only its own workstream's part of the board (`.claude/skills/multi-chat.md`).
3. Never say the board is updated unless the write succeeded.

## Agent

Uses `.claude/agents/board-keeper.md`, with `.claude/agents/pmm-orchestrator.md` for the next step
