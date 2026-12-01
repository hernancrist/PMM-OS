---
description: "Lay out the Storyboard & Cut-Down Plan: the scene-by-scene storyboard and shot list, then every cut-down with its platform, aspect ratio, length, captions and safe zones."
argument-hint: "[--initiative <slug>]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:storyboard

Turn the approved script into a storyboard, a shot list and a cut-down plan for every platform.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`.

## Usage

```
/pmm-os:storyboard
```

In a chat, "storyboard the launch video" or "plan the cut-downs" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |

## What It Does

1. Reads the approved Video Reel Script, Video Campaign Brief and Channel Strategy
2. Drafts `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/06-gtm-strategy/storyboard-cut-down-plan.md`: the storyboard, the shot list, the cut-down and platform spec plan, and delivery
3. In Claude, makes it a page with one card per scene
4. When a video tool is connected and the PMM says yes, sends the approved storyboard there as a draft; otherwise hands it over as a document
5. Shows the draft for review; Governance Check runs before the PMM approves

## Rules

1. Platform specs come from each platform's published guidance, with its link and date, or stay named TBDs.
2. Never claim a draft or upload that did not happen.

## Agents

- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/video-campaign-agent.md`: the storyboard and cut-down plan
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/social-media-marketing-manager.md`: puts the cut-downs in the Content Calendar

## See Also

- `/pmm-os:social`: the Content Calendar the cut-downs go into
- `/pmm-os:campaigns`: the Campaign Tracker
