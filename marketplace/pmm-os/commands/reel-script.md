---
description: "Write the Video Reel Script for the chosen route: hook in 0 to 3 seconds, beats, voice-over, on-screen text and supers, b-roll, music and sound, end card; 15s, 30s and 60s versions, 9:16 and 16:9 cuts."
argument-hint: "[--initiative <slug>] [--lengths 15,30,60]"
---

> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.

# /pmm-os:reel-script

Write the timed script for the concept route the PMM picked, in every length and aspect ratio the campaign needs.

**Output Style:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/clear-output.md`. **Guided Questions:** Follow `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/playbooks/guided-questions.md`.

## Usage

```
/pmm-os:reel-script
/pmm-os:reel-script --lengths 15,30
```

In a chat, "write the 30-second script" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--lengths` | No | The versions to write, in seconds (default: the lengths in the Video Campaign Brief) |

## What It Does

1. Reads the approved Video Reel Concept, Video Campaign Brief and Messaging House
2. Drafts `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/templates/06-gtm-strategy/video-reel-script.md`: one timed table per version, with the 9:16 and 16:9 notes, captions and rights
3. Sends the voice-over, supers and end card through the Brand Voice Editor
4. Shows the draft for review; Governance Check runs before the PMM approves

## Rules

1. Every voice-over line and super uses a claim sourced in the Messaging House. No invented statistics, customers or quotes.
2. Music, voice and talent carry a named licence or release, or stay a named TBD.

## Agents

- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/video-campaign-agent.md`: the script
- `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/agents/brand-voice-editor.md`: the voice check

## See Also

- `/pmm-os:storyboard`: the storyboard, shot list and cut-downs
- `/pmm-os:video-campaign`: the whole video campaign
