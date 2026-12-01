---
description: "Write the handover for the next session or workstream: where it stands, what is verified, open items, one next action."
argument-hint: "[--initiative <slug>] [--workstream <name>]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:handover

Write the handover the next session or workstream starts from.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`.

## Usage

```
/pmm-os:handover
/pmm-os:handover --initiative <slug>
/pmm-os:handover --workstream "Enablement"
```

In a chat, "hand this over" or "I'm stopping for today" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--workstream` | No | The workstream to hand over, by its name or id |

## With a Board (Claude)

1. Writes `handover/<workstream id>`: the goal, the stages and deliverables it owns, the inputs, the rules, the steps left, the decisions made, how to report.
2. Writes `workstreams/<id>`, so the board shows the row.
3. Gives the PMM the board link and the one prompt that starts the workstream, once, in one block.
4. Makes a file only when the next chat cannot read the board.

## Without a Board (Claude Code, Cursor, ChatGPT)

1. Checks the deliverables, approvals and links against `progress.yaml`
2. Writes `initiatives/<slug>/HANDOVER.md`: objective, where it stands, what was verified, left to do, open decisions, open items, where things are, next action
3. Ends with the resume line: "Read `initiatives/<slug>/HANDOVER.md` and start from its next action."

In ChatGPT, the handover is given as text to paste into the next chat.

## Agent

Uses `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/workstream-coordinator.md`

## Skill Reference

`${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/session-handover.md` and `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/multi-chat.md`
