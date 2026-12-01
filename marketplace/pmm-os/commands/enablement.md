---
description: "Stage 07 Sales Enablement: battlecards, pitch narratives, objection handling, commercial assets."
argument-hint: "[--initiative <slug>] [--deliverable <slug>]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:enablement

Run Stage 07 Sales Enablement: battlecards, pitch narratives, objection handling, commercial assets.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`. **Format:** `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/docs/document-format.md`.

## Usage

```
/pmm-os:enablement
/pmm-os:enablement --initiative <slug>
/pmm-os:enablement --deliverable competitive-battlecards
```

In a chat, "start sales enablement" or "do stage 7" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `competitive-battlecards`, `pitch-narrative`, `objection-handling-guide`, `discovery-questions` |

## Deliverables

| Deliverable | Template | Saved as |
|-------------|----------|----------|
| Competitive Battlecards | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/07-sales-enablement/competitive-battlecards.md` | `initiatives/<slug>/07-sales-enablement/competitive-battlecards.md` |
| Pitch Narrative | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/07-sales-enablement/pitch-narrative.md` | `initiatives/<slug>/07-sales-enablement/pitch-narrative.md` |
| Objection Handling Guide | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/07-sales-enablement/objection-handling-guide.md` | `initiatives/<slug>/07-sales-enablement/objection-handling-guide.md` |
| Discovery Questions | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/07-sales-enablement/discovery-questions.md` | `initiatives/<slug>/07-sales-enablement/discovery-questions.md` |

**Output:** Field-ready materials that carry the narrative into customer conversations.

**Reads:** approved deliverables from 04 (approved positioning and messaging), 05, 06. **Informs:** 08, 09.

## What It Does

1. Reads `progress.yaml` and the approved deliverables this stage builds on; offers any open items due at this stage
2. Says which deliverables it will make, in order, and about how long each takes
3. For each deliverable, the agent asks its guided questions (at most 5), drafts it, then asks a second round
4. Marks every gap as a named TBD and records it in `open_items`; sources every claim or labels it an assumption
5. Shows the draft for review; on the PMM's approval, runs Governance Check, then offers `/pmm-os:publish`

Competitive Battlecards are offered as a page (artifact) as well as a document. Can run in parallel with 08 preparation once 06 is done.

## Agents

- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/sales-enablement-agent.md` (Sales Enablement Agent): leads the stage; Objection Handling Guide and Discovery Questions
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/battlecard-writer.md` (Battlecard Writer): Competitive Battlecards
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/pitch-narrative-designer.md` (Pitch Narrative Designer): Pitch Narrative; the Presentation Designer turns it into the deck (`/pmm-os:deck`)
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/governance-check.md` (Governance Check): checks each deliverable before approval

## Approval

Each deliverable stays a Draft until the PMM approves it. Nothing is published until the PMM approves the publish plan.

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:next`: the next recommended step
