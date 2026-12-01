# Skill: Stage 02 Market Intelligence Playbook

> Competitive research, market trends, customer insights. Output: Structured evidence that informs audience definition and positioning.

**Output Style:** Follow `references/playbooks/clear-output.md` for every response. Lead with the next action, number the steps, end with one next step.

**Guided Questions:** Every agent asks before it writes: one question at a time, short numbered options with the recommended one marked, at most 5 before a draft and a second round after it. Follow `references/playbooks/guided-questions.md`.

**Format:** Every deliverable uses its template in `references/templates/02-market-intelligence/` and the standard header in `references/docs/document-format.md`.

**Evidence:** Every fact carries a source or is labelled as an assumption. Follow `references/playbooks/evidence-and-claims.md`.

## Objective

Competitive research, market trends, customer insights.

## When to Use

- The initiative needs evidence about the market, competitors or customers.
- Scenario B (reposition against a new competitor, path 02 → 04 → 07) starts here.

## Entry Criteria

- [ ] Initiative Brief and Context Gap Assessment are approved (or, for scenario B, the PMM has named the competitor and the product and explicitly deferred the rest of Stage 01).
- [ ] The PMM has shared or pointed to the sources available. Agents never fill gaps from memory.

When an entry criterion is not met, the PMM Orchestrator names what is missing and asks the PMM:
1. Run the upstream deliverable first (recommended).
2. Go ahead with it explicitly deferred: the gap is logged as an open item and the affected sections are labelled as assumptions.
3. Stop here for now.

## Agents and Order

1. **Market Research Analyst** (`market-research-analyst`): Defines the market and writes the Market Landscape, then the Trend Brief.
2. **Competitive Intelligence Analyst** (`competitive-intelligence-analyst`): Runs the competitive analysis and writes the Competitor Profiles, including the status quo.
3. **Discovery Researcher** (`discovery-researcher`): Plans the customer discovery (interviews, surveys, win/loss calls, jobs-to-be-done) and writes the Discovery Plan and the Interview Guide.
4. **Customer Insights Agent** (`customer-insights-agent`): Synthesises the discovery notes and other customer and prospect research into the Customer Insight Synthesis.

Independent Reviewer (`independent-reviewer`) gives each draft a fresh-eyes critique before the PMM reviews it. Governance Check (`governance-check`) reviews every deliverable before the PMM approves it and stays the final gate (`references/playbooks/governance-review.md`). The Publisher (`pmm-publisher`) publishes only approved deliverables.

## Deliverables

| # | Deliverable | Owner agent | Contributors | Template |
|---|-------------|-------------|--------------|----------|
| 1 | Market Landscape | Market Research Analyst (`market-research-analyst`) | — | `references/templates/02-market-intelligence/market-landscape.md` |
| 2 | Competitor Profiles | Competitive Intelligence Analyst (`competitive-intelligence-analyst`) | — | `references/templates/02-market-intelligence/competitor-profiles.md` |
| 3 | Discovery Plan | Discovery Researcher (`discovery-researcher`) | Customer Insights Agent | `references/templates/02-market-intelligence/discovery-plan.md` |
| 4 | Interview Guide | Discovery Researcher (`discovery-researcher`) | — | `references/templates/02-market-intelligence/interview-guide.md` |
| 5 | Customer Insight Synthesis | Customer Insights Agent (`customer-insights-agent`) | Discovery Researcher | `references/templates/02-market-intelligence/customer-insight-synthesis.md` |
| 6 | Trend Brief | Market Research Analyst (`market-research-analyst`) | — | `references/templates/02-market-intelligence/trend-brief.md` |

## How the Stage Runs

1. **Read the board.** The PMM Orchestrator reads the PMM OS Board and `initiatives/<initiative-slug>/progress.yaml`, restates where the initiative stands, and checks the entry criteria.
2. **Ask.** The first agent asks its guided questions (at most 5), skipping anything a source or the progress file already answers.
3. **Draft.** Agents draft in the order above, from the templates. Every fact carries a source or is labelled as an assumption; every gap is a named TBD.
4. **Review.** The agent asks the second round of questions on the draft, the Independent Reviewer critiques it with fresh eyes, then Governance Check runs and lists what must be fixed.
5. **Approve.** The PMM approves, or asks for changes. Nothing moves on without explicit approval.
6. **Publish.** The Publisher publishes approved deliverables to the PMM's chosen destination, or says what happens instead when no connector is set up.
7. **Update the board.** Deliverable status, open items and links are written to the progress file, and the Orchestrator recommends the next action.

## Parallel Work and Workstreams

- Competitor Profiles and the Discovery Plan run in parallel with the Market Landscape.
- The Interview Guide follows the Discovery Plan; the Customer Insight Synthesis follows the fieldwork.
- The Trend Brief follows the Market Landscape.
- This whole stage runs in parallel with Stage 03 (Audience & ICP). Typical workstream name: "Intelligence".
- Each chat or person owns one named workstream, reads the board first, and writes only its own part. "Status of <workstream>" works from any chat.

## Exit Criteria

- [ ] All six deliverables are approved, or the ones not needed are marked deferred or skipped with a reason.
- [ ] Every factual claim carries a source number or is labelled as an assumption.
- [ ] Every quote in the Customer Insight Synthesis traces to a discovery session or a named source.
- [ ] Intelligence gaps are logged as open items with owners.
- [ ] Open items for this stage are on the board with owners.

## Output and Informs

**Output:** Structured evidence that informs audience definition and positioning.

**Informs:** [Stage 03 Audience & ICP](stage-03-audience-icp.md) · [Stage 04 Positioning & Messaging](stage-04-positioning-messaging.md)
