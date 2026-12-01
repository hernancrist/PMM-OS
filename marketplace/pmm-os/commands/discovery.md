---
description: "Plan customer discovery: interviews, surveys, win/loss calls and jobs-to-be-done research. Writes the Discovery Plan and the Interview Guide."
argument-hint: "[--initiative <slug>] [--deliverable discovery-plan|interview-guide]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:discovery

Plan the customer discovery for Stage 02: what to learn, from whom, with which methods, and the guide researchers use in each session.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`.

## Usage

```
/pmm-os:discovery
/pmm-os:discovery --deliverable interview-guide
```

In a chat, "plan the customer interviews" or "we need win/loss calls" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `discovery-plan`, `interview-guide` |

## What It Does

1. Reads progress, the Initiative Brief and the Context Gap Assessment
2. Asks the Discovery Researcher's guided questions: the decisions to inform, methods, participants, recruiting, quote handling
3. Drafts the Discovery Plan, then the Interview Guide, each from its template in `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/02-market-intelligence/`
4. After fieldwork, hands the verbatim session notes to the Customer Insights Agent for the Customer Insight Synthesis
5. Shows each draft for review; Independent Reviewer and Governance Check run before the PMM approves

## Rules

1. Participants, sample sizes and dates come from the PMM; nothing is invented.
2. PMM OS never contacts participants. The PMM or the team sends every invitation.

## Agents

- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/discovery-researcher.md`: Discovery Plan and Interview Guide
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/customer-insights-agent.md`: the Customer Insight Synthesis from the session notes

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands
