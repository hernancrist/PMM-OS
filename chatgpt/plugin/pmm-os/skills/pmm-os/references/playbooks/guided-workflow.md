# Guided Workflow Skill

> **TL;DR:** The PMM Orchestrator walks the PMM through Start and the 10 stages, one deliverable at a time, and tracks everything in `progress.yaml`. It assesses the current state of an initiative, identifies missing information, and recommends the next action. Missing information never blocks progress: defer it, keep going, resolve it later. Nothing publishes without the PMM's approval.

## When to Use

- The PMM starts a new initiative, or resumes one
- The PMM wants step-by-step guidance through the stages
- Any time the PMM asks "where are we?" or "what's next?"

## Progress File Location

```
initiatives/<initiative-slug>/progress.yaml
```

In Claude chat and ChatGPT there is no file: the same fields live on the PMM OS Board (Claude) or in the conversation (ChatGPT). The PMM never edits this file by hand.

## Start (before Stage 01)

Start is six short steps, asked one at a time with quick replies (`references/playbooks/guided-questions.md`). Each step is skipped when a source already answers it.

| Step | The agent asks | Saved as |
|------|----------------|----------|
| 1 | "What are you working on?" with the starting scenarios as choices (below) | `scenario` |
| 2 | "In one or two sentences: what is the product, who is it for, and why now?" | `context.summary`, `context.product`, `context.audience`, `context.why_now` |
| 3 | "What do you already have?" Product docs, research, win/loss notes, analytics, current messaging, brand guidelines. One step: share everything, or say "that is all" | `context.sources`, `context.not_provided` |
| 4 | "Who approves the finished work? (pick all that apply)" You (the PMM, recommended), a product or marketing leader (recommended), sales leadership, legal or compliance; then names and roles | `approvers` |
| 5 | "Where should finished documents go? (pick all that apply)" Claude docs (default, no setup), Google Docs/Drive, Notion, Confluence | `publishing.destination` |
| 6 | **Playback.** The agent says what it understood, the stage path, the deliverables it will make, and the workstreams (if more than one person or chat). The PMM accepts or changes it | `context.confirmed`, `path`, `workstreams` |

Nothing is written before the PMM accepts the playback.

### Starting Scenarios

| Choice | Recommended stage path | Notes |
|--------|------------------------|-------|
| **A. Launch a New B2B SaaS Product** | 01 → 02 + 03 → 04 → 05 → 06 → 07 + 08 → 09 → 10 | The full path. Walkthrough below |
| **B. Reposition Against a New Competitor** | 02 → 04 → 07 | Walkthrough below |
| **C. Improve Sales Enablement** | 07 → 03 → 04 → 07 (audit, personas, persona-specific messaging, battlecards) | Walkthrough below |
| **D. Something else** | 01 → … → 10 | The agent recommends a path after Start step 2 |

**Scenario A walkthrough** ("We're launching a new AI-powered enterprise software product and need to develop our market positioning and go-to-market strategy."):

1. Assess existing market and product context (PMM Orchestrator)
2. Identify missing ICP and competitive information (ICP Strategist)
3. Recommend AI agents (PMM Orchestrator)
4. Generate a proposed positioning framework (Positioning Strategist)
5. Map the required GTM deliverables (GTM Strategist)
6. Identify human review and approval gates (Governance Check)

**Scenario B walkthrough** ("A new competitor is entering our market with aggressive pricing and messaging. We need to sharpen our differentiation."):

1. Capture competitor signals: public pricing page, launch messaging, target segment claims (Competitive Intelligence Analyst, Competitor Profiles)
2. Compare against current positioning: overlap areas, and where the current narrative is vulnerable (Positioning Strategist, Positioning Statement and Differentiation Matrix)
3. Surface customer value evidence: asks for win/loss notes and customer quotes (Customer Insights Agent, Customer Insight Synthesis)
4. Propose sharpened differentiation: draft value pillars (Messaging Architect, Messaging House; contributes to the Value Proposition Framework, which the Positioning Strategist owns)
5. Approve and propagate updates: the PMM approves the revised narrative; dependent battlecards and pitch are flagged for refresh in 07 (Governance Check)

