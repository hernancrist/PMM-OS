---
description: "Stage 10 Learn & Refresh: market feedback, lessons learned, continuous improvement."
argument-hint: "[--initiative <slug>] [--deliverable <slug>]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:learn

Run Stage 10 Learn & Refresh: market feedback, lessons learned, continuous improvement.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`. **Format:** `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/docs/document-format.md`.

## Usage

```
/pmm-os:learn
/pmm-os:learn --initiative <slug>
/pmm-os:learn --deliverable launch-retrospective
```

In a chat, "start learn & refresh" or "do stage 10" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `launch-retrospective`, `win-loss-synthesis`, `messaging-refresh-recommendations` |

## Deliverables

| Deliverable | Template | Saved as |
|-------------|----------|----------|
| Launch Retrospective | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/10-learn-refresh/launch-retrospective.md` | `initiatives/<slug>/10-learn-refresh/launch-retrospective.md` |
| Win/Loss Synthesis | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/10-learn-refresh/win-loss-synthesis.md` | `initiatives/<slug>/10-learn-refresh/win-loss-synthesis.md` |
| Messaging Refresh Recommendations | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/10-learn-refresh/messaging-refresh-recommendations.md` | `initiatives/<slug>/10-learn-refresh/messaging-refresh-recommendations.md` |

**Output:** Updated knowledge that strengthens the next cycle of intelligence and strategy.

**Reads:** approved deliverables from 08, 09. **Informs:** 01 (next cycle of context).

## What It Does

1. Reads `progress.yaml` and the approved deliverables this stage builds on; offers any open items due at this stage
2. Says which deliverables it will make, in order, and about how long each takes
3. For each deliverable, the agent asks its guided questions (at most 5), drafts it, then asks a second round
4. Marks every gap as a named TBD and records it in `open_items`; sources every claim or labels it an assumption
5. Shows the draft for review; on the PMM's approval, runs Governance Check, then offers `/pmm-os:publish`

When this stage is done, the PMM Orchestrator offers to start the next cycle at 01 with these learnings as context.

## Agents

- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/retrospective-facilitator.md` (Retrospective Facilitator): Launch Retrospective
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/win-loss-analyst.md` (Win/Loss Analyst): Win/Loss Synthesis
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/knowledge-curator.md` (Knowledge Curator): Messaging Refresh Recommendations, and carries the learnings into the next cycle
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/governance-check.md` (Governance Check): checks each deliverable before approval

## Approval

Each deliverable stays a Draft until the PMM approves it. Nothing is published until the PMM approves the publish plan.

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:next`: the next recommended step
