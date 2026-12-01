---
description: "Start a new initiative: Start questions, playback, then the recommended stage path with approval at every deliverable."
argument-hint: "[--initiative <slug>] [--scenario launch-new-product|reposition-competitor|improve-enablement|custom] [--input \"<what you're working on>\"]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:new-initiative

Start a new initiative and run it through the recommended stage path, with your approval at every deliverable.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`.

## Usage

```
/pmm-os:new-initiative
/pmm-os:new-initiative --initiative <slug> --scenario launch-new-product
/pmm-os:new-initiative --input "<what you're working on>"
```

In a chat, "I'm starting a new launch" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (kebab-case). Asked if missing |
| `--scenario` | No | `launch-new-product` (A. Launch a New B2B SaaS Product), `reposition-competitor` (B. Reposition Against a New Competitor), `improve-enablement` (C. Improve Sales Enablement), `custom`. Asked if missing |
| `--input` | No | What you are working on, as text or a file. Answers Start step 2 |
| `--sources` | No | Files or links to read first (comma-separated). Answers Start step 3 |

## How It Works

1. **Bring your context.** Start asks six short questions, one at a time: the scenario, what you are working on, what you already have, who approves, where documents go, then the playback
2. **Activate AI agents.** The PMM Orchestrator recommends the stage path and the agents for each stage
3. **Review, approve, execute.** Each deliverable is drafted after its guided questions, checked by Governance Check, and approved by you before it is published

## Recommended Paths

| Scenario | Path |
|----------|------|
| Launch a New B2B SaaS Product | 01 → 02 + 03 → 04 → 05 → 06 → 07 + 08 → 09 → 10 |
| Reposition Against a New Competitor | 02 → 04 → 07 |
| Improve Sales Enablement | 07 → 03 → 04 → 07 (audit, personas, persona-specific messaging, battlecards) |
| Something else | Recommended after Start step 2 |

You can change any path in the playback.

## Human Checkpoints

- After Start: accept the playback
- After every deliverable: approve, or request changes
- After every stage: confirm the exit check
- Entering 08: decide each open item
- Before publishing: approve the publish plan

## Output Location

```
initiatives/
└── <initiative-slug>/
    ├── progress.yaml
    ├── 01-intake-alignment/
    │   ├── initiative-brief.md
    │   └── ...
    ├── 02-market-intelligence/
    └── ...
```

In Claude, deliverables are Claude docs and pages, and progress lives on the PMM OS Board.

## Agent

Uses `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/pmm-orchestrator.md`. Coordinates every stage agent, Governance Check and the Publisher.

## See Also

- `/pmm-os:guide`: resume guided mode
- Stage commands for one stage at a time: `/pmm-os:intake` … `/pmm-os:learn`
