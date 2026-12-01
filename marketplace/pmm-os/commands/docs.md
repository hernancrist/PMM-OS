---
description: "List every document in the initiative, under its stage, with its status and link."
argument-hint: "[--initiative <slug>] [--stage <nn>]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:docs

List every document in the initiative, under its stage, with its status and link.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`.

## Usage

```
/pmm-os:docs
/pmm-os:docs --initiative <slug>
/pmm-os:docs --stage 04
```

In a chat, reply `docs`, or `stage <nn>` for one stage.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--stage` | No | One stage only, by number |

## Output

```
docs · [Initiative]

01 Intake & Alignment
✓ Initiative Brief · published · [link]
✓ Stakeholder Map · approved · [file]

04 Positioning & Messaging
✓ Positioning Statement · approved · [file]
● Messaging House · in review · [link]
○ Value Proposition Framework
```

Marks: ✓ approved or published · ● in progress or in review · ○ not started · – skipped · deferred items show the word "deferred".

## What It Does

1. Reads the deliverables from `progress.yaml` (or the board)
2. Lists them in stage order, one per line, with status and link or file name
3. Leaves out stages not on the initiative's path

## Agent

Uses `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/doc-librarian.md`