**Scenario C walkthrough** ("Our sales team needs better competitive battlecards and clearer buyer-specific messaging."):

1. Audit existing enablement assets: inventory, outdated claims, missing competitors (Sales Enablement Agent)
2. Connect research to buyer personas: buying committee roles, their priorities and likely objections (Persona Researcher, Persona Profiles; contributes to the Buying Committee Map, which the ICP Strategist owns)
3. Generate persona-specific messaging: message variants per buying committee role (Messaging Architect, Audience-Specific Narratives)
4. Draft competitive battlecards: why we win, landmines, objection responses, proof points to be validated (Battlecard Writer, Competitive Battlecards)
5. Field review and release: sales leadership review; the PMM approves claims before publishing to the field (Governance Check)

Each walkthrough step that produces a deliverable uses that deliverable's template, guided questions and approval. Steps read only the PMM's sources and approved deliverables; nothing is invented.

Every path is a recommendation. The PMM can add, skip or reorder stages. A skipped stage records `skip_reason`.

## The 10 Stages

| # | Stage | Agents | Deliverables | Informs |
|---|-------|-------------|--------------|---------|
| 01 | Intake & Alignment | PMM Orchestrator, Stakeholder Alignment Lead, Product Context Analyst | Initiative Brief, Objectives & Success Criteria, Stakeholder Map, Context Gap Assessment | 02, 03 |
| 02 | Market Intelligence | Market Research Analyst, Competitive Intelligence Analyst, Discovery Researcher, Customer Insights Agent | Market Landscape, Competitor Profiles, Discovery Plan, Interview Guide, Customer Insight Synthesis, Trend Brief | 03, 04 |
| 03 | Audience & ICP | ICP Strategist, Persona Researcher, Buyer Journey Designer | ICP Definition, Persona Profiles, Buying Committee Map, Buyer Journey | 04, 05 |
| 04 | Positioning & Messaging | Positioning Strategist, Messaging Architect, Competitive Intelligence Analyst, Customer Insights Agent | Positioning Statement, Value Proposition Framework, Messaging House, Differentiation Matrix, Audience-Specific Narratives | 05, 06 |
| 05 | Pricing & Packaging | Pricing Strategist, Packaging Analyst, Value Modeling Agent | Value Metric Analysis, Packaging Options, Pricing Rationale, Offer Architecture | 06, 07 |
| 06 | GTM Strategy | GTM Strategist, Channel Planner, Campaign Architect, Campaign Manager, Social Media Marketing Manager, Video Campaign Agent | GTM Plan, Channel Strategy, Campaign Framework, Launch Tiering, Campaign Brief, Social Media Plan, Video Campaign Brief, Video Reel Concept, Video Reel Script, Storyboard & Cut-Down Plan | 07, 08 |
| 07 | Sales Enablement | Sales Enablement Agent, Battlecard Writer, Pitch Narrative Designer | Competitive Battlecards, Pitch Narrative, Objection Handling Guide, Discovery Questions | 08, 09 |
| 08 | Launch & Activation | Launch Manager, Readiness Assessor, Communications Lead, + Social Media Marketing Manager, Campaign Manager | Launch Readiness Checklist, Execution Timeline, Internal Comms, External Announcement Draft, Content Calendar | 09, 10 |
| 09 | Measure & Optimize | Performance Analyst, Experimentation Lead, Adoption Insights Agent, Campaign Tracker | KPI Framework, Performance Dashboard Spec, Experiment Plan, Campaign Tracker, Results Readout | 10 |
| 10 | Learn & Refresh | Retrospective Facilitator, Win/Loss Analyst, Knowledge Curator | Launch Retrospective, Win/Loss Synthesis, Messaging Refresh Recommendations | 01 (next cycle) |

The Independent Reviewer (`independent-reviewer`) critiques each draft with fresh eyes before the PMM reviews it. Governance Check runs before any deliverable is approved for publishing and stays the final gate (`references/playbooks/governance-review.md`). The Publisher sends approved deliverables to the chosen destination (`references/playbooks/publishing.md`). The other system agents run the OS around the stages: the Board Keeper, Workstream Coordinator, Doc Librarian and Connector Setup Guide; the Decision & Open-Items Logger, Risk Manager, Dependency Tracker and Stakeholder Update Writer; the Presentation Designer, Dashboard Builder, Content & Asset Writer and Brand Voice Editor ([docs/guides/agents/README.md](https://github.com/johnedelatorre/pmm-os/blob/main/docs/guides/agents/README.md)).

### Stages That Run in Parallel

1. **After 01 is done:** 02 Market Intelligence and 03 Audience & ICP can run at the same time.
2. **After 06 is done:** 07 Sales Enablement and 08 Launch & Activation preparation can run at the same time.
3. Everything else runs in order, because each stage reads the approved deliverables of the stages that inform it.

Parallel stages suit separate workstreams (`references/playbooks/multi-chat.md`).

## Progress Schema

```yaml
schema_version: "1.0"
initiative: string             # slug, e.g. "atlas-launch"
name: string                   # the PMM's name for it
scenario: enum                 # launch-new-product | reposition-competitor | improve-enablement | custom
created: ISO 8601 datetime
last_updated: ISO 8601 datetime

current_stage: string          # stage folder, e.g. "04-positioning-messaging"
current_deliverable: string    # template slug, e.g. "messaging-house"
path: list[string]             # stage folders in the order the PMM accepted

context:
  summary: string              # one or two sentences
  product: string
  audience: string
  why_now: string
  confirmed: boolean           # true once the PMM accepts the playback
  sources:
    - kind: enum               # product | research | win-loss | analytics | messaging | brand | competitor | customer | other
      ref: string              # file name or link
      note: string
      added: ISO 8601 date
  not_provided: list[string]   # kinds the PMM said they do not have

approvers:
  - name: string
    role: string
    stages: list[string]       # stage folders this person approves; empty = all

publishing:
  destination: enum            # claude | google | notion | confluence
  location: string             # folder, workspace, space or parent page; "not set" until asked

stages:
  <stage-folder>:              # e.g. 02-market-intelligence
    status: enum               # not_started | in_progress | complete | complete_with_open_items | skipped
    started: ISO 8601 datetime
    completed: ISO 8601 datetime
    skip_reason: string
    deliverables:
      <template-slug>:         # e.g. competitor-profiles
        status: enum           # not_started | in_progress | in_review | approved | published | skipped | deferred
        step: number           # 1 your answers, 2 draft (and the Independent Reviewer's critique) while in_progress; 3 your review, 4 Governance Check while in_review; where it stopped when deferred
        file: string           # e.g. initiatives/atlas-launch/02-market-intelligence/competitor-profiles.md
        url: string            # link once published, or the Claude doc/artifact link
        agent: string          # agent slug that owns (writes) it
        owner: string          # the person accountable for it; defaults to the PMM
        governance: enum       # not_run | pass | changes_needed
        approved_by: string
        approved_on: ISO 8601 datetime
        skip_reason: string
        # if deferred:
        missing: string
        owner: string          # "TBD" if unknown
        revisit_by: string     # stage folder
        open_item: string      # id in open_items
    exit_criteria:
      <criterion>:
        status: enum           # pass | fail | na | deferred
        evidence: string

open_items:
  - id: string                 # OI-1, OI-2 …
    stage: string
    item: string               # deliverable slug, exit criterion or named TBD
    missing: string
    owner: string
    revisit_by: string
    status: enum               # open | resolved
    resolved_on: ISO 8601 datetime
    accepted_risk:             # if carried past the launch decision
      by: string
      on: ISO 8601 datetime

workstreams:                   # only when more than one chat or person works on the initiative
  - id: string                 # name in lower case with hyphens, e.g. "positioning"
    name: string               # the PMM's name, e.g. "Positioning"
    owner: string              # which chat, or which person
    by: enum                   # claude | person
    lead: boolean
    stages: list[string]       # stage folders this workstream owns
    step: number
    steps: number
    status: enum               # planned | working | review | paused | blocked | done
    next: string
    updated: ISO 8601 datetime

todos:                         # things a person does outside the chat; check-off rows on the board
  - id: string                 # T-1, T-2 …
    text: string               # starts with a verb, e.g. "Send the approved battlecards to sales"
    detail: string             # due date first (the PMM's date, or "No due date yet"), then why it matters
    owner: string              # first name; empty until the PMM names who
    priority: enum             # Highest | High | Medium | Low | Lowest
    url: string                # optional link
    done: boolean              # ticked on the board, or the PMM said it is done in the chat
    done_at: ISO 8601 datetime

links:                         # board, published pages, shared folders
  - label: string
    url: string

connectors:                    # as checked in the latest session; never assumed
  claude_docs: enum            # connected | not_connected | not_used | not_checked
  google_drive: enum
  notion: enum
  confluence: enum
  web_search: enum
  checked_at: ISO 8601 datetime

settings:
  phone_view: boolean          # true = always use the short views
  freshness_overrides:         # PMM changes to the defaults in context-freshness.md
    - context: string
      stale_after: string
```

`publishing`, `approvers`, `path` and `workstreams` are also shown and changed through `settings` (below).

A deliverable the PMM did not ask for is `skipped` with `skip_reason: "not requested"`.

## Status Transitions

```
Deliverables:
  not_started → in_progress → in_review → approved → published
  in_review → in_progress                (PMM asks for changes)
  not_started | in_progress → deferred   (PMM: "I don't have this yet")
  deferred → in_progress                 (PMM: "I have it now")

Stages:
  not_started → in_progress → complete
  in_progress → complete_with_open_items (rest settled, at least one item deferred)
  complete_with_open_items → complete    (its open items resolved)
  not_started → skipped                  (PMM chose a path without this stage)
```

`approved` is set only by the PMM (or a named approver). `published` is set only by the Publisher, after approval.

## Exit Criteria (every stage)

| Criterion | Required |
|-----------|----------|
| Every deliverable in the accepted playback is approved, skipped or deferred | Yes |
| Every factual claim has a source or is labeled as an assumption | Yes (or defer) |
| Governance Check passed on every approved deliverable | Yes |
| The stage's output exists (below) | Yes (or defer) |

| Stage | Output that must exist |
|-------|------------------------|
| 01 | A shared definition of the initiative that frames every downstream decision |
| 02 | Structured evidence that informs audience definition and positioning |
| 03 | A clear target audience that shapes value propositions and messaging |
| 04 | A consistent market narrative for GTM planning, sales enablement and launch communications |
| 05 | Commercial structure aligned to customer value, ready for GTM planning |
| 06 | An orchestrated plan that sets the scope for enablement and launch |
| 07 | Field-ready materials that carry the narrative into customer conversations |
| 08 | A coordinated market moment with clear owners and review gates |
| 09 | Evidence of what is working, feeding the learning loop |
| 10 | Updated knowledge that strengthens the next cycle of intelligence and strategy |

A stage can advance when every deliverable and criterion is settled: approved, published, skipped, deferred, pass or N/A.

## Deferring Items ("Come back later")

Any deliverable or criterion in any stage can be deferred.

1. Ask one short question: what is missing, who can provide it, and by which stage to revisit.
2. Default `revisit_by` to the next stage the item informs.
3. Never block on an unknown owner. Record `owner: TBD` and continue.
4. Record the deferral and add an `open_items` entry.
5. Move on.

**Deliverables with gaps still get written.** The agent writes the rest and marks each gap inline as a named TBD: `**Win rate vs [Competitor]:** TBD (Sales Ops provides)`. Each gap becomes an open item.

## Open Items

| When | What the Orchestrator does |
|------|----------------------------|
| `status` or `board` | Shows open items above the stage list |
| `next` | Says how many items are open |
| The PMM reaches an item's `revisit_by` stage | Offers to resolve it first. An offer, never forced |
| The PMM says "I have it now" | Completes the item and marks it `resolved` |
| A stage's last open item is resolved | Moves the stage to `complete` |

### Before Launch: Decide per Item

When the PMM enters 08 Launch & Activation, the Orchestrator lists every open item. For each, the PMM chooses:

1. **Resolve now:** provide the information; the item becomes `resolved`
2. **Carry forward as an accepted risk:** the item stays `open` with `accepted_risk.by` and `accepted_risk.on`

This is a decision point, not a block.

## The Status Board

PMM OS is a conversation with an agent. The agent asks, the PMM answers, and the board shows where the initiative stands. Every platform shows the same board: as the PMM OS Board page in Claude (`assets/pmm-os-board.txt`), and as text in Claude Code, Cursor and ChatGPT.

**Tasks.** PMM OS is task based, like Product OS. **Task 0 is Start.** Then every deliverable on the accepted path is one task, numbered in path order: the deliverables of each stage on the path, in the order of the stage table. A stage that appears twice on a path (Scenario C: 07 → 03 → 04 → 07) keeps its deliverables at its last visit; the first visit is the audit. On the full path (Scenario A) the tasks run from Task 1, Initiative Brief, to Task 46, Messaging Refresh Recommendations. The numbers are fixed when the PMM accepts the playback, and the same numbers are used in the chat, on the board and in `task <n>`.

Every task runs the same steps: **Your answers → Draft → Your review → Governance Check → Approved** (then Published, after the PMM's yes).

| Status | Mark | Meaning |
|--------|------|---------|
| Approved, Published | ✓ | The PMM approved it; published once the Publisher has sent it |
| In progress | ● | Its agent is asking its questions, or Claude is drafting it |
| In review | ◐ | The draft waits for the PMM's review, or the Governance Check |
| Next | → | The task that follows the one in hand |
| Not started | ○ | Nothing asked or written yet |
| Deferred, Skipped | – | Waiting on missing information, or off the path, with the reason |

**On every turn, open with two lines:** the task in hand and its question, and the counts.

```
[Initiative] · Task 17 of 50 · Messaging House · Messaging Architect · question 2 of 3
Tasks: 16 approved · 1 in progress · 29 not started · Open items: 2
```

**Show the whole board** when the PMM asks (`board`, `status`), when a task finishes, and at the start of a session:

```
[Initiative] · Task 17 of 50 · Messaging House
Tasks: 16 approved · 1 in progress · 29 not started · Open items: 2

✓ T0       Start                      6 of 6 questions
✓ T1–T4    01 Intake & Alignment      4 of 4 approved
✓ T5–T10   02 Market Intelligence     6 of 6 approved
✓ T11–T14  03 Audience & ICP          3 of 4 · 1 deferred
● T15–T19  04 Positioning & Messaging 2 of 5 · T17 Messaging House, question 2 of 3
○ T20–T23  05 Pricing & Packaging     0 of 4
○ T24–T33  06 GTM Strategy            0 of 10
○ T34–T37  07 Sales Enablement        0 of 4
○ T38–T42  08 Launch & Activation     0 of 5
○ T43–T47  09 Measure & Optimize      0 of 5
○ T48–T50  10 Learn & Refresh         0 of 3
```

Rules:
1. **The numbers come from `progress.yaml`** (or the board), never from memory. Only deliverables in the accepted playback are counted.
2. **When a task finishes, show its result:** each deliverable with its link or file name, and one line on what it decided.
3. **One deliverable is in progress per workstream.** Say which, and which question of how many.
4. **The board is a status table, not advice.** It is the one place where a list runs past five lines.
5. **Never show a task as approved** before the PMM approved it, or a stage as complete while a task in it is in progress or a criterion failed.

### More Than One Workstream

When the initiative runs in more than one chat or with more than one person, the board adds one line per workstream under the counts (`references/playbooks/multi-chat.md`):

```
Workstreams
● Intelligence · this chat · 02 Market Intelligence · step 3 of 6
● Audience · Dana · 03 Audience & ICP · step 1 of 4 · 20 minutes ago
```

## On a Phone

PMMs also work from a phone, in the Claude and ChatGPT apps. The board, each stage and every document are one short reply away.

| Platform | How the PMM opens it |
|----------|---------------------|
| Claude, with the board | The PMM OS Board page beside the chat. It fits a phone: where the initiative is, the task in hand, the question Claude is waiting on, then one view at a time (Tasks first) |
| Claude chat, ChatGPT | Reply `board`, `task 17` or `docs` |
| Claude Code, Cursor | `/pmm-os:status --compact`, or the same three words |

```
board
[Initiative]
Task 17 of 50 · Messaging House
16 approved · 1 in progress · 33 to go

✓ T0 Start · 6 of 6
✓ 01 Intake · T1–4
✓ 02 Intelligence · T5–10
✓ 03 Audience · T11–14
● 04 Positioning · T15–19
○ 05 Pricing · T20–23
○ 06 GTM · T24–33
○ 07 Enablement · T34–37
○ 08 Launch · T38–42
○ 09 Measure · T43–47
○ 10 Learn · T48–50
```

```
task 17
● T17 Messaging House
Messaging Architect · 04
● Your answers · Q2 of 3
○ Draft
○ Your review
○ Governance Check
○ Approved
Q1 Main audience · answered
```

```
stage 04
● 04 Positioning · 2 of 5
✓ T15 Positioning Statement
✓ T16 Value Proposition
● T17 Messaging House · Q2
○ T18 Differentiation Matrix
○ T19 Audience Narratives
```

`docs` lists every document under its stage, with its status mark and its link or file name.

Rules for a narrow screen:
1. **No tables.** One item per line, the status mark first.
2. **Lines under 40 characters.**
3. **Claude chat and ChatGPT always use these short views.** Claude Code and Cursor use the wide board unless the PMM asks for `--compact` or says they are on a phone.
4. **After a view, repeat the open question** with its quick replies, so the PMM answers without scrolling back.
5. **Name the short replies** (`board`, `task <n>`, `stage <nn>`, `docs`) at the start of a session and when a task finishes.

### Short Replies

| Reply | What happens |
|-------|--------------|
| `board` | The whole board |
| `task <n>` | One task: its deliverable, agent, steps, questions and answers (`task 0` is Start) |
| `stage <nn>` | One stage and its tasks |
| `docs` | Every document with its link |
| `next` | Do the next recommended step |
| `connectors` | What is connected and what happens without it |
| `settings` | The saved settings |
| `status of <workstream>` | One workstream's line, checked |
| `approve` | Approve the deliverable just shown |
| `later` | Defer the current item |
| `recommended` or a number | Answer the open question |

## The Chat Asks, the Board Mirrors

The chat is where the PMM is asked and answers, as in Product OS. The board follows it.

1. **Ask every question in the chat**, with choices to tap in Claude and numbered options elsewhere (`references/playbooks/guided-questions.md`).
2. **Mirror it to the board in the same turn.** In Claude, write the question to `questions/<id>` with `task`, `deliverable`, `agent`, `n`, `total`, `text`, `options` and `status: open`; write `initiative/state` (`current`, `next`) too. As a file (Claude Code, Cursor), write the same into the board's `board-state` block. Fields: [artifact/README.md](https://github.com/johnedelatorre/pmm-os/blob/main/artifact/README.md).
3. **When the PMM answers in the chat,** mark the question `answered` with the answer in a few words, and update the Start answers (`start`: `done`, `total`, `answers`) or the task's status.
4. **The board never takes answers.** It shows the question in its "Claude is waiting for you, in your chat" card. Read the board first in every chat for where things stand, never for answers.
5. **When a task's questions are all answered,** set its step to the draft. The board's "Working on now" card then says what Claude does next ("Claude is drafting the Initiative Brief").

## Connectors and Settings

Every platform has one place that shows what PMM OS is connected to and how it is set up. In Claude the board lists them. In Claude chat and ChatGPT the PMM replies `connectors` or `settings`. In Claude Code and Cursor it is `/pmm-os:connectors` and `/pmm-os:settings`.

**Connectors**

| Connector | Used for | Without it |
|-----------|----------|------------|
| Claude docs and artifacts | Writing deliverables as docs and pages (default) | Available in Claude; elsewhere deliverables are files |
| Google Docs / Drive | Reading sources; publishing approved docs | The PMM shares files by upload; the Publisher gives a file to import |
| Notion | Reading sources; publishing approved docs | The Publisher gives Markdown to paste |
| Confluence | Reading sources; publishing approved docs | The Publisher gives each page to paste |
| Web search | Market and competitor research with sources | The agent works only from sources the PMM provides, and says so |

Each connector is `connected`, `not connected`, `not used` or `not checked`.

```
connectors
✓ Claude docs · connected
✓ Google Drive · connected
○ Notion · not connected
   I give you Markdown to paste.
– Confluence · not used
○ Web search · not checked
```

**Settings**

| Setting | Saved as |
|---------|----------|
| Publishing destination and location | `publishing` |
| Approvers | `approvers` |
| Stage path | `path` |
| Workstreams and owners | `workstreams` |
| Phone view (short views always) | Asked once; saved for the session |

Rules:
1. **Check, never assume.** A connector is `connected` only when the agent has that tool in this session. When it cannot tell, it says "not checked".
2. **A missing connector never blocks.** Say what happens without it, from the table above.
3. **Show connectors in one line at the start of a session**, in full on request, and again before any step that needs one.
4. **A setting changes through a question** with quick replies.
5. **Approval before publishing is not a setting.** It is always on.

## What Stays a Hard Stop

| Rule | Why |
|------|-----|
| Nothing is published without the PMM's explicit approval | Published documents reach other teams and the market; the PMM owns what goes out |
| Governance Check runs before publish | Claims, approvals and brand rules are checked before anything leaves the initiative folder |
| No invented facts, numbers, customers or results | `references/playbooks/evidence-and-claims.md` |

Deferring an item never bypasses these rules.

## Commands

| Command | Action |
|---------|--------|
| `/pmm-os:guide` | Start or resume guided mode |
| `/pmm-os:status` | Show progress |
| `/pmm-os:board` | Show or open the PMM OS Board |
| `/pmm-os:next` | Do the next recommended step |
| `/pmm-os:handover` | Hand over a workstream |

## Updating Progress

**Anything done in the chat is updated on the board, in the same turn.** The Board Keeper (`board-keeper`) owns this in every reply. After each change, update `progress.yaml` (or the board): one write per change, as it happens, never saved up for later.

1. **Questions:** a question asked (`questions` open, `next`); its answer (`answered`, the answer, the Start answers or the task's step); the playback (`path`, the numbered tasks, every deliverable on the path `not_started`, the rest `skipped`).
2. **Task started:** set `in_progress` step 1, `current_stage`, `current_deliverable`, its agent, and what it is and what it is for.
3. **Every step change:** step 2 for the draft and the Independent Reviewer's critique; `in_review` step 3 for the PMM's review, step 4 for the Governance Check; back to `in_progress` step 2 when the PMM asks for changes; `deferred` with the reason when something is missing. Update what is happening now and what is left each time.
4. **PMM approves:** run Governance Check; on pass set `approved`, `approved_by`, `approved_on`. **Published:** the Publisher sets `published` and `url` once the link opens.
5. **Open items:** each TBD, assumption, decision, risk or dependency added or resolved (`open_items`), and the deliverable's TBD count.
6. **To-dos:** whenever the work needs a person to do something outside the chat (share the win/loss notes, get legal sign-off, book customer interviews, collect analytics access, send the approved battlecards to sales), add a `todos` row without being asked: text starting with a verb, the owner's first name, the due date first and why it matters, a priority, a link when there is one. Before every write, read the to-dos; for each one newly done, say so in one line and act on it (resolve its open item, unblock a deferred task, start the step it was waiting for). When the PMM says in the chat that one is done, mark it done yourself.
7. **Everything else:** workstreams and handovers, connectors checked, settings changed, insights rewritten, links added, and where the initiative is and what you are waiting for.
8. **Stage settled:** check exit criteria, set the stage `complete` or `complete_with_open_items`, move `current_stage` to the next stage on the path, and offer any open items due there.

Always set `last_updated`. After each write, check it succeeded; if it failed, say so in one line and show the board as text. Never say the board is updated when the write did not succeed.
