---
description: "Run one campaign end to end: write its Campaign Brief, line up assets, owners, approvals and tracking, and bring the go-live decision to its decision maker."
argument-hint: "[--initiative <slug>] [--campaign <name>]"
---
# /pmm-os:campaign

Run one campaign from brief to go-live. The Campaign Architect designs the Campaign Framework; this command runs each campaign in it.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

## Usage

```
/pmm-os:campaign
/pmm-os:campaign --campaign "<campaign name>"
```

In a chat, "run the launch email campaign" or "brief the webinar" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--campaign` | No | The campaign to run, by name (defaults to the next one in the Campaign Framework) |

## What It Does

1. Reads the Campaign Framework, Channel Strategy and Messaging House
2. Asks the Campaign Manager's guided questions: which campaign, type, go-live, budget owner, assets
3. Drafts the Campaign Brief from `references/templates/06-gtm-strategy/campaign-brief.md`
4. Lines up the assets with the Content & Asset Writer and the Social Media Marketing Manager, each through the Brand Voice Editor
5. Adds the campaign to the Campaign Tracker and brings the go-live decision to its named decision maker

## Rules

1. Budgets and dates come from the PMM or the named budget owner, or stay named TBDs.
2. Nothing goes live without the named decision maker's go.

## Agents

- `references/agents/campaign-manager.md`: Campaign Brief and the run to go-live
- `references/agents/campaign-architect.md`: the Campaign Framework the campaign comes from

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands
