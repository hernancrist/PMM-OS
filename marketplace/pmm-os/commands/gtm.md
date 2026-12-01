---
description: "Stage 06 GTM Strategy: market entry, channels, campaigns, launch planning."
argument-hint: "[--initiative <slug>] [--deliverable <slug>]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:gtm

Run Stage 06 GTM Strategy: market entry, channels, campaigns, launch planning.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`. **Format:** `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/docs/document-format.md`.

## Usage

```
/pmm-os:gtm
/pmm-os:gtm --initiative <slug>
/pmm-os:gtm --deliverable gtm-plan
```

In a chat, "start gtm strategy" or "do stage 6" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `gtm-plan`, `channel-strategy`, `campaign-framework`, `launch-tiering`, `campaign-brief`, `social-media-plan`, `video-campaign-brief`, `video-reel-concept`, `video-reel-script`, `storyboard-cut-down-plan` |

## Deliverables

| Deliverable | Template | Saved as |
|-------------|----------|----------|
| GTM Plan | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/06-gtm-strategy/gtm-plan.md` | `initiatives/<slug>/06-gtm-strategy/gtm-plan.md` |
| Channel Strategy | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/06-gtm-strategy/channel-strategy.md` | `initiatives/<slug>/06-gtm-strategy/channel-strategy.md` |
| Campaign Framework | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/06-gtm-strategy/campaign-framework.md` | `initiatives/<slug>/06-gtm-strategy/campaign-framework.md` |
| Launch Tiering | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/06-gtm-strategy/launch-tiering.md` | `initiatives/<slug>/06-gtm-strategy/launch-tiering.md` |
| Campaign Brief | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/06-gtm-strategy/campaign-brief.md` | `initiatives/<slug>/06-gtm-strategy/campaign-brief.md` |
| Social Media Plan | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/06-gtm-strategy/social-media-plan.md` | `initiatives/<slug>/06-gtm-strategy/social-media-plan.md` |
| Video Campaign Brief | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/06-gtm-strategy/video-campaign-brief.md` | `initiatives/<slug>/06-gtm-strategy/video-campaign-brief.md` |
| Video Reel Concept | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/06-gtm-strategy/video-reel-concept.md` | `initiatives/<slug>/06-gtm-strategy/video-reel-concept.md` |
| Video Reel Script | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/06-gtm-strategy/video-reel-script.md` | `initiatives/<slug>/06-gtm-strategy/video-reel-script.md` |
| Storyboard & Cut-Down Plan | `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/06-gtm-strategy/storyboard-cut-down-plan.md` | `initiatives/<slug>/06-gtm-strategy/storyboard-cut-down-plan.md` |

**Output:** An orchestrated plan that sets the scope for enablement and launch.

**Reads:** approved deliverables from 04, 05. **Informs:** 07, 08.

## What It Does

1. Reads `progress.yaml` and the approved deliverables this stage builds on; offers any open items due at this stage
2. Says which deliverables it will make, in order, and about how long each takes
3. For each deliverable, the agent asks its guided questions (at most 5), drafts it, then asks a second round
4. Marks every gap as a named TBD and records it in `open_items`; sources every claim or labels it an assumption
5. Shows the draft for review; on the PMM's approval, runs Governance Check, then offers `/pmm-os:publish`

After this stage, 07 Sales Enablement and 08 Launch & Activation preparation can run in parallel.

## Agents

- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/gtm-strategist.md` (GTM Strategist): GTM Plan and Launch Tiering, and maps the required GTM deliverables
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/channel-planner.md` (Channel Planner): Channel Strategy
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/campaign-architect.md` (Campaign Architect): Campaign Framework
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/campaign-manager.md` (Campaign Manager): a Campaign Brief per campaign (also `/pmm-os:campaign`)
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/social-media-marketing-manager.md` (Social Media Marketing Manager): Social Media Plan (also `/pmm-os:social`)
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/video-campaign-agent.md` (Video Campaign Agent): Video Campaign Brief, Video Reel Concept, Video Reel Script, Storyboard & Cut-Down Plan (also `/pmm-os:video-campaign`, `/pmm-os:reel-concept`, `/pmm-os:reel-script`, `/pmm-os:storyboard`)
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/governance-check.md` (Governance Check): checks each deliverable before approval

## Approval

Each deliverable stays a Draft until the PMM approves it. Nothing is published until the PMM approves the publish plan.

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:next`: the next recommended step
