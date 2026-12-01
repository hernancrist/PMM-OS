# PMM OS in Claude

> **TL;DR:** Add the PMM OS plugin, or create a Claude Project with the instructions in [`project-instructions.md`](project-instructions.md) and the starter files below. Then say "Start PMM OS." Claude asks one question at a time with choices to tap, writes each deliverable as a Claude doc or page, keeps a live PMM OS Board, and publishes only after your yes. Works on the web, the desktop app and your phone.

## Fastest: Add the Plugin

1. In Claude (claude.ai or the desktop app), open **Plugins**. It is in the left sidebar, or under Settings or Customize, depending on your app
2. Choose **Add**, then **Add marketplace**, then **Add from a repository**
3. Paste `https://github.com/johnedelatorre/pmm-os` and choose **Sync**. If **PMM OS** shows an **Add** button, click it. Or download the repo ZIP and choose **Add**, then **Upload plugin**
4. Open a new chat and type *"Start PMM OS"*

Claude opens your PMM OS Board beside the chat, then asks the first question, "What are you working on?", with choices to tap. The plugin carries every agent, playbook and template. You do not create a Project or upload files.

## What It Looks Like

1. **You say what you are working on**, in plain words, or tap one of the starting scenarios: Launch a New B2B SaaS Product, Reposition Against a New Competitor, Improve Sales Enablement
2. **Claude asks, one question at a time**, each with its place ("Question 2 of 6") and a recommended answer. Tap a choice or type your own
3. **You share what you have**: product docs, research, win/loss notes, current messaging. Claude says what it found and what is missing
4. **Claude plays back the plan**: the stages, the deliverables, who approves. Nothing is written before you say yes
5. **Each deliverable arrives as a Claude doc** (or a page, for the Messaging House and Competitive Battlecards), with sources for every claim. You approve it, and Claude offers to publish it

## The Live Board

Claude keeps a **PMM OS Board** page for each initiative, beside the chat: the task in hand, the question Claude is waiting on, Start and the 10 stages with their status and numbers, every task and document with its link, open items, workstreams, and what is connected. You answer in the chat; the board follows. Open it any time, on any device. Several chats can work on one initiative; each reads the board first and writes its own part.

## On Your Phone

Set up once on a computer, then work from the Claude app on iOS or Android. Short replies work any time:

| Reply | Shows |
|-------|-------|
| `board` | Every stage and its status |
| `task 17` | One task: its questions, answers and steps (`task 0` is Start) |
| `stage 04` | One stage and its documents |
| `docs` | Every document with its link |
| `next` | Does the next step |
| `later` | Saves the current item for later |
| `connectors` | What is connected |
| `settings` | Where documents go, approvers, path |

## Setup Without the Plugin: A Claude Project

1. **Download PMM OS:** on the [repository page](https://github.com/johnedelatorre/pmm-os) choose **Code → Download ZIP**, then unzip it
2. **Show hidden folders:** on a Mac press **Cmd+Shift+.** in Finder; on Windows turn on **View → Show → Hidden items**. The agent files are in a folder named `.claude`
3. **Create a Project** in Claude (for example "PMM OS – Product Marketing")
4. **Instructions:** open [`project-instructions.md`](project-instructions.md), copy everything below its line, and paste it into the project's **Instructions**
5. **Knowledge:** upload the starter files below
6. **Connectors (optional):** turn on Google Drive, Notion or Atlassian (Confluence) to publish there ([connectors guide](../docs/setup/connectors.md))
7. **Start:** open a chat in the project and say *"Start PMM OS."*

**Tip:** copy the starter files into one new folder first, then upload that folder's contents in one go.

## Starter Knowledge Set

These cover Start, Stage 01, Governance Check and publishing.

**Playbooks and format**

| File | What it sets |
|------|--------------|
| `.claude/skills/clear-output.md` | How every reply and document is written |
| `.claude/skills/guided-questions.md` | Every agent asks before it writes |
| `.claude/skills/guided-workflow.md` | Start, the 10 stages, progress, the board |
| `.claude/skills/multi-chat.md` | Workstreams across chats |
| `.claude/skills/evidence-and-claims.md` | Sources or labeled assumptions; no invented data |
| `.claude/skills/governance-review.md` | Approval gates and checks |
| `.claude/skills/publishing.md` | Where approved documents go |
| `.claude/skills/doc-hygiene.md` | Current state only |
| `docs/reference/document-format.md` | The standard document header |

**Agents** (`.claude/agents/`)

| File | Role |
|------|------|
| `pmm-orchestrator.md` | Guides you through every stage |
| `stakeholder-alignment-lead.md` | Objectives & Success Criteria, Stakeholder Map |
| `product-context-analyst.md` | Initiative Brief |
| `governance-check.md` | Checks before approval and publishing |
| `pmm-publisher.md` | Publishes after your yes |
| `board-keeper.md`, `doc-librarian.md`, `connector-setup-guide.md` | The board, your documents, connectors |
| `independent-reviewer.md`, `decision-logger.md` | A fresh-eyes critique of each draft; decisions and open items |

**Templates** (`templates/01-intake-alignment/`): all four.

## Add More as You Go

Upload a stage's agents and templates when you reach it. If you ask for an agent whose file is not uploaded, Claude names the file to add.

| Stage | Agents | Templates folder |
|-------|--------|------------------|
| 02 Market Intelligence | `market-research-analyst`, `competitive-intelligence-analyst`, `discovery-researcher`, `customer-insights-agent` | `templates/02-market-intelligence/` |
| 03 Audience & ICP | `icp-strategist`, `persona-researcher`, `buyer-journey-designer` | `templates/03-audience-icp/` |
| 04 Positioning & Messaging | `positioning-strategist`, `messaging-architect` | `templates/04-positioning-messaging/` |
| 05 Pricing & Packaging | `pricing-strategist`, `packaging-analyst`, `value-modeling-agent` | `templates/05-pricing-packaging/` |
| 06 GTM Strategy | `gtm-strategist`, `channel-planner`, `campaign-architect`, `campaign-manager`, `social-media-marketing-manager`, `video-campaign-agent` | `templates/06-gtm-strategy/` |
| 07 Sales Enablement | `sales-enablement-agent`, `battlecard-writer`, `pitch-narrative-designer` | `templates/07-sales-enablement/` |
| 08 Launch & Activation | `launch-manager`, `readiness-assessor`, `communications-lead`, `content-asset-writer`, `brand-voice-editor`, `presentation-designer` | `templates/08-launch-activation/` |
| 09 Measure & Optimize | `performance-analyst`, `experimentation-lead`, `adoption-insights-agent`, `campaign-tracker`, `dashboard-builder` | `templates/09-measure-optimize/` |
| 10 Learn & Refresh | `retrospective-facilitator`, `win-loss-analyst`, `knowledge-curator` | `templates/10-learn-refresh/` |

Upload the other system agents when you need them: `workstream-coordinator`, `risk-manager`, `dependency-tracker`, `stakeholder-update-writer` (all agents: `docs/guides/agents/README.md`).

For the live board, also upload `artifact/pmm-os-board.html` and `artifact/README.md`.

## Good to Know

1. **No slash commands here.** Ask in plain language or use the short replies
2. **Approval is always on.** Claude shows a publish plan and waits for your yes
3. **No invented data.** If something is not in your sources, Claude says so and asks
4. **Saving progress:** the board keeps it. Without the board, ask for the handover at the end of a session and add it to the next chat
