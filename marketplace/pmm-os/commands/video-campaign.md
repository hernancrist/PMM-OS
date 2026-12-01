---
description: "Plan a commercial video campaign: the Video Campaign Brief (objective, audience, core message, offer, CTA, channels and formats, budget, KPIs, claims check), then the concept, script and storyboard."
argument-hint: "[--initiative <slug>] [--campaign <name>] [--deliverable video-campaign-brief|video-reel-concept|video-reel-script|storyboard-cut-down-plan]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:video-campaign

Plan a commercial marketing video campaign from brief to storyboard: TV and connected TV, YouTube pre-roll, paid social video, organic reels, shorts and TikTok, and the web hero video.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`.

## Usage

```
/pmm-os:video-campaign
/pmm-os:video-campaign --campaign "<campaign name>"
/pmm-os:video-campaign --deliverable video-reel-script
```

In a chat, "plan a video campaign for the launch" or "brief the launch video" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--campaign` | No | The campaign the video serves, by name (defaults to the next one in the Campaign Framework) |
| `--deliverable` | No | Do one deliverable only: `video-campaign-brief`, `video-reel-concept`, `video-reel-script`, `storyboard-cut-down-plan` |

## What It Does

1. Reads the Messaging House, Campaign Framework, Channel Strategy and ICP Definition
2. Asks the Video Campaign Agent's guided questions: objective, channels, budget owner, lengths, who checks claims and rights
3. Drafts the Video Campaign Brief (`${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/06-gtm-strategy/video-campaign-brief.md`)
4. Then, one at a time with the PMM's approval: the Video Reel Concept, the Video Reel Script and the Storyboard & Cut-Down Plan
5. Shows each draft for review; the Brand Voice Editor and Governance Check run before the PMM approves

## Rules

1. Budgets come from the named budget owner; targets from the KPI Framework. View numbers and benchmarks appear only with a named source.
2. A video tool connector is used only when it is connected and the PMM says yes. Without one, the script, storyboard and specs are handed over as documents.
3. PMM OS never posts or publishes a video. The PMM or the team does, after approval.

## Agents

- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/video-campaign-agent.md`: the brief, concept, script and storyboard
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/brand-voice-editor.md`: the voice check on the voice-over, supers and end card
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/connector-setup-guide.md`: connects a video tool when the PMM wants one

## See Also

- `/pmm-os:reel-concept`, `/pmm-os:reel-script`, `/pmm-os:storyboard`: one deliverable at a time
- `/pmm-os:campaign`: run the campaign the video belongs to
- `/pmm-os:board`: where the initiative stands
