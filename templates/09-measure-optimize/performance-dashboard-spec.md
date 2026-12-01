# [Initiative name] — Performance Dashboard Spec

**[Subtitle: one line on the dashboard that tracks this initiative: who uses it, what it shows, where the data comes from]**

| Initiative | Stage | Owner | Status | Last updated |
|------------|-------|-------|--------|--------------|
| [Initiative name] | 09 Measure & Optimize | [PMM name] · Performance Analyst (`performance-analyst`) | In progress / In review / Approved / Published | [YYYY-MM-DD] |

> **TL;DR:** [2–3 sentences: the audience, the decisions it supports, and the metrics that cannot be shown yet]

## Description
[2–4 sentences: who builds and owns the dashboard, the KPIs it shows (from the KPI Framework), and the data sources it needs.]
Objectives and success criteria: see the [Initiative Brief](../01-intake-alignment/initiative-brief.md).

**Contributors:** Adoption Insights Agent (`adoption-insights-agent`)

**Builds on:** [KPI Framework](../09-measure-optimize/kpi-framework.md) (09)

**Informs:** [Results Readout](../09-measure-optimize/results-readout.md) (09)

## Next Action
[One action, one owner.]

---

## Audience and Decisions

| Audience | Decision the dashboard supports | How often they look |
|----------|---------------------------------|---------------------|
| [role] | [decision] | [cadence] |

## Metrics

| Metric (from the KPI Framework) | Visual | Breakdowns | Filters | Refresh | Data source | Owner |
|---------------------------------|--------|------------|---------|---------|-------------|-------|
| [KPI] | [line / bar / number tile / table / funnel] | [segment, channel, persona, region] | [filters] | [daily / weekly] | [system] | [name] |

## Layout

| Section | Contents | Order |
|---------|----------|-------|
| [e.g. Headline outcomes, Funnel, Channels, Adoption, Experiments] | [metrics] | [1..n] |

## Data Sources

| Source system | Fields needed | Owner | Access status |
|---------------|---------------|-------|---------------|
| [CRM / analytics / product data / marketing automation] | [fields] | [name] | [Granted / Requested / TBD: who grants it] |

## Alerts

| Metric | Threshold | Who is alerted | Channel |
|--------|-----------|----------------|---------|
| [KPI] | [threshold] | [name] | [channel] |

## Empty States

| Metric | Why there is no data yet | What the dashboard shows |
|--------|--------------------------|--------------------------|
| [KPI] | [reason, e.g. tracking not live, access pending] | [a note naming the reason; never sample numbers] |

## Access

| Who | Access level |
|-----|--------------|
| [role or group] | [View / Edit] |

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
