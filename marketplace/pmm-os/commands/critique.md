---
description: "Get a fresh-eyes critique of a draft before you review it: read cold against the deliverables it builds on and its template's quality bar. Governance Check stays the final gate."
argument-hint: "[--initiative <slug>] [--deliverable <slug>] [--stage <nn>]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:critique

Run the Independent Reviewer on a draft: an unprimed reader's findings, by severity, before you review it.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`.

## Usage

```
/pmm-os:critique
/pmm-os:critique --deliverable messaging-house
/pmm-os:critique --stage 04
```

In a chat, "critique this draft" or "give it a fresh read" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | The draft to critique (defaults to the one in review) |
| `--stage` | No | Critique every draft in a stage |

## What It Does

1. Starts a fresh reader that never saw the drafting: a separate subagent in Claude Code, or a new chat from one prompt in Claude and ChatGPT
2. Gives it the draft, the deliverables in its "Builds on" line and its template, and nothing else
3. Returns findings by severity, each marked introduced or inherited, and a verdict
4. Labels the review honestly: Independent review, Same-chat review or Not reviewed
5. At most three rounds on one draft, then the PMM decides what remains

## Rules

1. The critique changes nothing and approves nothing.
2. Governance Check runs after it and stays the final gate.

## Agents

- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/independent-reviewer.md`: the critique
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/governance-check.md`: the final check after it

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands
