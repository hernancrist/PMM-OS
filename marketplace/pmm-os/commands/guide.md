---
description: "Start or resume guided mode: the PMM Orchestrator assesses the initiative, finds what is missing, and recommends the next action."
argument-hint: "[--initiative <slug>] [<stage>]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:guide

Start or resume guided mode. The PMM Orchestrator assesses the current state of an initiative, identifies missing information, and recommends the next action.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`.

## Usage

```
/pmm-os:guide
/pmm-os:guide --initiative <slug>
/pmm-os:guide <stage>
/pmm-os:guide --skip [<deliverable|stage>]
```

In a chat, "start PMM OS", "help me with a launch" or "where are we?" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug. Without it, resumes the current initiative, or starts a new one |
| `<stage>` | No | Jump to a stage: `intake`, `intelligence`, `audience`, `positioning`, `pricing`, `gtm`, `enablement`, `launch`, `measure`, `learn` |
| `--skip` | No | Skip the current (or named) deliverable or stage; records `skip_reason` |

## Starting Scenarios

On a new initiative, Start step 1 offers:

1. **Launch a New B2B SaaS Product**: the full path, 01 → 10
2. **Reposition Against a New Competitor**: recommended path 02 → 04 → 07
3. **Improve Sales Enablement**: recommended path 07 → 03 → 04 → 07: audit existing assets, personas, persona-specific messaging, battlecards
4. **Something else**: the Orchestrator recommends a path

Every path is a recommendation. The PMM can change it.

## What It Does

1. Loads or creates `initiatives/<slug>/progress.yaml` (or the PMM OS Board in Claude)
2. Finds deliverables that already exist and marks them, instead of recreating them
3. On a new initiative, runs Start: six short questions, then the playback the PMM accepts
4. Shows the board: where the PMM is, the counts, each stage
5. Recommends the next action and the agents to activate
6. Runs each deliverable through its agent, with guided questions before and after the draft
7. Records anything missing as an open item, and keeps going
8. Runs Governance Check before approval, and offers publishing after

## Missing Information? Keep Going

Say "I don't have this yet" or reply `later`. The Orchestrator asks one short question (what is missing, who can provide it, which stage to revisit by), records an open item, and moves on. Deliverables are still written, with each gap as a named TBD. Before Launch, the PMM decides each open item: resolve now, or accept the risk.

Still hard stops: nothing publishes without the PMM's approval; Governance Check runs before publish; no invented data.

## Parallel Stages

After 01, stages 02 and 03 can run in parallel. After 06, stages 07 and 08 preparation can run in parallel. The Orchestrator offers once to split them into named workstreams (`${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/multi-chat.md`).

## Agent

Uses `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/pmm-orchestrator.md`. Activates the stage agents as each stage needs them.

## See Also

- `/pmm-os:status`, `/pmm-os:board`: where the initiative stands
- `/pmm-os:next`: do the next step
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-workflow.md`: the full playbook
