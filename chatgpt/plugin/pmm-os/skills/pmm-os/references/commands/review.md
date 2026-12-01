---
description: "Run Governance Check: map the approval gates, and check a deliverable before approval and publishing."
argument-hint: "[--initiative <slug>] [--deliverable <slug>] [--gates]"
---
# /pmm-os:review

Run Governance Check. It identifies the human review and approval gates, and checks deliverables before they are approved or published. It reports; you decide.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

## Usage

```
/pmm-os:review
/pmm-os:review --deliverable messaging-house
/pmm-os:review --stage 07
/pmm-os:review --gates
```

In a chat, "check this before I approve it" is the same request.

## Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Check one deliverable (defaults to the one in review) |
| `--stage` | No | Check every deliverable in a stage |
| `--gates` | No | Map the review and approval gates and who approves each stage |

## The Checks

1. Claims: every factual claim has a source or an assumption label
2. No invented data
3. Format: standard header, TL;DR, Sources and Assumptions, Approval block
4. Current state only
5. TBDs name what is missing and who provides it
6. Consistent with the approved deliverables it builds on
7. Approver named for the stage
8. Reviews outside PMM flagged (brand, legal, pricing or finance, customer references)

## Output

Findings first, each with its fix, then the count of checks passed. You fix each finding or accept it with a reason. Unsourced claims cannot be accepted for publishing.

## Agent

Uses `references/agents/governance-check.md`

## Skill Reference

`references/playbooks/governance-review.md`
