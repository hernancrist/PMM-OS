---
description: "Check customer-facing assets against the Messaging House tone, approved words and words to avoid, before Governance Check."
argument-hint: "[--initiative <slug>] [--asset <name>]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:voice

Run the brand voice check on an asset, and get a short edit list with suggested wording.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`.

## Usage

```
/pmm-os:voice
/pmm-os:voice --asset "<asset name>"
```

In a chat, "does this sound like us?" or "check the voice" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--asset` | No | The asset to check (defaults to the one just drafted) |

## What It Does

1. Reads the asset, the Messaging House and the brand guidelines you shared
2. Returns pass, or an edit list: the line, what is off, the suggested wording, the rule it applies
3. Records the result against the asset; Governance Check runs next

## Rules

1. A voice edit changes how something is said, never what is claimed.

## Agent

- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/brand-voice-editor.md`: the voice check

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands
