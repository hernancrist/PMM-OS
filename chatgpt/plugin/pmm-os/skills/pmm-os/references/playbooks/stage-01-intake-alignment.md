# Skill: Stage 01 Intake & Alignment Playbook

> Business objectives, product context, stakeholder alignment. Output: A shared definition of the initiative that frames every downstream decision.

**Output Style:** Follow `references/playbooks/clear-output.md` for every response. Lead with the next action, number the steps, end with one next step.

**Guided Questions:** Every agent asks before it writes: one question at a time, short numbered options with the recommended one marked, at most 5 before a draft and a second round after it. Follow `references/playbooks/guided-questions.md`.

**Format:** Every deliverable uses its template in `references/templates/01-intake-alignment/` and the standard header in `references/docs/document-format.md`.

**Evidence:** Every fact carries a source or is labelled as an assumption. Follow `references/playbooks/evidence-and-claims.md`.

## Objective

Business objectives, product context, stakeholder alignment.

## When to Use

- A PMM starts a new initiative (any starting scenario, or a custom one).
- A new cycle starts after Stage 10 (Learn & Refresh).

## Entry Criteria

- [ ] The PMM has named the initiative and chosen a starting scenario (A, B, C or custom). Nothing upstream is required.
- [ ] If a previous cycle exists, its Launch Retrospective, Win/Loss Synthesis and Messaging Refresh Recommendations are read first.

When an entry criterion is not met, the PMM Orchestrator names what is missing and asks the PMM:
1. Run the upstream deliverable first (recommended).
2. Go ahead with it explicitly deferred: the gap is logged as an open item and the affected sections are labelled as assumptions.
3. Stop here for now.

## Agents and Order

1. **PMM Orchestrator** (`pmm-orchestrator`): Runs Start: assesses what exists and asks the six Start steps.
2. **Product Context Analyst** (`product-context-analyst`): Captures the product context and writes the Initiative Brief.
3. **Stakeholder Alignment Lead** (`stakeholder-alignment-lead`): Maps the stakeholders and approvers and agrees the Objectives & Success Criteria with them.
4. **PMM Orchestrator** (`pmm-orchestrator`): Writes the Context Gap Assessment and recommends which agents to activate next, and in what order.

Independent Reviewer (`independent-reviewer`) gives each draft a fresh-eyes critique before the PMM reviews it. Governance Check (`governance-check`) reviews every deliverable before the PMM approves it and stays the final gate (`references/playbooks/governance-review.md`). The Publisher (`pmm-publisher`) publishes only approved deliverables.

## Deliverables

| # | Deliverable | Owner agent | Contributors | Template |
|---|-------------|-------------|--------------|----------|
| 1 | Initiative Brief | Product Context Analyst (`product-context-analyst`) | PMM Orchestrator, Stakeholder Alignment Lead | `references/templates/01-intake-alignment/initiative-brief.md` |
| 2 | Objectives & Success Criteria | Stakeholder Alignment Lead (`stakeholder-alignment-lead`) | PMM Orchestrator | `references/templates/01-intake-alignment/objectives-success-criteria.md` |
| 3 | Stakeholder Map | Stakeholder Alignment Lead (`stakeholder-alignment-lead`) | — | `references/templates/01-intake-alignment/stakeholder-map.md` |
| 4 | Context Gap Assessment | PMM Orchestrator (`pmm-orchestrator`) | Product Context Analyst | `references/templates/01-intake-alignment/context-gap-assessment.md` |

## How the Stage Runs

1. **Read the board.** The PMM Orchestrator reads the PMM OS Board and `initiatives/<initiative-slug>/progress.yaml`, restates where the initiative stands, and checks the entry criteria.
2. **Ask.** The first agent asks its guided questions (at most 5), skipping anything a source or the progress file already answers.
3. **Draft.** Agents draft in the order above, from the templates. Every fact carries a source or is labelled as an assumption; every gap is a named TBD.
4. **Review.** The agent asks the second round of questions on the draft, the Independent Reviewer critiques it with fresh eyes, then Governance Check runs and lists what must be fixed.
5. **Approve.** The PMM approves, or asks for changes. Nothing moves on without explicit approval.
6. **Publish.** The Publisher publishes approved deliverables to the PMM's chosen destination, or says what happens instead when no connector is set up.
7. **Update the board.** Deliverable status, open items and links are written to the progress file, and the Orchestrator recommends the next action.

## Parallel Work and Workstreams

- Stakeholder Map and Objectives & Success Criteria can be drafted at the same time once the Initiative Brief is in review.
- The Context Gap Assessment is finished last: it reads the other three.
- Each chat or person owns one named workstream, reads the board first, and writes only its own part. "Status of <workstream>" works from any chat.

## Exit Criteria

- [ ] Initiative Brief, Objectives & Success Criteria and Stakeholder Map are approved by the PMM.
- [ ] Context Gap Assessment is approved, every Blocking gap has an owner, and stages left out of the path are marked skipped on the board.
- [ ] The PMM has approved the recommended stage path and the agents to activate.
- [ ] Open items for this stage are on the board with owners.

## Output and Informs

**Output:** A shared definition of the initiative that frames every downstream decision.

**Informs:** [Stage 02 Market Intelligence](stage-02-market-intelligence.md) · [Stage 03 Audience & ICP](stage-03-audience-icp.md)
