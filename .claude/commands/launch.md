---
description: "Stage 08 Launch & Activation: readiness assessments, execution planning, communications."
argument-hint: "[--initiative <slug>] [--deliverable <slug>]"
---
# /pmm-os:launch

Run Stage 08 Launch & Activation: readiness assessments, execution planning, communications.

**Output Style:** Follow `.claude/skills/clear-output.md`. **Guided Questions:** Follow `.claude/skills/guided-questions.md`. **Format:** `docs/reference/document-format.md`.

## Usage

```
/pmm-os:launch
/pmm-os:launch --initiative <slug>
/pmm-os:launch --deliverable launch-readiness-checklist
```

In a chat, "start launch & activation" or "do stage 8" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `launch-readiness-checklist`, `execution-timeline`, `internal-comms`, `external-announcement-draft`, `content-calendar` |

## Deliverables

| Deliverable | Template | Saved as |
|-------------|----------|----------|
| Launch Readiness Checklist | `templates/08-launch-activation/launch-readiness-checklist.md` | `initiatives/<slug>/08-launch-activation/launch-readiness-checklist.md` |
| Execution Timeline | `templates/08-launch-activation/execution-timeline.md` | `initiatives/<slug>/08-launch-activation/execution-timeline.md` |
| Internal Comms | `templates/08-launch-activation/internal-comms.md` | `initiatives/<slug>/08-launch-activation/internal-comms.md` |
| External Announcement Draft | `templates/08-launch-activation/external-announcement-draft.md` | `initiatives/<slug>/08-launch-activation/external-announcement-draft.md` |
| Content Calendar | `templates/08-launch-activation/content-calendar.md` | `initiatives/<slug>/08-launch-activation/content-calendar.md` |

**Output:** A coordinated market moment with clear owners and review gates.

**Reads:** approved deliverables from 06, 07. **Informs:** 09, 10.

## What It Does

1. Reads `progress.yaml` and the approved deliverables this stage builds on; offers any open items due at this stage
2. Says which deliverables it will make, in order, and about how long each takes
3. For each deliverable, the agent asks its guided questions (at most 5), drafts it, then asks a second round
4. Marks every gap as a named TBD and records it in `open_items`; sources every claim or labels it an assumption
5. Shows the draft for review; on the PMM's approval, runs Governance Check, then offers `/pmm-os:publish`

Entering this stage, the PMM decides each open item: resolve now, or carry it forward as an accepted risk. The External Announcement Draft is a draft: nothing is sent or published without the PMM's approval.

## Agents

- `.claude/agents/launch-manager.md` (Launch Manager): leads the stage; Execution Timeline
- `.claude/agents/readiness-assessor.md` (Readiness Assessor): Launch Readiness Checklist
- `.claude/agents/communications-lead.md` (Communications Lead): Internal Comms and External Announcement Draft
- `.claude/agents/social-media-marketing-manager.md` (Social Media Marketing Manager): Content Calendar
- `.claude/agents/campaign-manager.md` (Campaign Manager): takes each campaign through setup, approvals and go-live
- `.claude/agents/governance-check.md` (Governance Check): checks each deliverable before approval

## Approval

Each deliverable stays a Draft until the PMM approves it. Nothing is published until the PMM approves the publish plan.

## See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:next`: the next recommended step
