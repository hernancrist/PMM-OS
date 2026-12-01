# Skill: Stage 06 GTM Strategy Playbook

> Market entry, channels, campaigns, launch planning. Output: An orchestrated plan that sets the scope for enablement and launch.

**Output Style:** Follow `references/playbooks/clear-output.md` for every response. Lead with the next action, number the steps, end with one next step.

**Guided Questions:** Every agent asks before it writes: one question at a time, short numbered options with the recommended one marked, at most 5 before a draft and a second round after it. Follow `references/playbooks/guided-questions.md`.

**Format:** Every deliverable uses its template in `references/templates/06-gtm-strategy/` and the standard header in `references/docs/document-format.md`.

**Evidence:** Every fact carries a source or is labelled as an assumption. Follow `references/playbooks/evidence-and-claims.md`.

## Objective

Market entry, channels, campaigns, launch planning.

## When to Use

- The initiative goes to market: a launch, an entry into a new segment, or a campaign.

## Entry Criteria

- [ ] Positioning Statement and Messaging House are approved (Stage 04).
- [ ] Offer Architecture is approved (Stage 05), or Stage 05 is explicitly deferred and the GTM Plan names the offer it assumes.

When an entry criterion is not met, the PMM Orchestrator names what is missing and asks the PMM:
1. Run the upstream deliverable first (recommended).
2. Go ahead with it explicitly deferred: the gap is logged as an open item and the affected sections are labelled as assumptions.
3. Stop here for now.

## Agents and Order

1. **GTM Strategist** (`gtm-strategist`): Writes the GTM Plan, then sets the Launch Tiering with the PMM.
2. **Channel Planner** (`channel-planner`): Writes the Channel Strategy from the GTM Plan and the Buyer Journey.
3. **Campaign Architect** (`campaign-architect`): Writes the Campaign Framework on top of the channels and messaging.
4. **Campaign Manager** (`campaign-manager`): Writes a Campaign Brief for each campaign in the framework and runs it to go-live.
5. **Social Media Marketing Manager** (`social-media-marketing-manager`): Writes the Social Media Plan from the channels, the campaigns and the Messaging House.
6. **Video Campaign Agent** (`video-campaign-agent`): Writes the Video Campaign Brief, the Video Reel Concept routes, the Video Reel Script and the Storyboard & Cut-Down Plan for each video campaign.

Independent Reviewer (`independent-reviewer`) gives each draft a fresh-eyes critique before the PMM reviews it. Governance Check (`governance-check`) reviews every deliverable before the PMM approves it and stays the final gate (`references/playbooks/governance-review.md`). The Publisher (`pmm-publisher`) publishes only approved deliverables.

## Deliverables

| # | Deliverable | Owner agent | Contributors | Template |
|---|-------------|-------------|--------------|----------|
| 1 | GTM Plan | GTM Strategist (`gtm-strategist`) | Channel Planner, Campaign Architect | `references/templates/06-gtm-strategy/gtm-plan.md` |
| 2 | Channel Strategy | Channel Planner (`channel-planner`) | — | `references/templates/06-gtm-strategy/channel-strategy.md` |
| 3 | Campaign Framework | Campaign Architect (`campaign-architect`) | — | `references/templates/06-gtm-strategy/campaign-framework.md` |
| 4 | Launch Tiering | GTM Strategist (`gtm-strategist`) | — | `references/templates/06-gtm-strategy/launch-tiering.md` |
| 5 | Campaign Brief | Campaign Manager (`campaign-manager`) | Campaign Architect | `references/templates/06-gtm-strategy/campaign-brief.md` |
| 6 | Social Media Plan | Social Media Marketing Manager (`social-media-marketing-manager`) | Campaign Manager | `references/templates/06-gtm-strategy/social-media-plan.md` |
| 7 | Video Campaign Brief | Video Campaign Agent (`video-campaign-agent`) | Campaign Manager | `references/templates/06-gtm-strategy/video-campaign-brief.md` |
| 8 | Video Reel Concept | Video Campaign Agent (`video-campaign-agent`) | — | `references/templates/06-gtm-strategy/video-reel-concept.md` |
| 9 | Video Reel Script | Video Campaign Agent (`video-campaign-agent`) | — | `references/templates/06-gtm-strategy/video-reel-script.md` |
| 10 | Storyboard & Cut-Down Plan | Video Campaign Agent (`video-campaign-agent`) | Social Media Marketing Manager | `references/templates/06-gtm-strategy/storyboard-cut-down-plan.md` |

## How the Stage Runs

1. **Read the board.** The PMM Orchestrator reads the PMM OS Board and `initiatives/<initiative-slug>/progress.yaml`, restates where the initiative stands, and checks the entry criteria.
2. **Ask.** The first agent asks its guided questions (at most 5), skipping anything a source or the progress file already answers.
3. **Draft.** Agents draft in the order above, from the templates. Every fact carries a source or is labelled as an assumption; every gap is a named TBD.
4. **Review.** The agent asks the second round of questions on the draft, the Independent Reviewer critiques it with fresh eyes, then Governance Check runs and lists what must be fixed.
5. **Approve.** The PMM approves, or asks for changes. Nothing moves on without explicit approval.
6. **Publish.** The Publisher publishes approved deliverables to the PMM's chosen destination, or says what happens instead when no connector is set up.
7. **Update the board.** Deliverable status, open items and links are written to the progress file, and the Orchestrator recommends the next action.

## Parallel Work and Workstreams

- Launch Tiering and Channel Strategy run in parallel once the GTM Plan is in review.
- Campaign Briefs, the Social Media Plan and the Video Campaign Brief run in parallel once the Campaign Framework is in review.
- Typical workstream name: "GTM".
- Each chat or person owns one named workstream, reads the board first, and writes only its own part. "Status of <workstream>" works from any chat.

## Exit Criteria

- [ ] GTM Plan and Launch Tiering are approved by the PMM.
- [ ] Channel Strategy and Campaign Framework are approved, or marked deferred or skipped with a reason.
- [ ] Each Campaign Brief and the Social Media Plan are approved, or marked deferred or skipped with a reason.
- [ ] Each video campaign's brief, concept, script and storyboard are approved, or marked deferred or skipped with a reason.
- [ ] The tier decision is recorded, so Stage 07 and Stage 08 know their scope.
- [ ] Open items for this stage are on the board with owners.

## Output and Informs

**Output:** An orchestrated plan that sets the scope for enablement and launch.

**Informs:** [Stage 07 Sales Enablement](stage-07-sales-enablement.md) · [Stage 08 Launch & Activation](stage-08-launch-activation.md)
