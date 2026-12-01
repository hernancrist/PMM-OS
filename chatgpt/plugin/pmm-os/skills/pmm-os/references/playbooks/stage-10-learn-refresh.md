# Skill: Stage 10 Learn & Refresh Playbook

> Market feedback, lessons learned, continuous improvement. Output: Updated knowledge that strengthens the next cycle of intelligence and strategy.

**Output Style:** Follow `references/playbooks/clear-output.md` for every response. Lead with the next action, number the steps, end with one next step.

**Guided Questions:** Every agent asks before it writes: one question at a time, short numbered options with the recommended one marked, at most 5 before a draft and a second round after it. Follow `references/playbooks/guided-questions.md`.

**Format:** Every deliverable uses its template in `references/templates/10-learn-refresh/` and the standard header in `references/docs/document-format.md`.

**Evidence:** Every fact carries a source or is labelled as an assumption. Follow `references/playbooks/evidence-and-claims.md`.

## Objective

Market feedback, lessons learned, continuous improvement.

## When to Use

- After the Results Readout, or after an agreed period of selling.

## Entry Criteria

- [ ] Results Readout is approved (Stage 09), or the PMM explicitly defers it and names the evidence to use instead.
- [ ] Win/loss evidence exists (interviews, CRM data or seller debriefs), or the Win/Loss Synthesis is marked deferred.

When an entry criterion is not met, the PMM Orchestrator names what is missing and asks the PMM:
1. Run the upstream deliverable first (recommended).
2. Go ahead with it explicitly deferred: the gap is logged as an open item and the affected sections are labelled as assumptions.
3. Stop here for now.

## Agents and Order

1. **Retrospective Facilitator** (`retrospective-facilitator`): Runs the retrospective and writes the Launch Retrospective.
2. **Win/Loss Analyst** (`win-loss-analyst`): Writes the Win/Loss Synthesis.
3. **Knowledge Curator** (`knowledge-curator`): Writes the Messaging Refresh Recommendations and updates the knowledge base.

Independent Reviewer (`independent-reviewer`) gives each draft a fresh-eyes critique before the PMM reviews it. Governance Check (`governance-check`) reviews every deliverable before the PMM approves it and stays the final gate (`references/playbooks/governance-review.md`). The Publisher (`pmm-publisher`) publishes only approved deliverables.

## Deliverables

| # | Deliverable | Owner agent | Contributors | Template |
|---|-------------|-------------|--------------|----------|
| 1 | Launch Retrospective | Retrospective Facilitator (`retrospective-facilitator`) | — | `references/templates/10-learn-refresh/launch-retrospective.md` |
| 2 | Win/Loss Synthesis | Win/Loss Analyst (`win-loss-analyst`) | — | `references/templates/10-learn-refresh/win-loss-synthesis.md` |
| 3 | Messaging Refresh Recommendations | Knowledge Curator (`knowledge-curator`) | Win/Loss Analyst | `references/templates/10-learn-refresh/messaging-refresh-recommendations.md` |

## How the Stage Runs

1. **Read the board.** The PMM Orchestrator reads the PMM OS Board and `initiatives/<initiative-slug>/progress.yaml`, restates where the initiative stands, and checks the entry criteria.
2. **Ask.** The first agent asks its guided questions (at most 5), skipping anything a source or the progress file already answers.
3. **Draft.** Agents draft in the order above, from the templates. Every fact carries a source or is labelled as an assumption; every gap is a named TBD.
4. **Review.** The agent asks the second round of questions on the draft, the Independent Reviewer critiques it with fresh eyes, then Governance Check runs and lists what must be fixed.
5. **Approve.** The PMM approves, or asks for changes. Nothing moves on without explicit approval.
6. **Publish.** The Publisher publishes approved deliverables to the PMM's chosen destination, or says what happens instead when no connector is set up.
7. **Update the board.** Deliverable status, open items and links are written to the progress file, and the Orchestrator recommends the next action.

## Parallel Work and Workstreams

- Launch Retrospective and Win/Loss Synthesis run in parallel.
- Messaging Refresh Recommendations follow both.
- Typical workstream name: "Learning".
- Each chat or person owns one named workstream, reads the board first, and writes only its own part. "Status of <workstream>" works from any chat.

## Exit Criteria

- [ ] All three deliverables are approved by the PMM, or marked deferred or skipped with a reason.
- [ ] Every action item has an owner and names where it lands in the next cycle.
- [ ] The PMM decides whether to start the next cycle at Stage 01.
- [ ] Open items for this stage are on the board with owners.

## Output and Informs

**Output:** Updated knowledge that strengthens the next cycle of intelligence and strategy.

**Informs:** [Stage 01 Intake & Alignment (next cycle of context)](stage-01-intake-alignment.md)
