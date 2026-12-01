---
description: "Do the next recommended step in guided mode."
argument-hint: "[--initiative <slug>]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:next

Do the next recommended step in guided mode.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`.

## Usage

```
/pmm-os:next
/pmm-os:next --initiative <slug>
```

In a chat, reply `next`.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |

## What It Does

1. Reads `progress.yaml` (or the board) for the current stage and deliverable
2. Says how many open items exist; offers to resolve any due at this stage first (the PMM can decline)
3. Picks the next action (below) and runs it through the right agent
4. Updates progress and shows the result, with the board's two-line header

## Decision Logic

```
If Start is not done:
  → Run the next Start step

If open items have revisit_by == current stage:
  → Offer to resolve them first (PMM may decline)

If the PMM says they don't have the information:
  → Defer it (missing, owner, revisit_by), add an open item, move on

If a message opens with "Continue the PMM OS workstream":
  → Read the board, do the next step in the handover, write back, report

If the current deliverable is in progress:
  → Continue it (next guided question, or the draft)

If the current deliverable is in review:
  → Ask the PMM to approve or request changes; on approve, run Governance Check

If the current stage has deliverables not started:
  → Start the next one in order

If every deliverable in the stage is settled:
  → Check exit criteria; advance to the next stage on the path

If the next stages can run in parallel (02 + 03, or 07 + 08) and the PMM has not been asked:
  → Offer once to split them into named workstreams

If entering 08 with open items:
  → For each: resolve now, or carry forward as an accepted risk

If approved deliverables are not yet published:
  → Offer /pmm-os:publish

If 10 is complete:
  → Offer to start the next cycle at 01, with 10's learnings as context
```

## Agent

Uses `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/pmm-orchestrator.md`, which activates the agent for the step.
