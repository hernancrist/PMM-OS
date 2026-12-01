---
description: "Write customer-facing marketing assets (landing page copy, emails, one-pagers, social posts) from the approved Messaging House and a Campaign Brief."
argument-hint: "[--initiative <slug>] [--campaign <name>] [--asset landing-page|email|one-pager|social]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:assets

Write the assets a campaign needs, on the approved message and in the approved voice.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`.

## Usage

```
/pmm-os:assets
/pmm-os:assets --campaign "<campaign name>"
/pmm-os:assets --asset one-pager
```

In a chat, "write the landing page" or "draft the launch emails" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--campaign` | No | The Campaign Brief whose asset list to write |
| `--asset` | No | One asset type only: `landing-page`, `email`, `one-pager`, `social` |

## What It Does

1. Reads the Messaging House and the Campaign Brief (or the Campaign Framework)
2. Asks the Content & Asset Writer's guided questions: asset, audience, versions, call to action
3. Drafts each asset as a Claude doc; in Claude Code and Cursor, a file in the stage's `assets/` folder
4. Sends each asset through the Brand Voice Editor, then Governance Check, before the PMM approves it

## Rules

1. Every claim comes from the Messaging House with its source. No invented statistics, customers or testimonials.

## Agents

- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/content-asset-writer.md`: the assets
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/brand-voice-editor.md`: the voice check

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands
