# Skill: Stage 09 Measure & Optimize Playbook

> Adoption, pipeline influence, conversion, performance insights. Output: Evidence of what is working, feeding the learning loop.

**Output Style:** Follow `references/playbooks/clear-output.md` for every response. Lead with the next action, number the steps, end with one next step.

**Guided Questions:** Every agent asks before it writes: one question at a time, short numbered options with the recommended one marked, at most 5 before a draft and a second round after it. Follow `references/playbooks/guided-questions.md`.

**Format:** Every deliverable uses its template in `references/templates/09-measure-optimize/` and the standard header in `references/docs/document-format.md`.

**Evidence:** Every fact carries a source or is labelled as an assumption. Follow `references/playbooks/evidence-and-claims.md`.

## Objective

Adoption, pipeline influence, conversion, performance insights.

## When to Use

- After launch, to track results.
- Earlier, to define KPIs and the dashboard before launch.

## Entry Criteria

- [ ] Objectives & Success Criteria are approved (Stage 01).
- [ ] GTM Plan and Launch Tiering are approved (Stage 06).
- [ ] For the Results Readout: the launch has happened and the agreed measurement period has passed.

When an entry criterion is not met, the PMM Orchestrator names what is missing and asks the PMM:
1. Run the upstream deliverable first (recommended).
2. Go ahead with it explicitly deferred: the gap is logged as an open item and the affected sections are labelled as assumptions.
3. Stop here for now.

## Agents and Order

1. **Performance Analyst** (`performance-analyst`): Writes the KPI Framework, then the Performance Dashboard Spec.
2. **Adoption Insights Agent** (`adoption-insights-agent`): Adds the adoption KPIs and the adoption analysis.
3. **Experimentation Lead** (`experimentation-lead`): Writes the Experiment Plan.
4. **Campaign Tracker** (`campaign-tracker`): Keeps the Campaign Tracker live for every campaign type, with results from real data only.
5. **Performance Analyst** (`performance-analyst`): Writes the Results Readout with the Adoption Insights Agent and the Experimentation Lead.

Independent Reviewer (`independent-reviewer`) gives each draft a fresh-eyes critique before the PMM reviews it. Governance Check (`governance-check`) reviews every deliverable before the PMM approves it and stays the final gate (`references/playbooks/governance-review.md`). The Publisher (`pmm-publisher`) publishes only approved deliverables.

## Deliverables

| # | Deliverable | Owner agent | Contributors | Template |
|---|-------------|-------------|--------------|----------|
| 1 | KPI Framework | Performance Analyst (`performance-analyst`) | Adoption Insights Agent | `references/templates/09-measure-optimize/kpi-framework.md` |
| 2 | Performance Dashboard Spec | Performance Analyst (`performance-analyst`) | Adoption Insights Agent | `references/templates/09-measure-optimize/performance-dashboard-spec.md` |
| 3 | Experiment Plan | Experimentation Lead (`experimentation-lead`) | — | `references/templates/09-measure-optimize/experiment-plan.md` |
| 4 | Campaign Tracker | Campaign Tracker (`campaign-tracker`) | Campaign Manager, Social Media Marketing Manager, Video Campaign Agent | `references/templates/09-measure-optimize/campaign-tracker.md` |
| 5 | Results Readout | Performance Analyst (`performance-analyst`) | Adoption Insights Agent, Experimentation Lead | `references/templates/09-measure-optimize/results-readout.md` |

## How the Stage Runs

1. **Read the board.** The PMM Orchestrator reads the PMM OS Board and `initiatives/<initiative-slug>/progress.yaml`, restates where the initiative stands, and checks the entry criteria.
2. **Ask.** The first agent asks its guided questions (at most 5), skipping anything a source or the progress file already answers.
3. **Draft.** Agents draft in the order above, from the templates. Every fact carries a source or is labelled as an assumption; every gap is a named TBD.
4. **Review.** The agent asks the second round of questions on the draft, the Independent Reviewer critiques it with fresh eyes, then Governance Check runs and lists what must be fixed.
5. **Approve.** The PMM approves, or asks for changes. Nothing moves on without explicit approval.
6. **Publish.** The Publisher publishes approved deliverables to the PMM's chosen destination, or says what happens instead when no connector is set up.
7. **Update the board.** Deliverable status, open items and links are written to the progress file, and the Orchestrator recommends the next action.

## Parallel Work and Workstreams

- KPI Framework and Performance Dashboard Spec can be written before launch, in parallel with Stage 07 and Stage 08.
- Experiment Plan runs in parallel with the Dashboard Spec.
- The Campaign Tracker starts when the first campaign goes live and stays current through the measurement period.
- Typical workstream name: "Measurement".
- Each chat or person owns one named workstream, reads the board first, and writes only its own part. "Status of <workstream>" works from any chat.

## Exit Criteria

- [ ] KPI Framework and Results Readout are approved by the PMM.
- [ ] Every KPI shows a real value from a named source, or "Not measured" with the reason. No estimated numbers.
- [ ] Performance Dashboard Spec, Experiment Plan and Campaign Tracker are approved, or marked deferred or skipped with a reason.
- [ ] Open items for this stage are on the board with owners.

## Output and Informs

**Output:** Evidence of what is working, feeding the learning loop.

**Informs:** [Stage 10 Learn & Refresh](stage-10-learn-refresh.md)
