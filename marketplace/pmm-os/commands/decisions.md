---
description: "Show the decision log and the open items (TBDs and assumptions), with owners and the stage to revisit each by; settle the ones due now."
argument-hint: "[--initiative <slug>] [--due] [--add]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:decisions

Show what was decided and what is still open, and settle the items due at this stage.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`.

## Usage

```
/pmm-os:decisions
/pmm-os:decisions --due
/pmm-os:decisions --add
```

In a chat, "what have we decided?" or "log this decision" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--due` | No | Only the open items due at the current stage |
| `--add` | No | Log a decision, TBD or assumption |

## What It Does

1. Reads the decisions and open items from progress (or the board)
2. Lists decisions with who decided and when, then open items with owner and revisit stage, due items first
3. With `--add`, asks the Decision & Open-Items Logger's questions: kind, owner, revisit stage
4. Entering Stage 08, asks the PMM to decide each open item: resolve now, or accept the risk

## Rules

1. Only the PMM or a named approver decides. An accepted risk records who accepted it and when.

## Agent

- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/decision-logger.md`: the decision log and open items

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands
