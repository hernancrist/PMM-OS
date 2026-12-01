---
description: "Build a pitch or launch deck as slides from the approved Pitch Narrative and Messaging House."
argument-hint: "[--initiative <slug>] [--type pitch|launch-internal|launch-customer]"
---
# /pmm-os:deck

Turn the approved Pitch Narrative and Messaging House into slides: one message per slide, speaker notes, every claim from an approved source.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

## Usage

```
/pmm-os:deck
/pmm-os:deck --type launch-internal
```

In a chat, "make the pitch deck" or "build the launch kickoff slides" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--type` | No | `pitch` (sales pitch deck, default), `launch-internal` (kickoff), `launch-customer` (customer-facing launch) |

## What It Does

1. Reads the approved Pitch Narrative and Messaging House (and the battlecards or the Execution Timeline, by deck type)
2. Asks the Presentation Designer's guided questions: deck type, length, design, speaker notes
3. Builds the deck as Claude slides; in Claude Code and Cursor, a slide-by-slide outline in `initiatives/<slug>/`
4. Independent Reviewer critiques it; Governance Check checks the claims before the PMM approves it

## Rules

1. No stock customer logos, invented quotes or sample numbers. An empty proof slot stays a bracketed placeholder.

## Agents

- `references/agents/presentation-designer.md`: the deck
- `references/agents/pitch-narrative-designer.md`: the Pitch Narrative the deck follows

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands
