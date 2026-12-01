---
description: "Show where the initiative stands: the stages, the deliverables, open items and workstreams."
argument-hint: "[--initiative <slug>] [--compact] [--verbose] [--workstream <name>]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:status

Show where the initiative stands.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`.

## Usage

```
/pmm-os:status
/pmm-os:status --initiative <slug>
/pmm-os:status --compact
/pmm-os:status --verbose
/pmm-os:status --workstream "Enablement"
```

In a chat, reply `board`, `task <n>` or `docs`. "Status of Enablement" works in any chat.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--compact` | No | The short board for a phone: one line per stage, under 40 characters |
| `--verbose` | No | Every deliverable under every stage, with its status and link |
| `--workstream` | No | One workstream, by the PMM's name for it, checked against the real output |

## Output

### Standard

```
[Initiative] · Task 17 of 50 · Messaging House · Messaging Architect · question 2 of 3
Tasks: 16 approved · 1 in progress · 29 not started · Open items: 2

Open items
  OI-1 03 · [what is missing] · owner [name] · revisit by 04 (due now)
  OI-2 02 · [what is missing] · owner TBD · revisit by 07

✓ T0       Start                      6 of 6 questions
✓ T1–T4    01 Intake & Alignment      4 of 4 approved
✓ T5–T10   02 Market Intelligence     6 of 6 approved
✓ T11–T14  03 Audience & ICP          3 of 4 · 1 deferred
● T15–T19  04 Positioning & Messaging 2 of 5 · T17 Messaging House
○ T20–T23  05 Pricing & Packaging     0 of 4
○ T24–T33  06 GTM Strategy            0 of 10
○ T34–T37  07 Sales Enablement        0 of 4
○ T38–T42  08 Launch & Activation     0 of 5
○ T43–T47  09 Measure & Optimize      0 of 5
○ T48–T50  10 Learn & Refresh         0 of 3

Next: answer question 2 of 3 for the Messaging House.
```

### Compact and one workstream

Formats and rules: `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-workflow.md` → "On a Phone", and `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/multi-chat.md` → "Status Across Chats".

## What It Does

1. Reads `progress.yaml` (or the board)
2. Lists open items first, with which are due now
3. Counts each stage's deliverables from the accepted playback
4. Lists each workstream with its step, status and last update, when there is more than one
5. Recommends one next action

## Agent

Uses `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/pmm-orchestrator.md`
