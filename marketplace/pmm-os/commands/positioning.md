---
description: "Stage 04 Positioning & Messaging: differentiation, value propositions, messaging architecture."
argument-hint: "[--initiative <slug>] [--deliverable <slug>]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:positioning

Run Stage 04 Positioning & Messaging: differentiation, value propositions, messaging architecture.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`. **Format:** `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/docs/document-format.md`.

## Usage

```
/pmm-os:positioning
/pmm-os:positioning --initiative <slug>
/pmm-os:positioning --deliverable positioning-statement
```

In a chat, "start positioning & messaging" or "do stage 4" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `positioning-statement`, `value-proposition-framework`, `messaging-house`, `differentiation-matrix`, `audience-specific-narratives` |

## Deliverables

| Deliverable | Template | Saved as |
|-------------|----------|----------|
| Positioning Statement | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/04-positioning-messaging/positioning-statement.md` | `initiatives/<slug>/04-positioning-messaging/positioning-statement.md` |
| Value Proposition Framework | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/04-positioning-messaging/value-proposition-framework.md` | `initiatives/<slug>/04-positioning-messaging/value-proposition-framework.md` |
| Messaging House | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/04-positioning-messaging/messaging-house.md` | `initiatives/<slug>/04-positioning-messaging/messaging-house.md` |
| Differentiation Matrix | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/04-positioning-messaging/differentiation-matrix.md` | `initiatives/<slug>/04-positioning-messaging/differentiation-matrix.md` |
| Audience-Specific Narratives | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/04-positioning-messaging/audience-specific-narratives.md` | `initiatives/<slug>/04-positioning-messaging/audience-specific-narratives.md` |

**Output:** A consistent market narrative that powers GTM planning, sales enablement, and launch communications.

**Reads:** approved deliverables from 02, 03. **Informs:** 05, 06.

## What It Does

1. Reads `progress.yaml` and the approved deliverables this stage builds on; offers any open items due at this stage
2. Says which deliverables it will make, in order, and about how long each takes
3. For each deliverable, the agent asks its guided questions (at most 5), drafts it, then asks a second round
4. Marks every gap as a named TBD and records it in `open_items`; sources every claim or labels it an assumption
5. Shows the draft for review; on the PMM's approval, runs Governance Check, then offers `/pmm-os:publish`

The Messaging House is offered as a page (artifact) as well as a document.

## Agents

- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/positioning-strategist.md` (Positioning Strategist): Positioning Statement, Value Proposition Framework and Differentiation Matrix
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/messaging-architect.md` (Messaging Architect): Messaging House and Audience-Specific Narratives; contributes message language to the Value Proposition Framework
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/competitive-intelligence-analyst.md` (Competitive Intelligence Analyst): contributes competitor evidence to the Positioning Statement, Differentiation Matrix, Messaging House and Audience-Specific Narratives
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/customer-insights-agent.md` (Customer Insights Agent): contributes customer proof and language to the Positioning Statement, Value Proposition Framework, Messaging House and Audience-Specific Narratives
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/governance-check.md` (Governance Check): checks each deliverable before approval

## Approval

Each deliverable stays a Draft until the PMM approves it. Nothing is published until the PMM approves the publish plan.

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:next`: the next recommended step
