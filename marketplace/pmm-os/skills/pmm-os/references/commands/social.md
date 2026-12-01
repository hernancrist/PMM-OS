---
description: "Plan social media: the Social Media Plan (objectives, channels, pillars, cadence) and the Content Calendar, with posts drafted from the Messaging House."
argument-hint: "[--initiative <slug>] [--deliverable social-media-plan|content-calendar]"
---
# /pmm-os:social

Plan social media for the initiative: the strategy and per-channel plan, then the content calendar with drafted posts.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

## Usage

```
/pmm-os:social
/pmm-os:social --deliverable content-calendar
```

In a chat, "plan our social media" or "build the content calendar" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `social-media-plan`, `content-calendar` |

## What It Does

1. Reads the Channel Strategy, Campaign Framework, Messaging House and, for the calendar, the Campaign Briefs and the Execution Timeline
2. Asks the Social Media Marketing Manager's guided questions
3. Drafts the Social Media Plan (`references/templates/06-gtm-strategy/social-media-plan.md`) or the Content Calendar (`references/templates/08-launch-activation/content-calendar.md`)
4. Drafts each post from the Messaging House and sends it through the Brand Voice Editor
5. Shows the draft for review; Governance Check runs before the PMM approves

## Rules

1. PMM OS never posts or schedules on social platforms. The PMM or the team does, after approval.
2. Benchmarks and best times appear only with a named source.

## Agents

- `references/agents/social-media-marketing-manager.md`: Social Media Plan and Content Calendar
- `references/agents/brand-voice-editor.md`: the voice check on every post

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands
