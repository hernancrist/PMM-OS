---
description: "Stage 01 Intake & Alignment: business objectives, product context, stakeholder alignment."
argument-hint: "[--initiative <slug>] [--deliverable <slug>]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:intake

Run Stage 01 Intake & Alignment: business objectives, product context, stakeholder alignment.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`. **Format:** `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/docs/document-format.md`.

## Usage

```
/pmm-os:intake
/pmm-os:intake --initiative <slug>
/pmm-os:intake --deliverable initiative-brief
```

In a chat, "start intake & alignment" or "do stage 1" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `initiative-brief`, `objectives-success-criteria`, `stakeholder-map`, `context-gap-assessment` |

## Deliverables

| Deliverable | Template | Saved as |
|-------------|----------|----------|
| Initiative Brief | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/01-intake-alignment/initiative-brief.md` | `initiatives/<slug>/01-intake-alignment/initiative-brief.md` |
| Objectives & Success Criteria | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/01-intake-alignment/objectives-success-criteria.md` | `initiatives/<slug>/01-intake-alignment/objectives-success-criteria.md` |
| Stakeholder Map | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/01-intake-alignment/stakeholder-map.md` | `initiatives/<slug>/01-intake-alignment/stakeholder-map.md` |
| Context Gap Assessment | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/01-intake-alignment/context-gap-assessment.md` | `initiatives/<slug>/01-intake-alignment/context-gap-assessment.md` |

**Output:** A shared definition of the initiative that frames every downstream decision.

**Reads:** approved deliverables from Start (and the PMM's sources). **Informs:** 02, 03.

## What It Does

1. Reads `progress.yaml` and the approved deliverables this stage builds on; offers any open items due at this stage
2. Says which deliverables it will make, in order, and about how long each takes
3. For each deliverable, the agent asks its guided questions (at most 5), drafts it, then asks a second round
4. Marks every gap as a named TBD and records it in `open_items`; sources every claim or labels it an assumption
5. Shows the draft for review; on the PMM's approval, runs Governance Check, then offers `/pmm-os:publish`

After this stage, 02 Market Intelligence and 03 Audience & ICP can run in parallel.

## Agents

- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/pmm-orchestrator.md` (PMM Orchestrator): leads the stage, runs Start if it has not run, and writes the Context Gap Assessment
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/stakeholder-alignment-lead.md` (Stakeholder Alignment Lead): Objectives & Success Criteria and the Stakeholder Map
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/product-context-analyst.md` (Product Context Analyst): Initiative Brief
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/governance-check.md` (Governance Check): checks each deliverable before approval

## Approval

Each deliverable stays a Draft until the PMM approves it. Nothing is published until the PMM approves the publish plan.

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:next`: the next recommended step
