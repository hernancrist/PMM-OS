---
description: "Publish approved deliverables to Claude docs, Google Docs/Drive, Notion or Confluence, after your approval."
argument-hint: "[--initiative <slug>] [--stage <nn>] [--to claude|google|notion|confluence] [--dry-run]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:publish

Publish approved deliverables to the destination you chose. Nothing is written until you approve the publish plan.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`.

## Usage

```
/pmm-os:publish
/pmm-os:publish --stage 04
/pmm-os:publish --to notion
/pmm-os:publish --dry-run
```

In a chat, "publish the messaging house" or "share stage 4" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--stage` | No | Publish one stage's approved deliverables only |
| `--deliverable` | No | Publish one deliverable only |
| `--to` | No | Override the saved destination for this publish: `claude`, `google`, `notion`, `confluence` |
| `--dry-run` | No | Show the publish plan only |

## Destinations

| Destination | Needs | Without the connector |
|-------------|-------|-----------------------|
| Claude docs and artifacts (default) | Nothing, in Claude | Markdown files elsewhere |
| Google Docs / Drive | Google Drive connector | A file to upload, and the folder layout |
| Notion | Notion connector | Markdown to paste |
| Confluence | Confluence (Atlassian) connector | Each page's content to paste |

Setup: `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/docs/connectors.md`.

## What It Does

1. Lists approved deliverables not yet published (or changed since publishing)
2. Confirms Governance Check passed on each; runs it where it has not
3. Checks the connector for the destination in this session
4. Shows the publish plan: one line per page, create or update
5. After your "publish": writes the pages in stage order, updates existing pages in place, records each link, and shows the list of links

## Approval

Only `approved` deliverables are published, and only after you approve the exact plan shown. Silence is not approval.

## Agent

Uses `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/pmm-publisher.md`, after `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/governance-check.md`

## Skill Reference

`${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/publishing.md`
