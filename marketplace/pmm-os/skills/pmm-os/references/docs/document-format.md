# Document Format Standard

> **TL;DR:** Every PMM OS document opens the same way: Title, Subtitle, header table, TL;DR, Description and Next Action. The Initiative Brief also carries Objective, Audience and Success Criteria; every other document links back to it instead of repeating them. Every document ends with Sources and Assumptions and an Approval block. A reader gets the point in 30 seconds; the detail follows below.

Agents apply this format to every deliverable they write or publish. The 46 templates in `references/templates/` follow it.

## 1. The Standard Header (every deliverable)

```markdown
# [Initiative name] — [Deliverable name]

**[Subtitle: one line saying what this document is and who it is for]**

| Initiative | Stage | Owner | Status | Last updated |
|------------|-------|-------|--------|--------------|
| [Initiative name] | [NN Stage name] | [PMM name] · [Owner agent] | In progress / In review / Approved / Published | [YYYY-MM-DD] |

> **TL;DR:** [2–3 sentences: the decision or finding, who it is for, what it unlocks.]

## Description
[2–4 sentences: what this document covers and how to use it.]
[One line: "Objectives and success criteria: see the [Initiative Brief](link)."]

**Contributors:** [the agents that contribute, or None]
**Builds on:** [links to the upstream deliverables it reads]
**Informs:** [links to the deliverables that use it]

## Next Action
[One action, one owner.]

---

[Deliverable-specific sections follow.]

## Open Items
| # | Named TBD | What is missing | Who provides it | Blocks |
|---|-----------|-----------------|-----------------|--------|
| 1 | [TBD: short name] | [what is missing] | [name, role] | [section or downstream deliverable, or Nothing] |

---

## Sources and Assumptions
| # | Claim | Source or assumption | Confidence |
|---|-------|----------------------|------------|
| S1 | [Claim used in this document] | [Source: name, link, date] or [Assumption: why we believe it, who validates it] | High / Medium / Low |

## Approval
| Reviewer | Role | Decision | Date |
|----------|------|----------|------|
| Governance Check (`governance-check`) | Check before approval and publishing | Pass / Changes needed: [list them] | [YYYY-MM-DD] |
| [PMM name] | PMM, owner | Approved / Changes requested / Pending | [YYYY-MM-DD] |
```

## 2. The Initiative Brief Header

The Initiative Brief (Stage 01) is the anchor document. It adds three sections after Description:

```markdown
## Objective
[The business objective this initiative serves, in one or two sentences.]

## Audience
[Who the initiative targets. Links to the ICP Definition once Stage 03 is done.]

## Success Criteria
| Criterion | Baseline | Target | How we measure |
|-----------|----------|--------|----------------|
| [criterion] | [value or TBD: who provides it] | [value or TBD: who provides it] | [source] |
```

These three sections appear only in the Initiative Brief and in Objectives & Success Criteria. Every other document leaves them out and links to the brief.

## 3. Rules

1. **Title** names the initiative and the deliverable ("Atlas Launch — Messaging House"). No numbers, file names or version tags in titles.
2. **Subtitle** is one sentence, under 20 words.
3. **TL;DR** is 2–3 sentences. It states the conclusion, not the process.
4. **Status** is one of: In progress, In review, Approved, Published: the plain-word form of the deliverable status in `progress.yaml` (`in_progress`, `in_review`, `approved`, `published`; see `references/playbooks/guided-workflow.md`). Only the PMM sets Approved; only the Publisher sets Published.
5. **Owner** names the accountable PMM and the one agent that drafts the document ("[PMM name] · Messaging Architect"). Each deliverable has exactly one owner agent; contributors are listed under Description.
6. **Stage** uses the stage number and name ("04 Positioning & Messaging").
7. **Placeholders** use brackets: `[Primary competitor]`, `[Target segment]`. Templates hold prompts and placeholders only, never sample facts, numbers, customers or results.
8. **Every factual claim** carries a source or is labeled as an assumption in Sources and Assumptions, cited in the body by its row (S1, S2 …) (`references/playbooks/evidence-and-claims.md`).
9. **Missing information** is a named TBD: what is missing and who provides it ("TBD: win rate vs [Competitor], Sales Ops provides"). It is tracked as an open item and never blocks the document.
10. **Current state only:** no version banners, change logs or history blocks (`references/playbooks/doc-hygiene.md`).
11. **The header is not repeated.** The body has no second TL;DR, Executive Summary or Metadata table.
12. **Lists cap at 5 items** per group. Longer content becomes a table or a grouped list.
13. **Approval** is filled by the PMM. Nothing publishes until the PMM approves (`references/playbooks/governance-review.md`).

## 4. Page Formats

Some deliverables work better as a page than as a document. The agent offers the page format; the PMM chooses.

| Deliverable | Default form |
|-------------|--------------|
| Messaging House | Page (artifact) + document |
| Competitive Battlecards | Page (artifact) + document |
| Differentiation Matrix | Table in a document |
| Buyer Journey | Diagram in a document |
| Execution Timeline | Table in a document |
| Every other deliverable | Document |

A page carries the same Title, Subtitle and TL;DR at the top, and the same Sources and Assumptions at the bottom.

## 5. Published Page Structure

When the Publisher sends an initiative to a destination (Google Drive, Notion, Confluence), pages follow stage order:

```
[Initiative name]                       ← Initiative Brief
├── 01 Intake & Alignment
├── 02 Market Intelligence
├── 03 Audience & ICP
├── 04 Positioning & Messaging
├── 05 Pricing & Packaging
├── 06 GTM Strategy
├── 07 Sales Enablement
├── 08 Launch & Activation
├── 09 Measure & Optimize
└── 10 Learn & Refresh
```

Rules:
1. Stage group pages hold a one-line description of each document under them.
2. Page titles are `[Initiative] — [Deliverable]`.
3. Only approved documents are published. Drafts and working notes stay in the initiative folder.
4. A stage with no approved documents is left out of the published tree.
