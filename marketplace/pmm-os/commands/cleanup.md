---
description: "Clean version history out of deliverables and published pages so they show the current state only."
argument-hint: "[--initiative <slug>] [--published] [--dry-run]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:cleanup

Clean version history out of deliverables, and the pages published from them, so they show the current state only.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`.

## Usage

```
/pmm-os:cleanup
/pmm-os:cleanup --dry-run
/pmm-os:cleanup --published
```

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--published` | No | Also republish cleaned deliverables to their pages, in place, after approval |
| `--dry-run` | No | List proposed changes only; edit nothing |

## What Gets Removed

- Version banners, old TL;DRs and history blocks (one TL;DR stays)
- Change narratives: "was X, now Y", "replaces the old"
- Retired items, using the document's own markers (Deferred items stay)
- Disposition tags: New, Updated, Revised, Amended (amended wording applied first)
- Version tokens in prose; vague TBDs rewritten to name what is undecided

Nothing new is added. Full rules: `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/doc-hygiene.md`.

## Approval

The cleaned content and the list of removed items are shown first. Published pages change only after you approve, and are updated in place. Nothing is deleted.

## Agent

Uses `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/doc-librarian.md` to clean the deliverables, and `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/pmm-publisher.md` to republish them.
