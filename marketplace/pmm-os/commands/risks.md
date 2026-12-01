---
description: "Show and update the launch and GTM risk register: each risk with owner, likelihood, impact and mitigation."
argument-hint: "[--initiative <slug>] [--add]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:risks

Show the risk register, highest impact first, or add a risk.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`.

## Usage

```
/pmm-os:risks
/pmm-os:risks --add
```

In a chat, "what could go wrong with the launch?" or "add a risk" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--add` | No | Add a risk |

## What It Does

1. Reads the register from progress (or the board)
2. Lists open risks with owner, likelihood, impact and mitigation, highest impact first
3. With `--add`, asks the Risk Manager's questions: likelihood, impact, owner
4. Before the launch go/no-go, brings the register to the Readiness Assessor

## Rules

1. Likelihood and impact are the PMM's or the owner's rating, or "not rated". Never a guessed score.

## Agent

- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/risk-manager.md`: the risk register

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands
