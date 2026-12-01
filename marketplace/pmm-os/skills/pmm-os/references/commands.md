# PMM OS commands

Every command, one section each. In Claude Code each one is `/pmm-os:<command>`; everywhere else the PMM says the same thing in plain words.

<a id="assets"></a>

## /pmm-os:assets

Write the assets a campaign needs, on the approved message and in the approved voice.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

### Usage

```
/pmm-os:assets
/pmm-os:assets --campaign "<campaign name>"
/pmm-os:assets --asset one-pager
```

In a chat, "write the landing page" or "draft the launch emails" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--campaign` | No | The Campaign Brief whose asset list to write |
| `--asset` | No | One asset type only: `landing-page`, `email`, `one-pager`, `social` |

### What It Does

1. Reads the Messaging House and the Campaign Brief (or the Campaign Framework)
2. Asks the Content & Asset Writer's guided questions: asset, audience, versions, call to action
3. Drafts each asset as a Claude doc; in Claude Code and Cursor, a file in the stage's `assets/` folder
4. Sends each asset through the Brand Voice Editor, then Governance Check, before the PMM approves it

### Rules

1. Every claim comes from the Messaging House with its source. No invented statistics, customers or testimonials.

### Agents

- `references/agents/content-asset-writer.md`: the assets
- `references/agents/brand-voice-editor.md`: the voice check

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands

<a id="audience"></a>

## /pmm-os:audience

Run Stage 03 Audience & ICP: segmentation, personas, buying committees, buyer journeys.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`. **Format:** `references/docs/document-format.md`.

### Usage

```
/pmm-os:audience
/pmm-os:audience --initiative <slug>
/pmm-os:audience --deliverable icp-definition
```

In a chat, "start audience & icp" or "do stage 3" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `icp-definition`, `persona-profiles`, `buying-committee-map`, `buyer-journey` |

### Deliverables

| Deliverable | Template | Saved as |
|-------------|----------|----------|
| ICP Definition | `references/templates/03-audience-icp/icp-definition.md` | `initiatives/<slug>/03-audience-icp/icp-definition.md` |
| Persona Profiles | `references/templates/03-audience-icp/persona-profiles.md` | `initiatives/<slug>/03-audience-icp/persona-profiles.md` |
| Buying Committee Map | `references/templates/03-audience-icp/buying-committee-map.md` | `initiatives/<slug>/03-audience-icp/buying-committee-map.md` |
| Buyer Journey | `references/templates/03-audience-icp/buyer-journey.md` | `initiatives/<slug>/03-audience-icp/buyer-journey.md` |

**Output:** A clear target audience that shapes value propositions and messaging.

**Reads:** approved deliverables from 01, 02. **Informs:** 04, 05.

### What It Does

1. Reads `progress.yaml` and the approved deliverables this stage builds on; offers any open items due at this stage
2. Says which deliverables it will make, in order, and about how long each takes
3. For each deliverable, the agent asks its guided questions (at most 5), drafts it, then asks a second round
4. Marks every gap as a named TBD and records it in `open_items`; sources every claim or labels it an assumption
5. Shows the draft for review; on the PMM's approval, runs Governance Check, then offers `/pmm-os:publish`

Can run in parallel with 02 Market Intelligence once 01 is done. It reads 02's deliverables when they are approved.

### Agents

- `references/agents/icp-strategist.md` (ICP Strategist): ICP Definition and Buying Committee Map, and flags missing ICP and competitive information
- `references/agents/persona-researcher.md` (Persona Researcher): Persona Profiles; contributes the persona view to the Buying Committee Map
- `references/agents/buyer-journey-designer.md` (Buyer Journey Designer): Buyer Journey
- `references/agents/governance-check.md` (Governance Check): checks each deliverable before approval

### Approval

Each deliverable stays a Draft until the PMM approves it. Nothing is published until the PMM approves the publish plan.

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:next`: the next recommended step

<a id="board"></a>

## /pmm-os:board

Show the PMM OS Board: Start and the 10 stages, each with its status and numbers, open items, workstreams, and connectors.

**Output Style:** Follow `references/playbooks/clear-output.md`.

### Usage

```
/pmm-os:board
/pmm-os:board --initiative <slug>
/pmm-os:board --compact
```

In a chat, reply `board`.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--compact` | No | The short board for a phone |

### Where the Board Lives

| Platform | The board |
|----------|-----------|
| Claude (web, desktop, mobile) | A live page built from `assets/pmm-os-board.txt` that Claude keeps up to date. It has Stages, Documents, Workstreams and Connected views |
| Claude Code, Cursor | Text, from `initiatives/<slug>/progress.yaml` |
| ChatGPT | Text, from the conversation |

### What It Does

1. In Claude: opens the board page, or creates it on the first use, and updates it from the current state
2. Elsewhere: prints the board (`references/playbooks/guided-workflow.md` → "The Status Board")
3. Ends with the open question, if one is waiting, and its quick replies

### Rules

1. The numbers come from `progress.yaml` or the board, never from memory.
2. Each chat writes only its own workstream's part of the board (`references/playbooks/multi-chat.md`).
3. Never say the board is updated unless the write succeeded.

### Agent

Uses `references/agents/board-keeper.md`, with `references/agents/pmm-orchestrator.md` for the next step

<a id="campaign"></a>

## /pmm-os:campaign

Run one campaign from brief to go-live. The Campaign Architect designs the Campaign Framework; this command runs each campaign in it.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

### Usage

```
/pmm-os:campaign
/pmm-os:campaign --campaign "<campaign name>"
```

In a chat, "run the launch email campaign" or "brief the webinar" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--campaign` | No | The campaign to run, by name (defaults to the next one in the Campaign Framework) |

### What It Does

1. Reads the Campaign Framework, Channel Strategy and Messaging House
2. Asks the Campaign Manager's guided questions: which campaign, type, go-live, budget owner, assets
3. Drafts the Campaign Brief from `references/templates/06-gtm-strategy/campaign-brief.md`
4. Lines up the assets with the Content & Asset Writer and the Social Media Marketing Manager, each through the Brand Voice Editor
5. Adds the campaign to the Campaign Tracker and brings the go-live decision to its named decision maker

### Rules

1. Budgets and dates come from the PMM or the named budget owner, or stay named TBDs.
2. Nothing goes live without the named decision maker's go.

### Agents

- `references/agents/campaign-manager.md`: Campaign Brief and the run to go-live
- `references/agents/campaign-architect.md`: the Campaign Framework the campaign comes from

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands

<a id="campaigns"></a>

## /pmm-os:campaigns

Show the Campaign Tracker, or update it with new results. It covers every campaign type: email, paid, social, video, content, events, webinars, ABM, PR and partner.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

### Usage

```
/pmm-os:campaigns
/pmm-os:campaigns --type webinar
/pmm-os:campaigns --update
```

In a chat, "how are the campaigns doing?" or "update the tracker" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--type` | No | One campaign type only: `email`, `paid`, `social`, `video`, `content`, `event`, `webinar`, `abm`, `pr`, `partner` |
| `--update` | No | Read new results from connected tools or the exports you share |

### What It Does

1. In Claude, opens the tracker page (a live page with a shared database), or creates it on first use from `references/templates/09-measure-optimize/campaign-tracker.md`
2. Elsewhere, shows the tracker from `initiatives/<slug>/09-measure-optimize/campaign-tracker.md`
3. With `--update`, reads results with their source and date; a campaign without data shows "Not measured" and why
4. Lists the decisions campaigns need, each with an owner

### Rules

1. Every result names its data source and the date read. No estimates.
2. Pausing, extending or moving budget is the PMM's and the budget owner's decision.

### Agents

- `references/agents/campaign-tracker.md`: the Campaign Tracker
- `references/agents/campaign-manager.md`: campaign rows and decisions

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands

<a id="cleanup"></a>

## /pmm-os:cleanup

Clean version history out of deliverables, and the pages published from them, so they show the current state only.

**Output Style:** Follow `references/playbooks/clear-output.md`.

### Usage

```
/pmm-os:cleanup
/pmm-os:cleanup --dry-run
/pmm-os:cleanup --published
```

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--published` | No | Also republish cleaned deliverables to their pages, in place, after approval |
| `--dry-run` | No | List proposed changes only; edit nothing |

### What Gets Removed

- Version banners, old TL;DRs and history blocks (one TL;DR stays)
- Change narratives: "was X, now Y", "replaces the old"
- Retired items, using the document's own markers (Deferred items stay)
- Disposition tags: New, Updated, Revised, Amended (amended wording applied first)
- Version tokens in prose; vague TBDs rewritten to name what is undecided

Nothing new is added. Full rules: `references/playbooks/doc-hygiene.md`.

### Approval

The cleaned content and the list of removed items are shown first. Published pages change only after you approve, and are updated in place. Nothing is deleted.

### Agent

Uses `references/agents/doc-librarian.md` to clean the deliverables, and `references/agents/pmm-publisher.md` to republish them.

<a id="connectors"></a>

## /pmm-os:connectors

Show each connector, its status in this session, and what happens without it.

**Output Style:** Follow `references/playbooks/clear-output.md`.

### Usage

```
/pmm-os:connectors
```

In a chat, reply `connectors`.

### Output

```
connectors
✓ Claude docs · connected
✓ Google Drive · connected
○ Notion · not connected
   I give you Markdown to paste.
– Confluence · not used
○ Web search · not checked
```

| Connector | Used for | Without it |
|-----------|----------|------------|
| Claude docs and artifacts | Deliverables as docs and pages (default) | Markdown files outside Claude |
| Google Docs / Drive | Reading sources; publishing | Upload files; a file to import |
| Notion | Reading sources; publishing | Markdown to paste |
| Confluence | Reading sources; publishing | Each page's content to paste |
| Web search | Market and competitor research with sources | Works only from your sources, and says so |

### Rules

1. A connector is `connected` only when its tool is in this session. Otherwise `not connected`, `not used` or `not checked`.
2. A missing connector never blocks.
3. To connect one: `references/docs/connectors.md`.

### Agent

Uses `references/agents/connector-setup-guide.md`, which also walks you through connecting one, step by step

<a id="critique"></a>

## /pmm-os:critique

Run the Independent Reviewer on a draft: an unprimed reader's findings, by severity, before you review it.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

### Usage

```
/pmm-os:critique
/pmm-os:critique --deliverable messaging-house
/pmm-os:critique --stage 04
```

In a chat, "critique this draft" or "give it a fresh read" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | The draft to critique (defaults to the one in review) |
| `--stage` | No | Critique every draft in a stage |

### What It Does

1. Starts a fresh reader that never saw the drafting: a separate subagent in Claude Code, or a new chat from one prompt in Claude and ChatGPT
2. Gives it the draft, the deliverables in its "Builds on" line and its template, and nothing else
3. Returns findings by severity, each marked introduced or inherited, and a verdict
4. Labels the review honestly: Independent review, Same-chat review or Not reviewed
5. At most three rounds on one draft, then the PMM decides what remains

### Rules

1. The critique changes nothing and approves nothing.
2. Governance Check runs after it and stays the final gate.

### Agents

- `references/agents/independent-reviewer.md`: the critique
- `references/agents/governance-check.md`: the final check after it

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands

<a id="dashboard"></a>

## /pmm-os:dashboard

Build the live performance dashboard as a Claude page, or refresh it with new data. Every metric without data shows an honest empty state.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

### Usage

```
/pmm-os:dashboard
/pmm-os:dashboard --refresh
```

In a chat, "build the dashboard" or "refresh the numbers" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--refresh` | No | Read the latest data into the existing dashboard |

### What It Does

1. Reads the approved Performance Dashboard Spec and KPI Framework, and the Campaign Tracker when the spec includes campaigns
2. Asks the Dashboard Builder's guided questions: data source, refresh, who sees it
3. Builds the dashboard as a Claude page (artifact); in Claude Code and Cursor, an HTML file in `initiatives/<slug>/09-measure-optimize/`
4. Shows each metric's source and date; a metric without data keeps its place with a note saying why

### Rules

1. No sample, demo or estimated numbers, ever.
2. The dashboard is shared only after the PMM approves it.

### Agents

- `references/agents/dashboard-builder.md`: the live dashboard
- `references/agents/performance-analyst.md`: the Performance Dashboard Spec and KPI Framework it follows

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands

<a id="decisions"></a>

## /pmm-os:decisions

Show what was decided and what is still open, and settle the items due at this stage.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

### Usage

```
/pmm-os:decisions
/pmm-os:decisions --due
/pmm-os:decisions --add
```

In a chat, "what have we decided?" or "log this decision" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--due` | No | Only the open items due at the current stage |
| `--add` | No | Log a decision, TBD or assumption |

### What It Does

1. Reads the decisions and open items from progress (or the board)
2. Lists decisions with who decided and when, then open items with owner and revisit stage, due items first
3. With `--add`, asks the Decision & Open-Items Logger's questions: kind, owner, revisit stage
4. Entering Stage 08, asks the PMM to decide each open item: resolve now, or accept the risk

### Rules

1. Only the PMM or a named approver decides. An accepted risk records who accepted it and when.

### Agent

- `references/agents/decision-logger.md`: the decision log and open items

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands

<a id="deck"></a>

## /pmm-os:deck

Turn the approved Pitch Narrative and Messaging House into slides: one message per slide, speaker notes, every claim from an approved source.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

### Usage

```
/pmm-os:deck
/pmm-os:deck --type launch-internal
```

In a chat, "make the pitch deck" or "build the launch kickoff slides" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--type` | No | `pitch` (sales pitch deck, default), `launch-internal` (kickoff), `launch-customer` (customer-facing launch) |

### What It Does

1. Reads the approved Pitch Narrative and Messaging House (and the battlecards or the Execution Timeline, by deck type)
2. Asks the Presentation Designer's guided questions: deck type, length, design, speaker notes
3. Builds the deck as Claude slides; in Claude Code and Cursor, a slide-by-slide outline in `initiatives/<slug>/`
4. Independent Reviewer critiques it; Governance Check checks the claims before the PMM approves it

### Rules

1. No stock customer logos, invented quotes or sample numbers. An empty proof slot stays a bracketed placeholder.

### Agents

- `references/agents/presentation-designer.md`: the deck
- `references/agents/pitch-narrative-designer.md`: the Pitch Narrative the deck follows

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands

<a id="dependencies"></a>

## /pmm-os:dependencies

Show the cross-team dependencies, blocking ones first, and draft the asks to send.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

### Usage

```
/pmm-os:dependencies
/pmm-os:dependencies --blocking
```

In a chat, "what are we waiting on?" or "what do we need from legal?" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--blocking` | No | Only dependencies that block the next stage |

### What It Does

1. Reads the dependency list from progress (or the board)
2. Lists each with team, owner, needed by, what it blocks and status
3. Drafts a short ask for each blocking item, for the PMM to send

### Rules

1. PMM OS never contacts other teams. The PMM sends every ask.
2. A dependency is marked met only when the PMM confirms it.

### Agent

- `references/agents/dependency-tracker.md`: the dependency list

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands

<a id="discovery"></a>

## /pmm-os:discovery

Plan the customer discovery for Stage 02: what to learn, from whom, with which methods, and the guide researchers use in each session.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

### Usage

```
/pmm-os:discovery
/pmm-os:discovery --deliverable interview-guide
```

In a chat, "plan the customer interviews" or "we need win/loss calls" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `discovery-plan`, `interview-guide` |

### What It Does

1. Reads progress, the Initiative Brief and the Context Gap Assessment
2. Asks the Discovery Researcher's guided questions: the decisions to inform, methods, participants, recruiting, quote handling
3. Drafts the Discovery Plan, then the Interview Guide, each from its template in `references/templates/02-market-intelligence/`
4. After fieldwork, hands the verbatim session notes to the Customer Insights Agent for the Customer Insight Synthesis
5. Shows each draft for review; Independent Reviewer and Governance Check run before the PMM approves

### Rules

1. Participants, sample sizes and dates come from the PMM; nothing is invented.
2. PMM OS never contacts participants. The PMM or the team sends every invitation.

### Agents

- `references/agents/discovery-researcher.md`: Discovery Plan and Interview Guide
- `references/agents/customer-insights-agent.md`: the Customer Insight Synthesis from the session notes

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands

<a id="docs"></a>

## /pmm-os:docs

List every document in the initiative, under its stage, with its status and link.

**Output Style:** Follow `references/playbooks/clear-output.md`.

### Usage

```
/pmm-os:docs
/pmm-os:docs --initiative <slug>
/pmm-os:docs --stage 04
```

In a chat, reply `docs`, or `stage <nn>` for one stage.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--stage` | No | One stage only, by number |

### Output

```
docs · [Initiative]

01 Intake & Alignment
✓ Initiative Brief · published · [link]
✓ Stakeholder Map · approved · [file]

04 Positioning & Messaging
✓ Positioning Statement · approved · [file]
● Messaging House · in review · [link]
○ Value Proposition Framework
```

Marks: ✓ approved or published · ● in progress or in review · ○ not started · – skipped · deferred items show the word "deferred".

### What It Does

1. Reads the deliverables from `progress.yaml` (or the board)
2. Lists them in stage order, one per line, with status and link or file name
3. Leaves out stages not on the initiative's path

### Agent

Uses `references/agents/doc-librarian.md`

<a id="enablement"></a>

## /pmm-os:enablement

Run Stage 07 Sales Enablement: battlecards, pitch narratives, objection handling, commercial assets.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`. **Format:** `references/docs/document-format.md`.

### Usage

```
/pmm-os:enablement
/pmm-os:enablement --initiative <slug>
/pmm-os:enablement --deliverable competitive-battlecards
```

In a chat, "start sales enablement" or "do stage 7" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `competitive-battlecards`, `pitch-narrative`, `objection-handling-guide`, `discovery-questions` |

### Deliverables

| Deliverable | Template | Saved as |
|-------------|----------|----------|
| Competitive Battlecards | `references/templates/07-sales-enablement/competitive-battlecards.md` | `initiatives/<slug>/07-sales-enablement/competitive-battlecards.md` |
| Pitch Narrative | `references/templates/07-sales-enablement/pitch-narrative.md` | `initiatives/<slug>/07-sales-enablement/pitch-narrative.md` |
| Objection Handling Guide | `references/templates/07-sales-enablement/objection-handling-guide.md` | `initiatives/<slug>/07-sales-enablement/objection-handling-guide.md` |
| Discovery Questions | `references/templates/07-sales-enablement/discovery-questions.md` | `initiatives/<slug>/07-sales-enablement/discovery-questions.md` |

**Output:** Field-ready materials that carry the narrative into customer conversations.

**Reads:** approved deliverables from 04 (approved positioning and messaging), 05, 06. **Informs:** 08, 09.

### What It Does

1. Reads `progress.yaml` and the approved deliverables this stage builds on; offers any open items due at this stage
2. Says which deliverables it will make, in order, and about how long each takes
3. For each deliverable, the agent asks its guided questions (at most 5), drafts it, then asks a second round
4. Marks every gap as a named TBD and records it in `open_items`; sources every claim or labels it an assumption
5. Shows the draft for review; on the PMM's approval, runs Governance Check, then offers `/pmm-os:publish`

Competitive Battlecards are offered as a page (artifact) as well as a document. Can run in parallel with 08 preparation once 06 is done.

### Agents

- `references/agents/sales-enablement-agent.md` (Sales Enablement Agent): leads the stage; Objection Handling Guide and Discovery Questions
- `references/agents/battlecard-writer.md` (Battlecard Writer): Competitive Battlecards
- `references/agents/pitch-narrative-designer.md` (Pitch Narrative Designer): Pitch Narrative; the Presentation Designer turns it into the deck (`/pmm-os:deck`)
- `references/agents/governance-check.md` (Governance Check): checks each deliverable before approval

### Approval

Each deliverable stays a Draft until the PMM approves it. Nothing is published until the PMM approves the publish plan.

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:next`: the next recommended step

<a id="gtm"></a>

## /pmm-os:gtm

Run Stage 06 GTM Strategy: market entry, channels, campaigns, launch planning.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`. **Format:** `references/docs/document-format.md`.

### Usage

```
/pmm-os:gtm
/pmm-os:gtm --initiative <slug>
/pmm-os:gtm --deliverable gtm-plan
```

In a chat, "start gtm strategy" or "do stage 6" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `gtm-plan`, `channel-strategy`, `campaign-framework`, `launch-tiering`, `campaign-brief`, `social-media-plan`, `video-campaign-brief`, `video-reel-concept`, `video-reel-script`, `storyboard-cut-down-plan` |

### Deliverables

| Deliverable | Template | Saved as |
|-------------|----------|----------|
| GTM Plan | `references/templates/06-gtm-strategy/gtm-plan.md` | `initiatives/<slug>/06-gtm-strategy/gtm-plan.md` |
| Channel Strategy | `references/templates/06-gtm-strategy/channel-strategy.md` | `initiatives/<slug>/06-gtm-strategy/channel-strategy.md` |
| Campaign Framework | `references/templates/06-gtm-strategy/campaign-framework.md` | `initiatives/<slug>/06-gtm-strategy/campaign-framework.md` |
| Launch Tiering | `references/templates/06-gtm-strategy/launch-tiering.md` | `initiatives/<slug>/06-gtm-strategy/launch-tiering.md` |
| Campaign Brief | `references/templates/06-gtm-strategy/campaign-brief.md` | `initiatives/<slug>/06-gtm-strategy/campaign-brief.md` |
| Social Media Plan | `references/templates/06-gtm-strategy/social-media-plan.md` | `initiatives/<slug>/06-gtm-strategy/social-media-plan.md` |
| Video Campaign Brief | `references/templates/06-gtm-strategy/video-campaign-brief.md` | `initiatives/<slug>/06-gtm-strategy/video-campaign-brief.md` |
| Video Reel Concept | `references/templates/06-gtm-strategy/video-reel-concept.md` | `initiatives/<slug>/06-gtm-strategy/video-reel-concept.md` |
| Video Reel Script | `references/templates/06-gtm-strategy/video-reel-script.md` | `initiatives/<slug>/06-gtm-strategy/video-reel-script.md` |
| Storyboard & Cut-Down Plan | `references/templates/06-gtm-strategy/storyboard-cut-down-plan.md` | `initiatives/<slug>/06-gtm-strategy/storyboard-cut-down-plan.md` |

**Output:** An orchestrated plan that sets the scope for enablement and launch.

**Reads:** approved deliverables from 04, 05. **Informs:** 07, 08.

### What It Does

1. Reads `progress.yaml` and the approved deliverables this stage builds on; offers any open items due at this stage
2. Says which deliverables it will make, in order, and about how long each takes
3. For each deliverable, the agent asks its guided questions (at most 5), drafts it, then asks a second round
4. Marks every gap as a named TBD and records it in `open_items`; sources every claim or labels it an assumption
5. Shows the draft for review; on the PMM's approval, runs Governance Check, then offers `/pmm-os:publish`

After this stage, 07 Sales Enablement and 08 Launch & Activation preparation can run in parallel.

### Agents

- `references/agents/gtm-strategist.md` (GTM Strategist): GTM Plan and Launch Tiering, and maps the required GTM deliverables
- `references/agents/channel-planner.md` (Channel Planner): Channel Strategy
- `references/agents/campaign-architect.md` (Campaign Architect): Campaign Framework
- `references/agents/campaign-manager.md` (Campaign Manager): a Campaign Brief per campaign (also `/pmm-os:campaign`)
- `references/agents/social-media-marketing-manager.md` (Social Media Marketing Manager): Social Media Plan (also `/pmm-os:social`)
- `references/agents/video-campaign-agent.md` (Video Campaign Agent): Video Campaign Brief, Video Reel Concept, Video Reel Script, Storyboard & Cut-Down Plan (also `/pmm-os:video-campaign`, `/pmm-os:reel-concept`, `/pmm-os:reel-script`, `/pmm-os:storyboard`)
- `references/agents/governance-check.md` (Governance Check): checks each deliverable before approval

### Approval

Each deliverable stays a Draft until the PMM approves it. Nothing is published until the PMM approves the publish plan.

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:next`: the next recommended step

<a id="guide"></a>

## /pmm-os:guide

Start or resume guided mode. The PMM Orchestrator assesses the current state of an initiative, identifies missing information, and recommends the next action.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

### Usage

```
/pmm-os:guide
/pmm-os:guide --initiative <slug>
/pmm-os:guide <stage>
/pmm-os:guide --skip [<deliverable|stage>]
```

In a chat, "start PMM OS", "help me with a launch" or "where are we?" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug. Without it, resumes the current initiative, or starts a new one |
| `<stage>` | No | Jump to a stage: `intake`, `intelligence`, `audience`, `positioning`, `pricing`, `gtm`, `enablement`, `launch`, `measure`, `learn` |
| `--skip` | No | Skip the current (or named) deliverable or stage; records `skip_reason` |

### Starting Scenarios

On a new initiative, Start step 1 offers:

1. **Launch a New B2B SaaS Product**: the full path, 01 → 10
2. **Reposition Against a New Competitor**: recommended path 02 → 04 → 07
3. **Improve Sales Enablement**: recommended path 07 → 03 → 04 → 07: audit existing assets, personas, persona-specific messaging, battlecards
4. **Something else**: the Orchestrator recommends a path

Every path is a recommendation. The PMM can change it.

### What It Does

1. Loads or creates `initiatives/<slug>/progress.yaml` (or the PMM OS Board in Claude)
2. Finds deliverables that already exist and marks them, instead of recreating them
3. On a new initiative, runs Start: six short questions, then the playback the PMM accepts
4. Shows the board: where the PMM is, the counts, each stage
5. Recommends the next action and the agents to activate
6. Runs each deliverable through its agent, with guided questions before and after the draft
7. Records anything missing as an open item, and keeps going
8. Runs Governance Check before approval, and offers publishing after

### Missing Information? Keep Going

Say "I don't have this yet" or reply `later`. The Orchestrator asks one short question (what is missing, who can provide it, which stage to revisit by), records an open item, and moves on. Deliverables are still written, with each gap as a named TBD. Before Launch, the PMM decides each open item: resolve now, or accept the risk.

Still hard stops: nothing publishes without the PMM's approval; Governance Check runs before publish; no invented data.

### Parallel Stages

After 01, stages 02 and 03 can run in parallel. After 06, stages 07 and 08 preparation can run in parallel. The Orchestrator offers once to split them into named workstreams (`references/playbooks/multi-chat.md`).

### Agent

Uses `references/agents/pmm-orchestrator.md`. Activates the stage agents as each stage needs them.

### See Also

- `/pmm-os:status`, `/pmm-os:board`: where the initiative stands
- `/pmm-os:next`: do the next step
- `references/playbooks/guided-workflow.md`: the full playbook

<a id="handover"></a>

## /pmm-os:handover

Write the handover the next session or workstream starts from.

**Output Style:** Follow `references/playbooks/clear-output.md`.

### Usage

```
/pmm-os:handover
/pmm-os:handover --initiative <slug>
/pmm-os:handover --workstream "Enablement"
```

In a chat, "hand this over" or "I'm stopping for today" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--workstream` | No | The workstream to hand over, by its name or id |

### With a Board (Claude)

1. Writes `handover/<workstream id>`: the goal, the stages and deliverables it owns, the inputs, the rules, the steps left, the decisions made, how to report.
2. Writes `workstreams/<id>`, so the board shows the row.
3. Gives the PMM the board link and the one prompt that starts the workstream, once, in one block.
4. Makes a file only when the next chat cannot read the board.

### Without a Board (Claude Code, Cursor, ChatGPT)

1. Checks the deliverables, approvals and links against `progress.yaml`
2. Writes `initiatives/<slug>/HANDOVER.md`: objective, where it stands, what was verified, left to do, open decisions, open items, where things are, next action
3. Ends with the resume line: "Read `initiatives/<slug>/HANDOVER.md` and start from its next action."

In ChatGPT, the handover is given as text to paste into the next chat.

### Agent

Uses `references/agents/workstream-coordinator.md`

### Skill Reference

`references/playbooks/session-handover.md` and `references/playbooks/multi-chat.md`

<a id="intake"></a>

## /pmm-os:intake

Run Stage 01 Intake & Alignment: business objectives, product context, stakeholder alignment.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`. **Format:** `references/docs/document-format.md`.

### Usage

```
/pmm-os:intake
/pmm-os:intake --initiative <slug>
/pmm-os:intake --deliverable initiative-brief
```

In a chat, "start intake & alignment" or "do stage 1" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `initiative-brief`, `objectives-success-criteria`, `stakeholder-map`, `context-gap-assessment` |

### Deliverables

| Deliverable | Template | Saved as |
|-------------|----------|----------|
| Initiative Brief | `references/templates/01-intake-alignment/initiative-brief.md` | `initiatives/<slug>/01-intake-alignment/initiative-brief.md` |
| Objectives & Success Criteria | `references/templates/01-intake-alignment/objectives-success-criteria.md` | `initiatives/<slug>/01-intake-alignment/objectives-success-criteria.md` |
| Stakeholder Map | `references/templates/01-intake-alignment/stakeholder-map.md` | `initiatives/<slug>/01-intake-alignment/stakeholder-map.md` |
| Context Gap Assessment | `references/templates/01-intake-alignment/context-gap-assessment.md` | `initiatives/<slug>/01-intake-alignment/context-gap-assessment.md` |

**Output:** A shared definition of the initiative that frames every downstream decision.

**Reads:** approved deliverables from Start (and the PMM's sources). **Informs:** 02, 03.

### What It Does

1. Reads `progress.yaml` and the approved deliverables this stage builds on; offers any open items due at this stage
2. Says which deliverables it will make, in order, and about how long each takes
3. For each deliverable, the agent asks its guided questions (at most 5), drafts it, then asks a second round
4. Marks every gap as a named TBD and records it in `open_items`; sources every claim or labels it an assumption
5. Shows the draft for review; on the PMM's approval, runs Governance Check, then offers `/pmm-os:publish`

After this stage, 02 Market Intelligence and 03 Audience & ICP can run in parallel.

### Agents

- `references/agents/pmm-orchestrator.md` (PMM Orchestrator): leads the stage, runs Start if it has not run, and writes the Context Gap Assessment
- `references/agents/stakeholder-alignment-lead.md` (Stakeholder Alignment Lead): Objectives & Success Criteria and the Stakeholder Map
- `references/agents/product-context-analyst.md` (Product Context Analyst): Initiative Brief
- `references/agents/governance-check.md` (Governance Check): checks each deliverable before approval

### Approval

Each deliverable stays a Draft until the PMM approves it. Nothing is published until the PMM approves the publish plan.

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:next`: the next recommended step

<a id="intelligence"></a>

## /pmm-os:intelligence

Run Stage 02 Market Intelligence: competitive research, market trends, customer insights.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`. **Format:** `references/docs/document-format.md`.

### Usage

```
/pmm-os:intelligence
/pmm-os:intelligence --initiative <slug>
/pmm-os:intelligence --deliverable market-landscape
```

In a chat, "start market intelligence" or "do stage 2" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `market-landscape`, `competitor-profiles`, `discovery-plan`, `interview-guide`, `customer-insight-synthesis`, `trend-brief` |

### Deliverables

| Deliverable | Template | Saved as |
|-------------|----------|----------|
| Market Landscape | `references/templates/02-market-intelligence/market-landscape.md` | `initiatives/<slug>/02-market-intelligence/market-landscape.md` |
| Competitor Profiles | `references/templates/02-market-intelligence/competitor-profiles.md` | `initiatives/<slug>/02-market-intelligence/competitor-profiles.md` |
| Discovery Plan | `references/templates/02-market-intelligence/discovery-plan.md` | `initiatives/<slug>/02-market-intelligence/discovery-plan.md` |
| Interview Guide | `references/templates/02-market-intelligence/interview-guide.md` | `initiatives/<slug>/02-market-intelligence/interview-guide.md` |
| Customer Insight Synthesis | `references/templates/02-market-intelligence/customer-insight-synthesis.md` | `initiatives/<slug>/02-market-intelligence/customer-insight-synthesis.md` |
| Trend Brief | `references/templates/02-market-intelligence/trend-brief.md` | `initiatives/<slug>/02-market-intelligence/trend-brief.md` |

**Output:** Structured evidence that informs audience definition and positioning.

**Reads:** approved deliverables from 01. **Informs:** 03, 04.

### What It Does

1. Reads `progress.yaml` and the approved deliverables this stage builds on; offers any open items due at this stage
2. Says which deliverables it will make, in order, and about how long each takes
3. For each deliverable, the agent asks its guided questions (at most 5), drafts it, then asks a second round
4. Marks every gap as a named TBD and records it in `open_items`; sources every claim or labels it an assumption
5. Shows the draft for review; on the PMM's approval, runs Governance Check, then offers `/pmm-os:publish`

Can run in parallel with 03 Audience & ICP once 01 is done.

### Agents

- `references/agents/market-research-analyst.md` (Market Research Analyst): Market Landscape and Trend Brief
- `references/agents/competitive-intelligence-analyst.md` (Competitive Intelligence Analyst): the competitive analysis and the Competitor Profiles
- `references/agents/discovery-researcher.md` (Discovery Researcher): Discovery Plan and Interview Guide (also `/pmm-os:discovery`)
- `references/agents/customer-insights-agent.md` (Customer Insights Agent): Customer Insight Synthesis
- `references/agents/governance-check.md` (Governance Check): checks each deliverable before approval

### Approval

Each deliverable stays a Draft until the PMM approves it. Nothing is published until the PMM approves the publish plan.

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:next`: the next recommended step

<a id="launch"></a>

## /pmm-os:launch

Run Stage 08 Launch & Activation: readiness assessments, execution planning, communications.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`. **Format:** `references/docs/document-format.md`.

### Usage

```
/pmm-os:launch
/pmm-os:launch --initiative <slug>
/pmm-os:launch --deliverable launch-readiness-checklist
```

In a chat, "start launch & activation" or "do stage 8" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `launch-readiness-checklist`, `execution-timeline`, `internal-comms`, `external-announcement-draft`, `content-calendar` |

### Deliverables

| Deliverable | Template | Saved as |
|-------------|----------|----------|
| Launch Readiness Checklist | `references/templates/08-launch-activation/launch-readiness-checklist.md` | `initiatives/<slug>/08-launch-activation/launch-readiness-checklist.md` |
| Execution Timeline | `references/templates/08-launch-activation/execution-timeline.md` | `initiatives/<slug>/08-launch-activation/execution-timeline.md` |
| Internal Comms | `references/templates/08-launch-activation/internal-comms.md` | `initiatives/<slug>/08-launch-activation/internal-comms.md` |
| External Announcement Draft | `references/templates/08-launch-activation/external-announcement-draft.md` | `initiatives/<slug>/08-launch-activation/external-announcement-draft.md` |
| Content Calendar | `references/templates/08-launch-activation/content-calendar.md` | `initiatives/<slug>/08-launch-activation/content-calendar.md` |

**Output:** A coordinated market moment with clear owners and review gates.

**Reads:** approved deliverables from 06, 07. **Informs:** 09, 10.

### What It Does

1. Reads `progress.yaml` and the approved deliverables this stage builds on; offers any open items due at this stage
2. Says which deliverables it will make, in order, and about how long each takes
3. For each deliverable, the agent asks its guided questions (at most 5), drafts it, then asks a second round
4. Marks every gap as a named TBD and records it in `open_items`; sources every claim or labels it an assumption
5. Shows the draft for review; on the PMM's approval, runs Governance Check, then offers `/pmm-os:publish`

Entering this stage, the PMM decides each open item: resolve now, or carry it forward as an accepted risk. The External Announcement Draft is a draft: nothing is sent or published without the PMM's approval.

### Agents

- `references/agents/launch-manager.md` (Launch Manager): leads the stage; Execution Timeline
- `references/agents/readiness-assessor.md` (Readiness Assessor): Launch Readiness Checklist
- `references/agents/communications-lead.md` (Communications Lead): Internal Comms and External Announcement Draft
- `references/agents/social-media-marketing-manager.md` (Social Media Marketing Manager): Content Calendar
- `references/agents/campaign-manager.md` (Campaign Manager): takes each campaign through setup, approvals and go-live
- `references/agents/governance-check.md` (Governance Check): checks each deliverable before approval

### Approval

Each deliverable stays a Draft until the PMM approves it. Nothing is published until the PMM approves the publish plan.

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:next`: the next recommended step

<a id="learn"></a>

## /pmm-os:learn

Run Stage 10 Learn & Refresh: market feedback, lessons learned, continuous improvement.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`. **Format:** `references/docs/document-format.md`.

### Usage

```
/pmm-os:learn
/pmm-os:learn --initiative <slug>
/pmm-os:learn --deliverable launch-retrospective
```

In a chat, "start learn & refresh" or "do stage 10" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `launch-retrospective`, `win-loss-synthesis`, `messaging-refresh-recommendations` |

### Deliverables

| Deliverable | Template | Saved as |
|-------------|----------|----------|
| Launch Retrospective | `references/templates/10-learn-refresh/launch-retrospective.md` | `initiatives/<slug>/10-learn-refresh/launch-retrospective.md` |
| Win/Loss Synthesis | `references/templates/10-learn-refresh/win-loss-synthesis.md` | `initiatives/<slug>/10-learn-refresh/win-loss-synthesis.md` |
| Messaging Refresh Recommendations | `references/templates/10-learn-refresh/messaging-refresh-recommendations.md` | `initiatives/<slug>/10-learn-refresh/messaging-refresh-recommendations.md` |

**Output:** Updated knowledge that strengthens the next cycle of intelligence and strategy.

**Reads:** approved deliverables from 08, 09. **Informs:** 01 (next cycle of context).

### What It Does

1. Reads `progress.yaml` and the approved deliverables this stage builds on; offers any open items due at this stage
2. Says which deliverables it will make, in order, and about how long each takes
3. For each deliverable, the agent asks its guided questions (at most 5), drafts it, then asks a second round
4. Marks every gap as a named TBD and records it in `open_items`; sources every claim or labels it an assumption
5. Shows the draft for review; on the PMM's approval, runs Governance Check, then offers `/pmm-os:publish`

When this stage is done, the PMM Orchestrator offers to start the next cycle at 01 with these learnings as context.

### Agents

- `references/agents/retrospective-facilitator.md` (Retrospective Facilitator): Launch Retrospective
- `references/agents/win-loss-analyst.md` (Win/Loss Analyst): Win/Loss Synthesis
- `references/agents/knowledge-curator.md` (Knowledge Curator): Messaging Refresh Recommendations, and carries the learnings into the next cycle
- `references/agents/governance-check.md` (Governance Check): checks each deliverable before approval

### Approval

Each deliverable stays a Draft until the PMM approves it. Nothing is published until the PMM approves the publish plan.

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:next`: the next recommended step

<a id="measure"></a>

## /pmm-os:measure

Run Stage 09 Measure & Optimize: adoption, pipeline influence, conversion, performance insights.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`. **Format:** `references/docs/document-format.md`.

### Usage

```
/pmm-os:measure
/pmm-os:measure --initiative <slug>
/pmm-os:measure --deliverable kpi-framework
```

In a chat, "start measure & optimize" or "do stage 9" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `kpi-framework`, `performance-dashboard-spec`, `experiment-plan`, `campaign-tracker`, `results-readout` |

### Deliverables

| Deliverable | Template | Saved as |
|-------------|----------|----------|
| KPI Framework | `references/templates/09-measure-optimize/kpi-framework.md` | `initiatives/<slug>/09-measure-optimize/kpi-framework.md` |
| Performance Dashboard Spec | `references/templates/09-measure-optimize/performance-dashboard-spec.md` | `initiatives/<slug>/09-measure-optimize/performance-dashboard-spec.md` |
| Experiment Plan | `references/templates/09-measure-optimize/experiment-plan.md` | `initiatives/<slug>/09-measure-optimize/experiment-plan.md` |
| Campaign Tracker | `references/templates/09-measure-optimize/campaign-tracker.md` | `initiatives/<slug>/09-measure-optimize/campaign-tracker.md` |
| Results Readout | `references/templates/09-measure-optimize/results-readout.md` | `initiatives/<slug>/09-measure-optimize/results-readout.md` |

**Output:** Evidence of what is working, feeding the learning loop.

**Reads:** approved deliverables from 07, 08. **Informs:** 10.

### What It Does

1. Reads `progress.yaml` and the approved deliverables this stage builds on; offers any open items due at this stage
2. Says which deliverables it will make, in order, and about how long each takes
3. For each deliverable, the agent asks its guided questions (at most 5), drafts it, then asks a second round
4. Marks every gap as a named TBD and records it in `open_items`; sources every claim or labels it an assumption
5. Shows the draft for review; on the PMM's approval, runs Governance Check, then offers `/pmm-os:publish`

Baselines, targets and results come only from data the PMM provides or a named source. Missing numbers are named TBDs.

### Agents

- `references/agents/performance-analyst.md` (Performance Analyst): KPI Framework, Performance Dashboard Spec and Results Readout
- `references/agents/experimentation-lead.md` (Experimentation Lead): Experiment Plan
- `references/agents/campaign-tracker.md` (Campaign Tracker): the live Campaign Tracker (also `/pmm-os:campaigns`)
- `references/agents/adoption-insights-agent.md` (Adoption Insights Agent): contributes adoption insight to the KPI Framework, Performance Dashboard Spec and Results Readout
- `references/agents/governance-check.md` (Governance Check): checks each deliverable before approval

### Approval

Each deliverable stays a Draft until the PMM approves it. Nothing is published until the PMM approves the publish plan.

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:next`: the next recommended step

<a id="new-initiative"></a>

## /pmm-os:new-initiative

Start a new initiative and run it through the recommended stage path, with your approval at every deliverable.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

### Usage

```
/pmm-os:new-initiative
/pmm-os:new-initiative --initiative <slug> --scenario launch-new-product
/pmm-os:new-initiative --input "<what you're working on>"
```

In a chat, "I'm starting a new launch" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (kebab-case). Asked if missing |
| `--scenario` | No | `launch-new-product` (A. Launch a New B2B SaaS Product), `reposition-competitor` (B. Reposition Against a New Competitor), `improve-enablement` (C. Improve Sales Enablement), `custom`. Asked if missing |
| `--input` | No | What you are working on, as text or a file. Answers Start step 2 |
| `--sources` | No | Files or links to read first (comma-separated). Answers Start step 3 |

### How It Works

1. **Bring your context.** Start asks six short questions, one at a time: the scenario, what you are working on, what you already have, who approves, where documents go, then the playback
2. **Activate AI agents.** The PMM Orchestrator recommends the stage path and the agents for each stage
3. **Review, approve, execute.** Each deliverable is drafted after its guided questions, checked by Governance Check, and approved by you before it is published

### Recommended Paths

| Scenario | Path |
|----------|------|
| Launch a New B2B SaaS Product | 01 → 02 + 03 → 04 → 05 → 06 → 07 + 08 → 09 → 10 |
| Reposition Against a New Competitor | 02 → 04 → 07 |
| Improve Sales Enablement | 07 → 03 → 04 → 07 (audit, personas, persona-specific messaging, battlecards) |
| Something else | Recommended after Start step 2 |

You can change any path in the playback.

### Human Checkpoints

- After Start: accept the playback
- After every deliverable: approve, or request changes
- After every stage: confirm the exit check
- Entering 08: decide each open item
- Before publishing: approve the publish plan

### Output Location

```
initiatives/
└── <initiative-slug>/
    ├── progress.yaml
    ├── 01-intake-alignment/
    │   ├── initiative-brief.md
    │   └── ...
    ├── 02-market-intelligence/
    └── ...
```

In Claude, deliverables are Claude docs and pages, and progress lives on the PMM OS Board.

### Agent

Uses `references/agents/pmm-orchestrator.md`. Coordinates every stage agent, Governance Check and the Publisher.

### See Also

- `/pmm-os:guide`: resume guided mode
- Stage commands for one stage at a time: `/pmm-os:intake` … `/pmm-os:learn`

<a id="next"></a>

## /pmm-os:next

Do the next recommended step in guided mode.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

### Usage

```
/pmm-os:next
/pmm-os:next --initiative <slug>
```

In a chat, reply `next`.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |

### What It Does

1. Reads `progress.yaml` (or the board) for the current stage and deliverable
2. Says how many open items exist; offers to resolve any due at this stage first (the PMM can decline)
3. Picks the next action (below) and runs it through the right agent
4. Updates progress and shows the result, with the board's two-line header

### Decision Logic

```
If Start is not done:
  → Run the next Start step

If open items have revisit_by == current stage:
  → Offer to resolve them first (PMM may decline)

If the PMM says they don't have the information:
  → Defer it (missing, owner, revisit_by), add an open item, move on

If a message opens with "Continue the PMM OS workstream":
  → Read the board, do the next step in the handover, write back, report

If the current deliverable is in progress:
  → Continue it (next guided question, or the draft)

If the current deliverable is in review:
  → Ask the PMM to approve or request changes; on approve, run Governance Check

If the current stage has deliverables not started:
  → Start the next one in order

If every deliverable in the stage is settled:
  → Check exit criteria; advance to the next stage on the path

If the next stages can run in parallel (02 + 03, or 07 + 08) and the PMM has not been asked:
  → Offer once to split them into named workstreams

If entering 08 with open items:
  → For each: resolve now, or carry forward as an accepted risk

If approved deliverables are not yet published:
  → Offer /pmm-os:publish

If 10 is complete:
  → Offer to start the next cycle at 01, with 10's learnings as context
```

### Agent

Uses `references/agents/pmm-orchestrator.md`, which activates the agent for the step.

<a id="positioning"></a>

## /pmm-os:positioning

Run Stage 04 Positioning & Messaging: differentiation, value propositions, messaging architecture.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`. **Format:** `references/docs/document-format.md`.

### Usage

```
/pmm-os:positioning
/pmm-os:positioning --initiative <slug>
/pmm-os:positioning --deliverable positioning-statement
```

In a chat, "start positioning & messaging" or "do stage 4" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `positioning-statement`, `value-proposition-framework`, `messaging-house`, `differentiation-matrix`, `audience-specific-narratives` |

### Deliverables

| Deliverable | Template | Saved as |
|-------------|----------|----------|
| Positioning Statement | `references/templates/04-positioning-messaging/positioning-statement.md` | `initiatives/<slug>/04-positioning-messaging/positioning-statement.md` |
| Value Proposition Framework | `references/templates/04-positioning-messaging/value-proposition-framework.md` | `initiatives/<slug>/04-positioning-messaging/value-proposition-framework.md` |
| Messaging House | `references/templates/04-positioning-messaging/messaging-house.md` | `initiatives/<slug>/04-positioning-messaging/messaging-house.md` |
| Differentiation Matrix | `references/templates/04-positioning-messaging/differentiation-matrix.md` | `initiatives/<slug>/04-positioning-messaging/differentiation-matrix.md` |
| Audience-Specific Narratives | `references/templates/04-positioning-messaging/audience-specific-narratives.md` | `initiatives/<slug>/04-positioning-messaging/audience-specific-narratives.md` |

**Output:** A consistent market narrative that powers GTM planning, sales enablement, and launch communications.

**Reads:** approved deliverables from 02, 03. **Informs:** 05, 06.

### What It Does

1. Reads `progress.yaml` and the approved deliverables this stage builds on; offers any open items due at this stage
2. Says which deliverables it will make, in order, and about how long each takes
3. For each deliverable, the agent asks its guided questions (at most 5), drafts it, then asks a second round
4. Marks every gap as a named TBD and records it in `open_items`; sources every claim or labels it an assumption
5. Shows the draft for review; on the PMM's approval, runs Governance Check, then offers `/pmm-os:publish`

The Messaging House is offered as a page (artifact) as well as a document.

### Agents

- `references/agents/positioning-strategist.md` (Positioning Strategist): Positioning Statement, Value Proposition Framework and Differentiation Matrix
- `references/agents/messaging-architect.md` (Messaging Architect): Messaging House and Audience-Specific Narratives; contributes message language to the Value Proposition Framework
- `references/agents/competitive-intelligence-analyst.md` (Competitive Intelligence Analyst): contributes competitor evidence to the Positioning Statement, Differentiation Matrix, Messaging House and Audience-Specific Narratives
- `references/agents/customer-insights-agent.md` (Customer Insights Agent): contributes customer proof and language to the Positioning Statement, Value Proposition Framework, Messaging House and Audience-Specific Narratives
- `references/agents/governance-check.md` (Governance Check): checks each deliverable before approval

### Approval

Each deliverable stays a Draft until the PMM approves it. Nothing is published until the PMM approves the publish plan.

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:next`: the next recommended step

<a id="pricing"></a>

## /pmm-os:pricing

Run Stage 05 Pricing & Packaging: value-based pricing, offers, packaging strategy.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`. **Format:** `references/docs/document-format.md`.

### Usage

```
/pmm-os:pricing
/pmm-os:pricing --initiative <slug>
/pmm-os:pricing --deliverable value-metric-analysis
```

In a chat, "start pricing & packaging" or "do stage 5" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `value-metric-analysis`, `packaging-options`, `pricing-rationale`, `offer-architecture` |

### Deliverables

| Deliverable | Template | Saved as |
|-------------|----------|----------|
| Value Metric Analysis | `references/templates/05-pricing-packaging/value-metric-analysis.md` | `initiatives/<slug>/05-pricing-packaging/value-metric-analysis.md` |
| Packaging Options | `references/templates/05-pricing-packaging/packaging-options.md` | `initiatives/<slug>/05-pricing-packaging/packaging-options.md` |
| Pricing Rationale | `references/templates/05-pricing-packaging/pricing-rationale.md` | `initiatives/<slug>/05-pricing-packaging/pricing-rationale.md` |
| Offer Architecture | `references/templates/05-pricing-packaging/offer-architecture.md` | `initiatives/<slug>/05-pricing-packaging/offer-architecture.md` |

**Output:** Commercial structure aligned to customer value, ready for GTM planning.

**Reads:** approved deliverables from 03, 04. **Informs:** 06, 07.

### What It Does

1. Reads `progress.yaml` and the approved deliverables this stage builds on; offers any open items due at this stage
2. Says which deliverables it will make, in order, and about how long each takes
3. For each deliverable, the agent asks its guided questions (at most 5), drafts it, then asks a second round
4. Marks every gap as a named TBD and records it in `open_items`; sources every claim or labels it an assumption
5. Shows the draft for review; on the PMM's approval, runs Governance Check, then offers `/pmm-os:publish`

No price, discount or revenue figure is written unless the PMM provides it or a named source states it.

### Agents

- `references/agents/pricing-strategist.md` (Pricing Strategist): Pricing Rationale and Offer Architecture
- `references/agents/packaging-analyst.md` (Packaging Analyst): Packaging Options; contributes tiers and add-ons to the Offer Architecture
- `references/agents/value-modeling-agent.md` (Value Modeling Agent): Value Metric Analysis
- `references/agents/governance-check.md` (Governance Check): checks each deliverable before approval

### Approval

Each deliverable stays a Draft until the PMM approves it. Nothing is published until the PMM approves the publish plan.

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:next`: the next recommended step

<a id="publish"></a>

## /pmm-os:publish

Publish approved deliverables to the destination you chose. Nothing is written until you approve the publish plan.

**Output Style:** Follow `references/playbooks/clear-output.md`.

### Usage

```
/pmm-os:publish
/pmm-os:publish --stage 04
/pmm-os:publish --to notion
/pmm-os:publish --dry-run
```

In a chat, "publish the messaging house" or "share stage 4" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--stage` | No | Publish one stage's approved deliverables only |
| `--deliverable` | No | Publish one deliverable only |
| `--to` | No | Override the saved destination for this publish: `claude`, `google`, `notion`, `confluence` |
| `--dry-run` | No | Show the publish plan only |

### Destinations

| Destination | Needs | Without the connector |
|-------------|-------|-----------------------|
| Claude docs and artifacts (default) | Nothing, in Claude | Markdown files elsewhere |
| Google Docs / Drive | Google Drive connector | A file to upload, and the folder layout |
| Notion | Notion connector | Markdown to paste |
| Confluence | Confluence (Atlassian) connector | Each page's content to paste |

Setup: `references/docs/connectors.md`.

### What It Does

1. Lists approved deliverables not yet published (or changed since publishing)
2. Confirms Governance Check passed on each; runs it where it has not
3. Checks the connector for the destination in this session
4. Shows the publish plan: one line per page, create or update
5. After your "publish": writes the pages in stage order, updates existing pages in place, records each link, and shows the list of links

### Approval

Only `approved` deliverables are published, and only after you approve the exact plan shown. Silence is not approval.

### Agent

Uses `references/agents/pmm-publisher.md`, after `references/agents/governance-check.md`

### Skill Reference

`references/playbooks/publishing.md`

<a id="reel-concept"></a>

## /pmm-os:reel-concept

Offer two or three concept routes for a video campaign, side by side, so the PMM can pick one.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

### Usage

```
/pmm-os:reel-concept
/pmm-os:reel-concept --routes 3
```

In a chat, "give me concepts for the launch video" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--routes` | No | How many routes to offer: `2` or `3` (default `3`) |

### What It Does

1. Reads the approved Video Campaign Brief, Positioning Statement and Messaging House
2. Drafts the routes in `references/templates/06-gtm-strategy/video-reel-concept.md`: hook, big idea, visual style, tone, mood and references, why it fits, what it needs, risk
3. Recommends one route and asks the PMM to pick, with "I don't know yet" as an option
4. Records the decision on the board; Governance Check runs before the PMM approves

### Rules

1. References and mood notes come from what the PMM shared or approved, with links. Nothing is presented as a real ad that does not exist.
2. The PMM picks the route. The agent only recommends.

### Agents

- `references/agents/video-campaign-agent.md`: the concept routes

### See Also

- `/pmm-os:video-campaign`: the whole video campaign
- `/pmm-os:reel-script`: the script for the chosen route

<a id="reel-script"></a>

## /pmm-os:reel-script

Write the timed script for the concept route the PMM picked, in every length and aspect ratio the campaign needs.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

### Usage

```
/pmm-os:reel-script
/pmm-os:reel-script --lengths 15,30
```

In a chat, "write the 30-second script" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--lengths` | No | The versions to write, in seconds (default: the lengths in the Video Campaign Brief) |

### What It Does

1. Reads the approved Video Reel Concept, Video Campaign Brief and Messaging House
2. Drafts `references/templates/06-gtm-strategy/video-reel-script.md`: one timed table per version, with the 9:16 and 16:9 notes, captions and rights
3. Sends the voice-over, supers and end card through the Brand Voice Editor
4. Shows the draft for review; Governance Check runs before the PMM approves

### Rules

1. Every voice-over line and super uses a claim sourced in the Messaging House. No invented statistics, customers or quotes.
2. Music, voice and talent carry a named licence or release, or stay a named TBD.

### Agents

- `references/agents/video-campaign-agent.md`: the script
- `references/agents/brand-voice-editor.md`: the voice check

### See Also

- `/pmm-os:storyboard`: the storyboard, shot list and cut-downs
- `/pmm-os:video-campaign`: the whole video campaign

<a id="review"></a>

## /pmm-os:review

Run Governance Check. It identifies the human review and approval gates, and checks deliverables before they are approved or published. It reports; you decide.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

### Usage

```
/pmm-os:review
/pmm-os:review --deliverable messaging-house
/pmm-os:review --stage 07
/pmm-os:review --gates
```

In a chat, "check this before I approve it" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Check one deliverable (defaults to the one in review) |
| `--stage` | No | Check every deliverable in a stage |
| `--gates` | No | Map the review and approval gates and who approves each stage |

### The Checks

1. Claims: every factual claim has a source or an assumption label
2. No invented data
3. Format: standard header, TL;DR, Sources and Assumptions, Approval block
4. Current state only
5. TBDs name what is missing and who provides it
6. Consistent with the approved deliverables it builds on
7. Approver named for the stage
8. Reviews outside PMM flagged (brand, legal, pricing or finance, customer references)

### Output

Findings first, each with its fix, then the count of checks passed. You fix each finding or accept it with a reason. Unsourced claims cannot be accepted for publishing.

### Agent

Uses `references/agents/governance-check.md`

### Skill Reference

`references/playbooks/governance-review.md`

<a id="risks"></a>

## /pmm-os:risks

Show the risk register, highest impact first, or add a risk.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

### Usage

```
/pmm-os:risks
/pmm-os:risks --add
```

In a chat, "what could go wrong with the launch?" or "add a risk" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--add` | No | Add a risk |

### What It Does

1. Reads the register from progress (or the board)
2. Lists open risks with owner, likelihood, impact and mitigation, highest impact first
3. With `--add`, asks the Risk Manager's questions: likelihood, impact, owner
4. Before the launch go/no-go, brings the register to the Readiness Assessor

### Rules

1. Likelihood and impact are the PMM's or the owner's rating, or "not rated". Never a guessed score.

### Agent

- `references/agents/risk-manager.md`: the risk register

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands

<a id="settings"></a>

## /pmm-os:settings

Show the initiative's settings, and change any of them with one question.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

### Usage

```
/pmm-os:settings
/pmm-os:settings --initiative <slug>
```

In a chat, reply `settings`, or "change where documents go".

### Output

```
settings · [Initiative]
1. Destination · Google Drive · [folder]
2. Approvers · [Name, role] · 2 more
3. Stage path · 01 → 10
4. Workstreams · none
5. Phone view · not set

Reply a number to change it.
```

| Setting | Saved as |
|---------|----------|
| Publishing destination and location | `publishing` |
| Approvers, and which stages each approves | `approvers` |
| Stage path | `path` |
| Workstreams and owners | `workstreams` |
| Phone view | for this session |

### Rules

1. Each change is one question with quick replies, and the answer is saved.
2. Values the PMM has not given show "not set".
3. Approval before publishing is not a setting. It is always on.

### Agent

Uses `references/agents/pmm-orchestrator.md`

<a id="social"></a>

## /pmm-os:social

Plan social media for the initiative: the strategy and per-channel plan, then the content calendar with drafted posts.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

### Usage

```
/pmm-os:social
/pmm-os:social --deliverable content-calendar
```

In a chat, "plan our social media" or "build the content calendar" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--deliverable` | No | Do one deliverable only: `social-media-plan`, `content-calendar` |

### What It Does

1. Reads the Channel Strategy, Campaign Framework, Messaging House and, for the calendar, the Campaign Briefs and the Execution Timeline
2. Asks the Social Media Marketing Manager's guided questions
3. Drafts the Social Media Plan (`references/templates/06-gtm-strategy/social-media-plan.md`) or the Content Calendar (`references/templates/08-launch-activation/content-calendar.md`)
4. Drafts each post from the Messaging House and sends it through the Brand Voice Editor
5. Shows the draft for review; Governance Check runs before the PMM approves

### Rules

1. PMM OS never posts or schedules on social platforms. The PMM or the team does, after approval.
2. Benchmarks and best times appear only with a named source.

### Agents

- `references/agents/social-media-marketing-manager.md`: Social Media Plan and Content Calendar
- `references/agents/brand-voice-editor.md`: the voice check on every post

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands

<a id="status"></a>

## /pmm-os:status

Show where the initiative stands.

**Output Style:** Follow `references/playbooks/clear-output.md`.

### Usage

```
/pmm-os:status
/pmm-os:status --initiative <slug>
/pmm-os:status --compact
/pmm-os:status --verbose
/pmm-os:status --workstream "Enablement"
```

In a chat, reply `board`, `task <n>` or `docs`. "Status of Enablement" works in any chat.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--compact` | No | The short board for a phone: one line per stage, under 40 characters |
| `--verbose` | No | Every deliverable under every stage, with its status and link |
| `--workstream` | No | One workstream, by the PMM's name for it, checked against the real output |

### Output

#### Standard

```
[Initiative] · Task 17 of 50 · Messaging House · Messaging Architect · question 2 of 3
Tasks: 16 approved · 1 in progress · 29 not started · Open items: 2

Open items
  OI-1 03 · [what is missing] · owner [name] · revisit by 04 (due now)
  OI-2 02 · [what is missing] · owner TBD · revisit by 07

✓ T0       Start                      6 of 6 questions
✓ T1–T4    01 Intake & Alignment      4 of 4 approved
✓ T5–T10   02 Market Intelligence     6 of 6 approved
✓ T11–T14  03 Audience & ICP          3 of 4 · 1 deferred
● T15–T19  04 Positioning & Messaging 2 of 5 · T17 Messaging House
○ T20–T23  05 Pricing & Packaging     0 of 4
○ T24–T33  06 GTM Strategy            0 of 10
○ T34–T37  07 Sales Enablement        0 of 4
○ T38–T42  08 Launch & Activation     0 of 5
○ T43–T47  09 Measure & Optimize      0 of 5
○ T48–T50  10 Learn & Refresh         0 of 3

Next: answer question 2 of 3 for the Messaging House.
```

#### Compact and one workstream

Formats and rules: `references/playbooks/guided-workflow.md` → "On a Phone", and `references/playbooks/multi-chat.md` → "Status Across Chats".

### What It Does

1. Reads `progress.yaml` (or the board)
2. Lists open items first, with which are due now
3. Counts each stage's deliverables from the accepted playback
4. Lists each workstream with its step, status and last update, when there is more than one
5. Recommends one next action

### Agent

Uses `references/agents/pmm-orchestrator.md`

<a id="storyboard"></a>

## /pmm-os:storyboard

Turn the approved script into a storyboard, a shot list and a cut-down plan for every platform.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

### Usage

```
/pmm-os:storyboard
```

In a chat, "storyboard the launch video" or "plan the cut-downs" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |

### What It Does

1. Reads the approved Video Reel Script, Video Campaign Brief and Channel Strategy
2. Drafts `references/templates/06-gtm-strategy/storyboard-cut-down-plan.md`: the storyboard, the shot list, the cut-down and platform spec plan, and delivery
3. In Claude, makes it a page with one card per scene
4. When a video tool is connected and the PMM says yes, sends the approved storyboard there as a draft; otherwise hands it over as a document
5. Shows the draft for review; Governance Check runs before the PMM approves

### Rules

1. Platform specs come from each platform's published guidance, with its link and date, or stay named TBDs.
2. Never claim a draft or upload that did not happen.

### Agents

- `references/agents/video-campaign-agent.md`: the storyboard and cut-down plan
- `references/agents/social-media-marketing-manager.md`: puts the cut-downs in the Content Calendar

### See Also

- `/pmm-os:social`: the Content Calendar the cut-downs go into
- `/pmm-os:campaigns`: the Campaign Tracker

<a id="update"></a>

## /pmm-os:update

Write a short stakeholder update from the board, ready for the PMM to send.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

### Usage

```
/pmm-os:update
/pmm-os:update --audience leadership --format email
```

In a chat, "write a status update for my VP" or "weekly update" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--audience` | No | `leadership` (default), `team`, or a stakeholder's name |
| `--format` | No | `message` to paste (default), `doc`, `email` draft |

### What It Does

1. Reads the board: status, approvals since the last update, decisions needed, risks, the next milestone
2. Asks the Stakeholder Update Writer's questions that progress does not answer: audience, format, period
3. Writes the update and shows it to the PMM

### Rules

1. Every count comes from the board. Drafts are called drafts.
2. The PMM sends the update; PMM OS never does.

### Agent

- `references/agents/stakeholder-update-writer.md`: the update

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands

<a id="video-campaign"></a>

## /pmm-os:video-campaign

Plan a commercial marketing video campaign from brief to storyboard: TV and connected TV, YouTube pre-roll, paid social video, organic reels, shorts and TikTok, and the web hero video.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

### Usage

```
/pmm-os:video-campaign
/pmm-os:video-campaign --campaign "<campaign name>"
/pmm-os:video-campaign --deliverable video-reel-script
```

In a chat, "plan a video campaign for the launch" or "brief the launch video" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--campaign` | No | The campaign the video serves, by name (defaults to the next one in the Campaign Framework) |
| `--deliverable` | No | Do one deliverable only: `video-campaign-brief`, `video-reel-concept`, `video-reel-script`, `storyboard-cut-down-plan` |

### What It Does

1. Reads the Messaging House, Campaign Framework, Channel Strategy and ICP Definition
2. Asks the Video Campaign Agent's guided questions: objective, channels, budget owner, lengths, who checks claims and rights
3. Drafts the Video Campaign Brief (`references/templates/06-gtm-strategy/video-campaign-brief.md`)
4. Then, one at a time with the PMM's approval: the Video Reel Concept, the Video Reel Script and the Storyboard & Cut-Down Plan
5. Shows each draft for review; the Brand Voice Editor and Governance Check run before the PMM approves

### Rules

1. Budgets come from the named budget owner; targets from the KPI Framework. View numbers and benchmarks appear only with a named source.
2. A video tool connector is used only when it is connected and the PMM says yes. Without one, the script, storyboard and specs are handed over as documents.
3. PMM OS never posts or publishes a video. The PMM or the team does, after approval.

### Agents

- `references/agents/video-campaign-agent.md`: the brief, concept, script and storyboard
- `references/agents/brand-voice-editor.md`: the voice check on the voice-over, supers and end card
- `references/agents/connector-setup-guide.md`: connects a video tool when the PMM wants one

### See Also

- `/pmm-os:reel-concept`, `/pmm-os:reel-script`, `/pmm-os:storyboard`: one deliverable at a time
- `/pmm-os:campaign`: run the campaign the video belongs to
- `/pmm-os:board`: where the initiative stands

<a id="voice"></a>

## /pmm-os:voice

Run the brand voice check on an asset, and get a short edit list with suggested wording.

**Output Style:** Follow `references/playbooks/clear-output.md`.

### Usage

```
/pmm-os:voice
/pmm-os:voice --asset "<asset name>"
```

In a chat, "does this sound like us?" or "check the voice" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--asset` | No | The asset to check (defaults to the one just drafted) |

### What It Does

1. Reads the asset, the Messaging House and the brand guidelines you shared
2. Returns pass, or an edit list: the line, what is off, the suggested wording, the rule it applies
3. Records the result against the asset; Governance Check runs next

### Rules

1. A voice edit changes how something is said, never what is claimed.

### Agent

- `references/agents/brand-voice-editor.md`: the voice check

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands

<a id="workstreams"></a>

## /pmm-os:workstreams

Show the workstreams, the status of one, or split the work into named workstreams.

**Output Style:** Follow `references/playbooks/clear-output.md`. **Guided Questions:** Follow `references/playbooks/guided-questions.md`.

### Usage

```
/pmm-os:workstreams
/pmm-os:workstreams --workstream "Enablement"
/pmm-os:workstreams --split
```

In a chat, "status of Enablement" or "split this into two chats" is the same request.

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `--initiative` | No | Initiative slug (defaults to the current one) |
| `--workstream` | No | One workstream, by its name |
| `--split` | No | Propose a split into named workstreams |

### What It Does

1. Lists each workstream: name, owner, stages, status, last update, next step
2. For one workstream, answers in the fixed short status shape, checked against the real output
3. With `--split`, asks the Workstream Coordinator's questions, writes each handover on the board and gives the one prompt that starts each new chat

### Rules

1. Two chats never write the same deliverable.
2. Each chat reads the board first and writes only its own part.

### Agent

- `references/agents/workstream-coordinator.md`: workstreams and handovers

Skill reference: `references/playbooks/multi-chat.md` and `references/playbooks/session-handover.md`.

### See Also

- `/pmm-os:guide`: guided mode across all stages
- `/pmm-os:board`: where the initiative stands
