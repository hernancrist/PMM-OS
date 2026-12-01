# Skill: Stage 04 Positioning & Messaging Playbook

> Differentiation, value propositions, messaging architecture. Output: A consistent market narrative that powers GTM planning, sales enablement, and launch communications.

**Output Style:** Follow `references/playbooks/clear-output.md` for every response. Lead with the next action, number the steps, end with one next step.

**Guided Questions:** Every agent asks before it writes: one question at a time, short numbered options with the recommended one marked, at most 5 before a draft and a second round after it. Follow `references/playbooks/guided-questions.md`.

**Format:** Every deliverable uses its template in `references/templates/04-positioning-messaging/` and the standard header in `references/docs/document-format.md`.

**Evidence:** Every fact carries a source or is labelled as an assumption. Follow `references/playbooks/evidence-and-claims.md`.

## Objective

Differentiation, value propositions, messaging architecture.

## When to Use

- The initiative needs a new or refreshed market position or message.
- Scenario B (path 02 → 04 → 07) and scenario C (improve sales enablement, path 07 → 03 → 04 → 07) both run this stage.

## Entry Criteria

- [ ] ICP Definition and Persona Profiles are approved (Stage 03), or explicitly deferred with the target customer stated as an assumption.
- [ ] Competitor Profiles and Customer Insight Synthesis are approved (Stage 02), or explicitly deferred with the gap logged.

When an entry criterion is not met, the PMM Orchestrator names what is missing and asks the PMM:
1. Run the upstream deliverable first (recommended).
2. Go ahead with it explicitly deferred: the gap is logged as an open item and the affected sections are labelled as assumptions.
3. Stop here for now.

## Agents and Order

1. **Positioning Strategist** (`positioning-strategist`): Works through the positioning components in order and writes the Positioning Statement.
2. **Competitive Intelligence Analyst** (`competitive-intelligence-analyst`): Supplies competitor evidence to the Positioning Strategist for the Differentiation Matrix.
3. **Customer Insights Agent** (`customer-insights-agent`): Supplies customer evidence and language for the Value Proposition Framework.
4. **Positioning Strategist** (`positioning-strategist`): Writes the Value Proposition Framework and the Differentiation Matrix.
5. **Messaging Architect** (`messaging-architect`): Builds the Messaging House, then the Audience-Specific Narratives.

Independent Reviewer (`independent-reviewer`) gives each draft a fresh-eyes critique before the PMM reviews it. Governance Check (`governance-check`) reviews every deliverable before the PMM approves it and stays the final gate (`references/playbooks/governance-review.md`). The Publisher (`pmm-publisher`) publishes only approved deliverables.

## Deliverables

| # | Deliverable | Owner agent | Contributors | Template |
|---|-------------|-------------|--------------|----------|
| 1 | Positioning Statement | Positioning Strategist (`positioning-strategist`) | Competitive Intelligence Analyst, Customer Insights Agent | `references/templates/04-positioning-messaging/positioning-statement.md` |
| 2 | Value Proposition Framework | Positioning Strategist (`positioning-strategist`) | Messaging Architect, Customer Insights Agent | `references/templates/04-positioning-messaging/value-proposition-framework.md` |
| 3 | Differentiation Matrix | Positioning Strategist (`positioning-strategist`) | Competitive Intelligence Analyst | `references/templates/04-positioning-messaging/differentiation-matrix.md` |
| 4 | Messaging House | Messaging Architect (`messaging-architect`) | Competitive Intelligence Analyst, Customer Insights Agent | `references/templates/04-positioning-messaging/messaging-house.md` |
| 5 | Audience-Specific Narratives | Messaging Architect (`messaging-architect`) | Competitive Intelligence Analyst, Customer Insights Agent | `references/templates/04-positioning-messaging/audience-specific-narratives.md` |

## How the Stage Runs

1. **Read the board.** The PMM Orchestrator reads the PMM OS Board and `initiatives/<initiative-slug>/progress.yaml`, restates where the initiative stands, and checks the entry criteria.
2. **Ask.** The first agent asks its guided questions (at most 5), skipping anything a source or the progress file already answers.
3. **Draft.** Agents draft in the order above, from the templates. Every fact carries a source or is labelled as an assumption; every gap is a named TBD.
4. **Review.** The agent asks the second round of questions on the draft, the Independent Reviewer critiques it with fresh eyes, then Governance Check runs and lists what must be fixed.
5. **Approve.** The PMM approves, or asks for changes. Nothing moves on without explicit approval.
6. **Publish.** The Publisher publishes approved deliverables to the PMM's chosen destination, or says what happens instead when no connector is set up.
7. **Update the board.** Deliverable status, open items and links are written to the progress file, and the Orchestrator recommends the next action.

## Parallel Work and Workstreams

- Value Proposition Framework and Differentiation Matrix run in parallel once the Positioning Statement is in review.
- Typical workstream name: "Positioning".
- Each chat or person owns one named workstream, reads the board first, and writes only its own part. "Status of <workstream>" works from any chat.

## Exit Criteria

- [ ] Positioning Statement and Messaging House are approved by the PMM.
- [ ] Value Proposition Framework, Differentiation Matrix and Audience-Specific Narratives are approved, or marked deferred or skipped with a reason.
- [ ] Every proof point is marked approved or pending for external use.
- [ ] Open items for this stage are on the board with owners.

## Output and Informs

**Output:** A consistent market narrative that powers GTM planning, sales enablement, and launch communications.

**Informs:** [Stage 05 Pricing & Packaging](stage-05-pricing-packaging.md) · [Stage 06 GTM Strategy](stage-06-gtm-strategy.md)
