# Initiatives

> **TL;DR:** Your own PMM OS work lives here, one folder per initiative. It stays on your machine: this folder is not committed to the public PMM OS repo.

## What goes here

When you start an initiative in Claude Code or Cursor, PMM OS creates `initiatives/<initiative-slug>/`:

1. `progress.yaml`: the stages, each deliverable's status, open items, workstreams and links
2. One folder per stage (`01-intake-alignment/` to `10-learn-refresh/`), holding that stage's deliverables, named by template slug (`messaging-house.md`)
3. `HANDOVER.md`, only when a session hands over without a board

In Claude (web, desktop and mobile), the same state lives on the PMM OS Board instead.

## Why it is not committed

Initiative work holds your company's own context, sources and decisions. The repo's `.gitignore` keeps everything in this folder except this README out of git. To keep your work under version control, use a private repository of your own.
