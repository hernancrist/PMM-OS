---
description: "Show what PMM OS is connected to, and what happens without each connector."
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:connectors

Show each connector, its status in this session, and what happens without it.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`.

## Usage

```
/pmm-os:connectors
```

In a chat, reply `connectors`.

## Output

```
connectors
✓ Claude docs · connected
✓ Google Drive · connected
○ Notion · not connected
   I give you Markdown to paste.
– Confluence · not used
○ Web search · not checked
```

| Connector | Used for | Without it |
|-----------|----------|------------|
| Claude docs and artifacts | Deliverables as docs and pages (default) | Markdown files outside Claude |
| Google Docs / Drive | Reading sources; publishing | Upload files; a file to import |
| Notion | Reading sources; publishing | Markdown to paste |
| Confluence | Reading sources; publishing | Each page's content to paste |
| Web search | Market and competitor research with sources | Works only from your sources, and says so |

## Rules

1. A connector is `connected` only when its tool is in this session. Otherwise `not connected`, `not used` or `not checked`.
2. A missing connector never blocks.
3. To connect one: `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/docs/connectors.md`.

## Agent

Uses `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/connector-setup-guide.md`, which also walks you through connecting one, step by step
