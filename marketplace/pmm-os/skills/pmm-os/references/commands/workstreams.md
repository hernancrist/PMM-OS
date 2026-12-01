---
description: "List the initiative's workstreams with owner, stage, status and next step, or split the work into named workstreams across chats or people."
argument-hint: "[--initiative <slug>] [--split] [--workstream <name>]"
---
# /pmm-os:workstreams

Show the workstreams, the status of one, or split the work into named workstreams.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

## Usage

```
/pmm-os:workstreams
/pmm-os:workstreams --workstream "Enablement"
/pmm-os:workstreams --split
```

In a chat, "status of Enablement" or "split this into two chats" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--workstream` | No | One workstream, by its name |
| `--split` | No | Propose a split into named workstreams |

## What It Does

1. Lists each workstream: name, owner, stages, status, last update, next step
2. For one workstream, answers in the fixed short status shape, checked against the real output
3. With `--split`, asks the Workstream Coordinator's questions, writes each handover on the board and gives the one prompt that starts each new chat

## Rules

1. Two chats never write the same deliverable.
2. Each chat reads the board first and writes only its own part.

## Agent

- `references/agents/workstream-coordinator.md`: workstreams and handovers

Skill reference: `references/playbooks/multi-chat.md` and `references/playbooks/session-handover.md`.

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands
