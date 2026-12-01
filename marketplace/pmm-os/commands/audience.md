---
description: "Stage 03 Audience & ICP: segmentation, personas, buying committees, buyer journeys."
argument-hint: "[--initiative <slug>] [--deliverable <slug>]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:audience

Run Stage 03 Audience & ICP: segmentation, personas, buying committees, buyer journeys.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`. **Format:** `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/docs/document-format.md`.

## Usage

```
/pmm-os:audience
/pmm-os:audience --initiative <slug>
/pmm-os:audience --deliverable icp-definition
```

In a chat, "start audience & icp" or "do stage 3" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `icp-definition`, `persona-profiles`, `buying-committee-map`, `buyer-journey` |

## Deliverables

| Deliverable | Template | Saved as |
|-------------|----------|----------|
| ICP Definition | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/03-audience-icp/icp-definition.md` | `initiatives/<slug>/03-audience-icp/icp-definition.md` |
| Persona Profiles | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/03-audience-icp/persona-profiles.md` | `initiatives/<slug>/03-audience-icp/persona-profiles.md` |
| Buying Committee Map | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/03-audience-icp/buying-committee-map.md` | `initiatives/<slug>/03-audience-icp/buying-committee-map.md` |
| Buyer Journey | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/03-audience-icp/buyer-journey.md` | `initiatives/<slug>/03-audience-icp/buyer-journey.md` |

**Output:** A clear target audience that shapes value propositions and messaging.

**Reads:** approved deliverables from 01, 02. **Informs:** 04, 05.

## What It Does

1. Reads `progress.yaml` and the approved deliverables this stage builds on; offers any open items due at this stage
2. Says which deliverables it will make, in order, and about how long each takes
3. For each deliverable, the agent asks its guided questions (at most 5), drafts it, then asks a second round
4. Marks every gap as a named TBD and records it in `open_items`; sources every claim or labels it an assumption
5. Shows the draft for review; on the PMM's approval, runs Governance Check, then offers `/pmm-os:publish`

Can run in parallel with 02 Market Intelligence once 01 is done. It reads 02's deliverables when they are approved.

## Agents

- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/icp-strategist.md` (ICP Strategist): ICP Definition and Buying Committee Map, and flags missing ICP and competitive information
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/persona-researcher.md` (Persona Researcher): Persona Profiles; contributes the persona view to the Buying Committee Map
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/buyer-journey-designer.md` (Buyer Journey Designer): Buyer Journey
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/governance-check.md` (Governance Check): checks each deliverable before approval

## Approval

Each deliverable stays a Draft until the PMM approves it. Nothing is published until the PMM approves the publish plan.

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:next`: the next recommended step
