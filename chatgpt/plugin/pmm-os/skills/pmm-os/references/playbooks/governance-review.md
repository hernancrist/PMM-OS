# Skill: Governance Review

> **TL;DR:** Governance Check (`governance-check`) identifies the human review and approval gates for an initiative, and checks each deliverable before it is approved for publishing: claims sourced, approvers named, brand and legal reviews flagged, nothing published without the PMM's explicit yes. It reports findings; the PMM decides. It never approves anything itself.

## When to Use

- At Start, to map the review and approval gates for the initiative (Scenario A, walkthrough step 6)
- Before any deliverable moves from `in_review` to `approved`
- Before every publish (`references/playbooks/publishing.md`)
- On request: `/pmm-os:review`

## The Gates

| Gate | When | Who decides |
|------|------|-------------|
| **Playback** | End of Start | The PMM accepts the path and deliverables |
| **Deliverable approval** | Each deliverable, after the draft and its questions | The PMM, or the approver named for that stage |
| **Stage exit** | All deliverables in a stage settled | The PMM |
| **Launch decision on open items** | Entering 08 Launch & Activation | The PMM: resolve now, or accept the risk (who, when) |
| **Publish** | Before anything leaves the initiative folder | The PMM, on the exact publish plan |

The gate map is saved in `approvers` (who approves which stages). An approver not yet named is a named TBD.

## The Check

Governance Check runs these checks on a deliverable and reports each as pass or a finding:

| # | Check | Pass when |
|---|-------|-----------|
| 1 | **Claims** | Every factual claim has a source or an assumption label (`references/playbooks/evidence-and-claims.md`) |
| 2 | **No invented data** | No numbers, customers, quotes or results without a source |
| 3 | **Format** | Standard header, TL;DR, Sources and Assumptions, Approval block (`references/docs/document-format.md`) |
| 4 | **Current state only** | No version banners or history (`references/playbooks/doc-hygiene.md`) |
| 5 | **TBDs** | Every TBD names what is missing and who provides it, and is in `open_items` |
| 6 | **Consistency** | Matches the approved deliverables it builds on (for example, battlecards use the approved Messaging House and Positioning Statement) |
| 7 | **Approver** | The approver for this stage is named |
| 8 | **Reviews outside PMM** | Flags content that needs a review the PMM names: brand, legal, pricing or finance, customer references. Governance Check flags; it does not decide who reviews |

## The Report

```
Governance Check · [Initiative] — [Deliverable]
6 of 8 pass · 2 findings

1. Claims: "[claim]" has no source. Fix: add the source, or label it an assumption.
2. Reviews outside PMM: names a customer. Confirm the customer approved this use, or remove the name.

Reply "fix" to work through them, or "accept 2" to accept a finding with a reason.
```

Rules:
1. **Findings first**, most important first, each with its fix.
2. **The PMM decides each finding:** fix it, or accept it with a reason. An accepted finding is recorded with who accepted it.
3. **Governance Check never approves.** It sets `governance: pass` when every check passes or every finding is fixed or accepted. The PMM then approves.
4. **Checks 1 and 2 cannot be accepted as-is for publishing.** An unsourced claim is sourced, labeled an assumption, or removed.

## Quality Checklist

- [ ] Gate map made at Start; approvers named or a named TBD
- [ ] All 8 checks ran on the deliverable
- [ ] Each finding has a fix
- [ ] The PMM decided every finding
- [ ] No unsourced claim reached a published page
- [ ] Governance Check approved nothing itself
