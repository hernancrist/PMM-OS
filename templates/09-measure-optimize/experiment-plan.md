# [Initiative name] — Experiment Plan

**[Subtitle: one line on the tests we will run to improve results, and how we will decide what to keep]**

| Initiative | Stage | Owner | Status | Last updated |
|------------|-------|-------|--------|--------------|
| [Initiative name] | 09 Measure & Optimize | [PMM name] · Experimentation Lead (`experimentation-lead`) | In progress / In review / Approved / Published | [YYYY-MM-DD] |

> **TL;DR:** [2–3 sentences: the priority experiment, its hypothesis, and the metric that decides it]

## Description
[2–4 sentences: which KPIs these experiments aim to move, how experiments are prioritised, and who calls the result.]
Objectives and success criteria: see the [Initiative Brief](../01-intake-alignment/initiative-brief.md).

**Contributors:** None

**Builds on:** [KPI Framework](../09-measure-optimize/kpi-framework.md) (09) · [Campaign Framework](../06-gtm-strategy/campaign-framework.md) (06) · [Messaging House](../04-positioning-messaging/messaging-house.md) (04)

**Informs:** [Results Readout](../09-measure-optimize/results-readout.md) (09)

## Next Action
[One action, one owner.]

---

## Experiment Backlog

Score Impact, Confidence and Ease 1–10 each.

| ID | Hypothesis (short) | Metric | Impact | Confidence | Ease | Score | Priority |
|----|--------------------|--------|--------|------------|------|-------|----------|
| E1 | [hypothesis] | [KPI] | [1–10] | [1–10] | [1–10] | [sum] | [1/2/3] |

## Experiment: E1 [name]

Repeat for each experiment that is approved to run.

**Hypothesis:** We believe [change] for [audience] will [result] because [evidence: S#]. We will know it worked when [metric] moves [direction] by at least [threshold].

| Field | Value |
|-------|-------|
| Type | [A/B test / Multivariate / Message test / Pricing test / Channel test / Offer test] |
| Variants | [control and variants] |
| Audience and sample | [segment and size] |
| Primary metric | [KPI] |
| Guardrail metrics | [metrics that must not get worse] |
| Minimum detectable effect | [value from the analyst, or TBD: who calculates it] |
| Sample size and duration | [calculated value, or TBD: who calculates it] |
| Success criteria | [plain sentence] |
| Owner | [name] |
| Start and end | [dates or TBD] |

## Decision Rules

| Result | Decision |
|--------|----------|
| Primary metric moves past the threshold and guardrails hold | [Ship / Roll out] |
| No significant change | [Iterate or stop] |
| Guardrail breaks | [Stop] |

## Results Log

| ID | Result | Confidence | Decision | Date | Source |
|----|--------|------------|----------|------|--------|
| [E#] | [result after the test ends] | [level] | [decision] | [date] | [S#] |

## Open Items
| # | Named TBD | What is missing | Who provides it | Blocks |
|---|-----------|-----------------|-----------------|--------|
| 1 | [TBD: short name] | [what is missing] | [name, role] | [section or downstream deliverable, or Nothing] |

---

## Sources and Assumptions
| # | Claim | Source or assumption | Confidence |
|---|-------|----------------------|------------|
| S1 | [Claim used in this document] | [Source: name, link, date] or [Assumption: why we believe it, who validates it] | High / Medium / Low |

Every factual claim above cites its row here (S1, S2 …) in its Source / Assumption column. Nothing is invented: a missing fact is a named TBD.

## Approval
| Reviewer | Role | Decision | Date |
|----------|------|----------|------|
| Governance Check (`governance-check`) | Check before approval and publishing | Pass / Changes needed: [list them] | [YYYY-MM-DD] |
| [PMM name] | PMM, owner | Approved / Changes requested / Pending | [YYYY-MM-DD] |
| [Other approver named in the Stakeholder Map, if any] | [Role] | Approved / Changes requested / Pending | [YYYY-MM-DD] |

Nothing in this document is published until the Governance Check has passed and the PMM has approved it. The Publisher (`pmm-publisher`) then publishes it to [Claude docs / Google Docs / Notion / Confluence].
