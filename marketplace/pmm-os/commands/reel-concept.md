---
description: "Write the Video Reel Concept: two or three creative routes with hook, big idea, visual style, tone, mood and reference notes, and why each fits the positioning. The PMM picks one."
argument-hint: "[--initiative <slug>] [--routes 2|3]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:reel-concept

Offer two or three concept routes for a video campaign, side by side, so the PMM can pick one.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`.

## Usage

```
/pmm-os:reel-concept
/pmm-os:reel-concept --routes 3
```

In a chat, "give me concepts for the launch video" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--routes` | No | How many routes to offer: `2` or `3` (default `3`) |

## What It Does

1. Reads the approved Video Campaign Brief, Positioning Statement and Messaging House
2. Drafts the routes in `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/06-gtm-strategy/video-reel-concept.md`: hook, big idea, visual style, tone, mood and references, why it fits, what it needs, risk
3. Recommends one route and asks the PMM to pick, with "I don't know yet" as an option
4. Records the decision on the board; Governance Check runs before the PMM approves

## Rules

1. References and mood notes come from what the PMM shared or approved, with links. Nothing is presented as a real ad that does not exist.
2. The PMM picks the route. The agent only recommends.

## Agents

- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/video-campaign-agent.md`: the concept routes

## See Also

- `/pmm-os:video-campaign`: the whole video campaign
- `/pmm-os:reel-script`: the script for the chosen route
