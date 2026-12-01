<p align="center">
  <img src="docs/images/pmm-os-hero.svg" alt="PMM OS. Product Marketing. Reimagined with AI. Less time building documents, more time driving market impact. 48 AI agents, 46 deliverable templates, 10 connected stages in four layers." width="100%">
</p>

<h1 align="center">PMM OS</h1>

<p align="center">
  <b>The AI-powered operating system for product marketing.</b><br>
  Less time building documents. More time driving market impact.
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-4f6ff0?style=flat-square" alt="License: MIT"></a>
  <img src="https://img.shields.io/badge/Free%20%26%20public-yes-9b7af0?style=flat-square" alt="Free and public">
  <img src="https://img.shields.io/badge/Claude-ready-0f1420?style=flat-square" alt="Works in Claude">
  <img src="https://img.shields.io/badge/Claude%20Code-plugin-0f1420?style=flat-square" alt="Claude Code plugin">
  <img src="https://img.shields.io/badge/Cursor-ready-0f1420?style=flat-square" alt="Works in Cursor">
  <img src="https://img.shields.io/badge/ChatGPT-ready-0f1420?style=flat-square" alt="Works in ChatGPT">
</p>

<p align="center">
  <a href="#start-here">Start Here</a> ·
  <a href="#the-problem">The problem</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#the-pmm-lifecycle">The 10 stages</a> ·
  <a href="#all-agents">All agents</a> ·
  <a href="#the-pmm-os-board">The board</a> ·
  <a href="#commands">Commands</a> ·
  <a href="#the-vision">The vision</a>
</p>

> **TL;DR**
> 1. PMM OS is **48 AI agents** (29 stage agents, 4 PMM work agents and 15 system agents), **46 deliverable templates** and **10 connected stages**, from intake to learning.
> 2. You say *"Start PMM OS."* It asks six short questions, plays back the plan, then works one deliverable at a time.
> 3. Every claim has a source or is labeled an assumption. Nothing is invented.
> 4. You approve every deliverable. Nothing is published without your yes.
> 5. Works in **Claude**, **Claude Code**, **Cursor** and **ChatGPT**. Free, public, MIT-licensed.

**AI accelerates the work. Product marketers own the strategy.**

---

## Start Here

Three steps. Everything after this section is there when you need it.

### 1. Pick where you work

| Where you work | Your path | Setup | Steps |
|----------------|-----------|-------|-------|
| In the Claude app (web, desktop or phone) | **A · Claude** (recommended) | About 3 minutes | [Path A](#path-a--claude) |
| In a code editor, with Claude Code | **B · Claude Code** | About 5 minutes | [Path B](#path-b--claude-code) |
| In Cursor | **C · Cursor** | About 10 minutes | [Path C](#path-c--cursor) |
| In ChatGPT | **D · ChatGPT** | About 10 minutes | [Path D](#path-d--chatgpt) |

Not sure? If you do not use a terminal, pick **A**. The questions, the deliverables and the approval rules are the same on every path.

### 2. Have these ready (all optional)

1. **What you are working on**, in a sentence or two: the product, who it is for, why now
2. **What you already have**: product docs, research, win/loss notes, analytics, current messaging, brand guidelines
3. **Who approves the finished work**: names and roles
4. **Where finished documents go**: Claude docs (default), Google Docs or Drive, Notion, or Confluence

"I don't have that yet" is always a valid answer.

### 3. Follow your path

#### Path A · Claude

For PMMs who do not use a terminal. Claude leads, one question at a time, with choices to tap.

**Set it up once**

1. In Claude, open **Plugins** (left sidebar, or under Settings or Customize, depending on your app)
2. Choose **Add**, then **Add marketplace**, then **Add from a repository**
3. Paste `hernancrist/PMM-OS` and choose **Sync**. If **PMM OS** shows an **Add** button, click it
4. Optional: turn on the Google Drive, Notion or Atlassian (Confluence) connector to publish there

**Run an initiative**

1. Start a chat and say: *"Start PMM OS."*
2. Answer the six Start questions, then accept the playback
3. Each deliverable arrives as a Claude doc or page, with a source for every claim
4. Approve it, and Claude offers the next step and the publish plan

No plugins? Set up a **Claude Project** with the instructions and starter files instead: [claude-ai/README.md](claude-ai/README.md).

#### Path B · Claude Code

1. Open Claude Code in the folder where you want your initiatives to live
2. Add the marketplace:
   ```
   /plugin marketplace add hernancrist/PMM-OS
   ```
3. Install the plugin:
   ```
   /plugin install pmm-os@pmm-os
   ```
4. Start guided mode:
   ```
   /pmm-os:guide
   ```

All 48 agents run as subagents. Deliverables are saved in `initiatives/<initiative>/`.

#### Path C · Cursor

1. Download PMM OS: **Code → Download ZIP** on this page, then unzip it
2. Copy the `.claude`, `.cursor`, `templates` and `docs` folders into your project folder
3. Open the folder in Cursor. The rule in [`.cursor/rules/pmm-os.mdc`](.cursor/rules/pmm-os.mdc) loads PMM OS automatically
4. In the chat, say: *"Read `.claude/agents/pmm-orchestrator.md` and start PMM OS."*

#### Path D · ChatGPT

1. Download PMM OS (**Code → Download ZIP**), unzip it, and open the `chatgpt` folder
2. Create a **Project** in ChatGPT (for example "PMM OS")
3. Copy everything below the line in [`chatgpt/project-instructions.md`](chatgpt/project-instructions.md) into the project's **Instructions**
4. Upload the files in `chatgpt/pack/`
5. Start a chat and say: *"Start PMM OS."*

Team setup with one shared custom GPT: [chatgpt/README.md](chatgpt/README.md).

**Check it works.** On any path, the first reply after "Start PMM OS" asks Start question 1 of 6, with choices. If it does not, re-check the Instructions step. Full guide: [docs/setup/installation.md](docs/setup/installation.md).

<details>
<summary><b>How the paths compare</b></summary>

| | Claude | Claude Code | Cursor | ChatGPT |
|---|---|---|---|---|
| **How you ask** | Plain language, choices to tap | `/pmm-os:<command>` | Ask by role or purpose | Plain language, numbered choices |
| **Agents** | One agent at a time | All 48 as subagents | `.cursor/agents/` and `.cursor/rules/` | One role at a time, from the pack |
| **Deliverables** | Claude docs and pages | Markdown files in your folder | Markdown files in your folder | Files in the chat or canvas |
| **The board** | A live page | `/pmm-os:board` | On request | Text, on request |

More: [docs/guides/platform-compatibility.md](docs/guides/platform-compatibility.md).

</details>

---

## The Problem

**Product Marketing is strategic. The workflow isn't.**

Product Marketing teams are responsible for understanding markets, defining positioning, enabling sales, launching products, and driving adoption. Yet much of that work still happens across disconnected documents, tools, teams, and processes.

| | Problem | What happens |
|---|---------|--------------|
| **01** | **Fragmented Market Intelligence** | Customer insights, competitive intelligence, and industry research remain scattered across tools, documents, and teams. |
| **02** | **Repetitive Content Creation** | PMMs repeatedly build messaging frameworks, briefs, battlecards, GTM plans, and launch assets from scratch. |
| **03** | **Inconsistent Positioning** | Product narratives, customer-facing messages, and sales materials gradually become misaligned. |
| **04** | **Complex Cross-Functional Execution** | Coordinating Product, Sales, Marketing, Customer Success, and leadership requires significant manual effort. |
| **05** | **Disconnected Launch Processes** | Launch planning, enablement, execution, and measurement often exist as separate workflows. |
| **06** | **Limited Strategic Capacity** | Administrative and operational work consumes time that should be dedicated to market strategy, customer understanding, and business impact. |

> "The problem isn't a lack of tools. It's the absence of a connected operating system."

---

## The Solution

<p align="center">
  <img src="docs/images/layers.svg" alt="The four layers of PMM OS. Intelligence: market research, customer insights, competitors, audience segmentation, buyer intelligence. Strategy: positioning, messaging, value propositions, differentiation, pricing, packaging, GTM strategy. Activation: campaign planning, launch execution, sales enablement, stakeholder alignment, commercial assets. Optimization: performance measurement, competitive feedback, experiment results, adoption insights, continuous improvement." width="100%">
</p>

**One intelligent system. The entire PMM lifecycle.** PMM OS is an AI-native product marketing framework designed to orchestrate AI agents, reusable playbooks, structured knowledge, and repeatable workflows across the entire product marketing lifecycle.

| Layer | Focus | Stages |
|-------|-------|--------|
| **01 Intelligence** | Market research, customer insights, competitors, audience segmentation, and buyer intelligence. | 01 Intake & Alignment · 02 Market Intelligence · 03 Audience & ICP |
| **02 Strategy** | Positioning, messaging, value propositions, differentiation, pricing, packaging, and GTM strategy. | 04 Positioning & Messaging · 05 Pricing & Packaging · 06 GTM Strategy |
| **03 Activation** | Campaign planning, launch execution, sales enablement, stakeholder alignment, and commercial assets. | 07 Sales Enablement · 08 Launch & Activation |
| **04 Optimization** | Performance measurement, competitive feedback, experiment results, adoption insights, and continuous improvement. | 09 Measure & Optimize · 10 Learn & Refresh |

Every output informs the next decision. Every insight strengthens the system.

---

## How It Works

<p align="center">
  <img src="docs/images/how-it-works.svg" alt="How PMM OS works: 1. Bring your context. 2. Activate AI agents. 3. Review, approve, execute." width="100%">
</p>

**From context to execution. Without starting from zero.**

| Step | What happens | Covers |
|------|--------------|--------|
| **1. Bring your context** | Start with a product, business objective, competitive challenge, launch initiative, or an existing work-in-progress document. | Product description · Target audience · Competitive landscape · Business objectives · Existing sales and marketing assets |
| **2. Activate AI agents** | PMM OS assesses your context, identifies gaps, and coordinates AI agents and reusable playbooks to develop the appropriate strategy and deliverables. The PMM Orchestrator recommends the next action and the agents for it. | What is missing · What to prioritize · Which deliverables are required |
| **3. Review, approve, execute** | Review the recommendations, refine the outputs, approve key decisions, and move forward with consistent, connected product marketing assets. The Independent Reviewer and Governance Check run before you approve. | Refine outputs · Approve key decisions · Ship connected assets |

| AI draft | → | Human review | → | GTM deliverable |
|:--------:|:-:|:------------:|:-:|:---------------:|
| A draft positioning statement | | You edit and approve | | A launch messaging brief |

**AI accelerates the work. Product marketers own the strategy.**

---

## The PMM Lifecycle

<p align="center">
  <img src="docs/images/lifecycle.svg" alt="Start plus 10 stages in four layers: Intelligence 01 to 03, Strategy 04 to 06, Activation 07 to 08, Optimization 09 to 10." width="100%">
</p>

**One Operating System. Ten Connected Stages.** From understanding the market to measuring business impact, PMM OS supports the complete product marketing journey. Start comes first: six short questions and a playback you accept.

| Layer | Stages |
|-------|--------|
| **01 Intelligence** | 01 Intake & Alignment · 02 Market Intelligence · 03 Audience & ICP |
| **02 Strategy** | 04 Positioning & Messaging · 05 Pricing & Packaging · 06 GTM Strategy |
| **03 Activation** | 07 Sales Enablement · 08 Launch & Activation |
| **04 Optimization** | 09 Measure & Optimize · 10 Learn & Refresh |

Open a stage to see its objective, output, agents and deliverables.

<details>
<summary><b>01 · Intake & Alignment</b>: Business objectives, product context, stakeholder alignment.</summary>

**Output:** A shared definition of the initiative that frames every downstream decision. **Informs:** 02 Market Intelligence · 03 Audience & ICP.

| Agents | Deliverables |
|--------|--------------|
| [PMM Orchestrator](.claude/agents/pmm-orchestrator.md) · [Stakeholder Alignment Lead](.claude/agents/stakeholder-alignment-lead.md) · [Product Context Analyst](.claude/agents/product-context-analyst.md) | [Initiative Brief](templates/01-intake-alignment/initiative-brief.md) · [Objectives & Success Criteria](templates/01-intake-alignment/objectives-success-criteria.md) · [Stakeholder Map](templates/01-intake-alignment/stakeholder-map.md) · [Context Gap Assessment](templates/01-intake-alignment/context-gap-assessment.md) |

</details>

<details>
<summary><b>02 · Market Intelligence</b>: Competitive research, market trends, customer insights.</summary>

**Output:** Structured evidence that informs audience definition and positioning. **Informs:** 03 Audience & ICP · 04 Positioning & Messaging.

| Agents | Deliverables |
|--------|--------------|
| [Market Research Analyst](.claude/agents/market-research-analyst.md) · [Competitive Intelligence Analyst](.claude/agents/competitive-intelligence-analyst.md) · [Discovery Researcher](.claude/agents/discovery-researcher.md) · [Customer Insights Agent](.claude/agents/customer-insights-agent.md) | [Market Landscape](templates/02-market-intelligence/market-landscape.md) · [Competitor Profiles](templates/02-market-intelligence/competitor-profiles.md) · [Discovery Plan](templates/02-market-intelligence/discovery-plan.md) · [Interview Guide](templates/02-market-intelligence/interview-guide.md) · [Customer Insight Synthesis](templates/02-market-intelligence/customer-insight-synthesis.md) · [Trend Brief](templates/02-market-intelligence/trend-brief.md) |

</details>

<details>
<summary><b>03 · Audience & ICP</b>: Segmentation, personas, buying committees, buyer journeys.</summary>

**Output:** A clear target audience that shapes value propositions and messaging. **Informs:** 04 Positioning & Messaging · 05 Pricing & Packaging.

| Agents | Deliverables |
|--------|--------------|
| [ICP Strategist](.claude/agents/icp-strategist.md) · [Persona Researcher](.claude/agents/persona-researcher.md) · [Buyer Journey Designer](.claude/agents/buyer-journey-designer.md) | [ICP Definition](templates/03-audience-icp/icp-definition.md) · [Persona Profiles](templates/03-audience-icp/persona-profiles.md) · [Buying Committee Map](templates/03-audience-icp/buying-committee-map.md) · [Buyer Journey](templates/03-audience-icp/buyer-journey.md) |

</details>

<details>
<summary><b>04 · Positioning & Messaging</b>: Differentiation, value propositions, messaging architecture.</summary>

**Output:** A consistent market narrative that powers GTM planning, sales enablement, and launch communications. **Informs:** 05 Pricing & Packaging · 06 GTM Strategy.

| Agents | Deliverables |
|--------|--------------|
| [Positioning Strategist](.claude/agents/positioning-strategist.md) · [Messaging Architect](.claude/agents/messaging-architect.md) · with [Competitive Intelligence Analyst](.claude/agents/competitive-intelligence-analyst.md) and [Customer Insights Agent](.claude/agents/customer-insights-agent.md) | [Positioning Statement](templates/04-positioning-messaging/positioning-statement.md) · [Value Proposition Framework](templates/04-positioning-messaging/value-proposition-framework.md) · [Differentiation Matrix](templates/04-positioning-messaging/differentiation-matrix.md) · [Messaging House](templates/04-positioning-messaging/messaging-house.md) · [Audience-Specific Narratives](templates/04-positioning-messaging/audience-specific-narratives.md) |

</details>

<details>
<summary><b>05 · Pricing & Packaging</b>: Value-based pricing, offers, packaging strategy.</summary>

**Output:** Commercial structure aligned to customer value, ready for GTM planning. **Informs:** 06 GTM Strategy · 07 Sales Enablement.

| Agents | Deliverables |
|--------|--------------|
| [Pricing Strategist](.claude/agents/pricing-strategist.md) · [Packaging Analyst](.claude/agents/packaging-analyst.md) · [Value Modeling Agent](.claude/agents/value-modeling-agent.md) | [Value Metric Analysis](templates/05-pricing-packaging/value-metric-analysis.md) · [Packaging Options](templates/05-pricing-packaging/packaging-options.md) · [Pricing Rationale](templates/05-pricing-packaging/pricing-rationale.md) · [Offer Architecture](templates/05-pricing-packaging/offer-architecture.md) |

</details>

<details>
<summary><b>06 · GTM Strategy</b>: Market entry, channels, campaigns, launch planning.</summary>

**Output:** An orchestrated plan that sets the scope for enablement and launch. **Informs:** 07 Sales Enablement · 08 Launch & Activation.

| Agents | Deliverables |
|--------|--------------|
| [GTM Strategist](.claude/agents/gtm-strategist.md) · [Channel Planner](.claude/agents/channel-planner.md) · [Campaign Architect](.claude/agents/campaign-architect.md) · [Campaign Manager](.claude/agents/campaign-manager.md) · [Social Media Marketing Manager](.claude/agents/social-media-marketing-manager.md) | [GTM Plan](templates/06-gtm-strategy/gtm-plan.md) · [Channel Strategy](templates/06-gtm-strategy/channel-strategy.md) · [Campaign Framework](templates/06-gtm-strategy/campaign-framework.md) · [Launch Tiering](templates/06-gtm-strategy/launch-tiering.md) · [Campaign Brief](templates/06-gtm-strategy/campaign-brief.md) · [Social Media Plan](templates/06-gtm-strategy/social-media-plan.md) |

</details>

<details>
<summary><b>07 · Sales Enablement</b>: Battlecards, pitch narratives, objection handling, commercial assets.</summary>

**Output:** Field-ready materials that carry the narrative into customer conversations. **Informs:** 08 Launch & Activation · 09 Measure & Optimize.

| Agents | Deliverables |
|--------|--------------|
| [Sales Enablement Agent](.claude/agents/sales-enablement-agent.md) · [Battlecard Writer](.claude/agents/battlecard-writer.md) · [Pitch Narrative Designer](.claude/agents/pitch-narrative-designer.md) | [Competitive Battlecards](templates/07-sales-enablement/competitive-battlecards.md) · [Pitch Narrative](templates/07-sales-enablement/pitch-narrative.md) · [Objection Handling Guide](templates/07-sales-enablement/objection-handling-guide.md) · [Discovery Questions](templates/07-sales-enablement/discovery-questions.md) |

</details>

<details>
<summary><b>08 · Launch & Activation</b>: Readiness assessments, execution planning, communications.</summary>

**Output:** A coordinated market moment with clear owners and review gates. **Informs:** 09 Measure & Optimize · 10 Learn & Refresh.

| Agents | Deliverables |
|--------|--------------|
| [Launch Manager](.claude/agents/launch-manager.md) · [Readiness Assessor](.claude/agents/readiness-assessor.md) · [Communications Lead](.claude/agents/communications-lead.md) · with [Social Media Marketing Manager](.claude/agents/social-media-marketing-manager.md) and [Campaign Manager](.claude/agents/campaign-manager.md) | [Launch Readiness Checklist](templates/08-launch-activation/launch-readiness-checklist.md) · [Execution Timeline](templates/08-launch-activation/execution-timeline.md) · [Internal Comms](templates/08-launch-activation/internal-comms.md) · [External Announcement Draft](templates/08-launch-activation/external-announcement-draft.md) · [Content Calendar](templates/08-launch-activation/content-calendar.md) |

</details>

<details>
<summary><b>09 · Measure & Optimize</b>: Adoption, pipeline influence, conversion, performance insights.</summary>

**Output:** Evidence of what is working, feeding the learning loop. **Informs:** 10 Learn & Refresh.

| Agents | Deliverables |
|--------|--------------|
| [Performance Analyst](.claude/agents/performance-analyst.md) · [Experimentation Lead](.claude/agents/experimentation-lead.md) · [Adoption Insights Agent](.claude/agents/adoption-insights-agent.md) · [Campaign Tracker](.claude/agents/campaign-tracker.md) | [KPI Framework](templates/09-measure-optimize/kpi-framework.md) · [Performance Dashboard Spec](templates/09-measure-optimize/performance-dashboard-spec.md) · [Experiment Plan](templates/09-measure-optimize/experiment-plan.md) · [Campaign Tracker](templates/09-measure-optimize/campaign-tracker.md) · [Results Readout](templates/09-measure-optimize/results-readout.md) |

</details>

<details>
<summary><b>10 · Learn & Refresh</b>: Market feedback, lessons learned, continuous improvement.</summary>

**Output:** Updated knowledge that strengthens the next cycle of intelligence and strategy. **Informs:** 01 Intake & Alignment (next cycle).

| Agents | Deliverables |
|--------|--------------|
| [Retrospective Facilitator](.claude/agents/retrospective-facilitator.md) · [Win/Loss Analyst](.claude/agents/win-loss-analyst.md) · [Knowledge Curator](.claude/agents/knowledge-curator.md) | [Launch Retrospective](templates/10-learn-refresh/launch-retrospective.md) · [Win/Loss Synthesis](templates/10-learn-refresh/win-loss-synthesis.md) · [Messaging Refresh Recommendations](templates/10-learn-refresh/messaging-refresh-recommendations.md) |

</details>

Across every stage, the Independent Reviewer critiques each draft, **[Governance Check](.claude/agents/governance-check.md)** identifies the approval gates and checks every deliverable before approval and publishing, and **[the Publisher](.claude/agents/pmm-publisher.md)** publishes approved deliverables to your chosen destination.

---

## All Agents

**48 agents:** 29 stage agents (in the stages above, the PMM Orchestrator included), 4 PMM work agents and 15 system agents. Each asks before it writes; every deliverable waits for your approval. Competitive analysis is the Competitive Intelligence Analyst's.

### PMM Work Agents

| Agent | Stages | Does | Ask |
|-------|--------|------|-----|
| [Discovery Researcher](.claude/agents/discovery-researcher.md) | 02 | Customer interviews, surveys, win/loss calls, jobs-to-be-done discovery: the Discovery Plan and Interview Guide | `discovery` |
| [Campaign Manager](.claude/agents/campaign-manager.md) | 06 → 08 | Runs each campaign end to end, brief to go-live: the Campaign Brief | `campaign` |
| [Social Media Marketing Manager](.claude/agents/social-media-marketing-manager.md) | 06 → 08 | Social strategy, per-channel plan, content calendar, posts drafted from the Messaging House | `social` |
| [Campaign Tracker](.claude/agents/campaign-tracker.md) | 08 → 09 | One live tracker for every campaign type (email, paid, social, content, events, webinars, ABM, PR, partner), from real data only | `campaigns` |

### System Agents

They run across every stage. None owns a deliverable template.

| Group | Agent | Does | Ask |
|-------|-------|------|-----|
| Run the OS | [Board Keeper](.claude/agents/board-keeper.md) | Keeps the PMM OS Board and task list current; mirrors the chat's current task and question. You answer in the chat | `board` |
| Run the OS | [Workstream Coordinator](.claude/agents/workstream-coordinator.md) | Multi-chat workstreams, handovers, "status of <workstream>" | `workstreams`, `handover` |
| Run the OS | [Doc Librarian](.claude/agents/doc-librarian.md) | Registry of every deliverable, link and publish location; cleanup to final state | `docs`, `cleanup` |
| Run the OS | [Connector Setup Guide](.claude/agents/connector-setup-guide.md) | Checks Claude docs, Google Drive, Notion and Confluence connections and walks you through connecting one | `connectors` |
| Tracking | [Decision & Open-Items Logger](.claude/agents/decision-logger.md) | Decisions, TBDs and assumptions with owner and stage; resurfaces them before Launch | `decisions` |
| Tracking | [Risk Manager](.claude/agents/risk-manager.md) | Launch and GTM risks: owner, likelihood, impact, mitigation | `risks` |
| Tracking | [Dependency Tracker](.claude/agents/dependency-tracker.md) | Cross-team dependencies (Product, Sales, CS, Legal) blocking a stage | `dependencies` |
| Tracking | [Stakeholder Update Writer](.claude/agents/stakeholder-update-writer.md) | Short status updates to leadership from the board; not launch comms | `update` |
| Producers | [Presentation Designer](.claude/agents/presentation-designer.md) | Pitch and launch decks as slides from the approved Pitch Narrative and Messaging House | `deck` |
| Producers | [Dashboard Builder](.claude/agents/dashboard-builder.md) | The live performance dashboard as a Claude page; real data only, honest empty states | `dashboard` |
| Producers | [Content & Asset Writer](.claude/agents/content-asset-writer.md) | Landing page copy, emails, one-pagers, social posts from the approved Messaging House and Campaign Brief | `assets` |
| Producers | [Brand Voice Editor](.claude/agents/brand-voice-editor.md) | Checks customer-facing assets against the Messaging House voice before Governance Check | `voice` |
| Review | [Independent Reviewer](.claude/agents/independent-reviewer.md) | A fresh-eyes critique of each draft before you review it | `critique` |
| Review | [Governance Check](.claude/agents/governance-check.md) | Identifies the approval gates; checks every deliverable before approval and publishing. The final gate | `review` |
| Review | [Publisher](.claude/agents/pmm-publisher.md) | Publishes approved deliverables to your chosen destination, after your yes | `publish` |

Every agent by stage: [docs/guides/agents/README.md](docs/guides/agents/README.md). All templates: [templates/README.md](templates/README.md).

---

## Capabilities

<p align="center">
  <img src="docs/images/capabilities.svg" alt="Six capabilities: Market and Competitive Intelligence; Positioning and Messaging Architecture; GTM Planning and Orchestration; Sales Enablement Intelligence; AI-Powered Workflow Automation; Performance and Optimization." width="100%">
</p>

**Built for the work Product Marketers actually do.**

| Capability | What it does |
|------------|--------------|
| **Market & Competitive Intelligence** | Transform market signals and competitive research into structured insights, differentiated positioning, and strategic recommendations. |
| **Positioning & Messaging Architecture** | Build consistent value propositions, messaging frameworks, narratives, and differentiated product stories. |
| **GTM Planning & Orchestration** | Coordinate audience strategy, launch plans, channel activities, stakeholders, and success criteria. |
| **Sales Enablement Intelligence** | Develop battlecards, sales narratives, pitch materials, objection handling, and customer-facing content. |
| **AI-Powered Workflow Automation** | Accelerate structured drafting, reviews, gap assessments, and repeatable PMM activities through AI agents. |
| **Performance & Optimization** | Connect GTM objectives to measurable outcomes, analyze results, and translate feedback into strategic improvements. |

---

## The PMM OS Board

<p align="center">
  <img src="docs/images/pmm-os-board.png" alt="The PMM OS Board, empty: no initiative yet, the 10-stage progress bar, the next step, four numbers and the stage picker" width="100%">
</p>

In Claude, every initiative gets a live **PMM OS Board**: one page for the whole initiative.

1. **Where you are**: Start and the 10 stages, your path, and a progress bar
2. **The next step**: what Claude is waiting for from you
3. **Four numbers**: deliverables approved (of 46), in progress, open items, stages done (of 10)
4. **Every deliverable** with its status, link and where it is published
5. **Open items, workstreams and connectors**, each with an owner

It follows your light or dark setting and fits a phone. See the [phone version](docs/images/pmm-os-board-phone.png) and the [light version](docs/images/pmm-os-board-light.png). Short replies work anywhere, on a phone too: `board`, `task <n>`, `docs`, `next`, `connectors`, `settings`.

More: [artifact/README.md](artifact/README.md).

---

## Guided Mode

The **PMM Orchestrator** runs guided mode. Say *"Start PMM OS"* (or `/pmm-os:guide` in Claude Code).

1. **Start**: six short questions, one at a time, then a playback you accept
2. **Your path**: the stages for your scenario, one deliverable at a time
3. **Missing information never blocks**: reply `later` and it becomes an open item with an owner
4. **Before Launch**: you decide each open item: resolve now, or accept the risk

**Four starting scenarios**

| Scenario | Recommended path |
|----------|------------------|
| **A. Launch a New B2B SaaS Product** | The full path, 01 → 10 |
| **B. Reposition Against a New Competitor** | 02 → 04 → 07 |
| **C. Improve Sales Enablement** | 07 → 03 → 04 → 07 (audit, personas, persona-specific messaging, battlecards) |
| **D. Something else** | The Orchestrator recommends a path |

**See how PMM OS thinks.** Each scenario turns a product marketing challenge into a connected, actionable workflow:

<details>
<summary><b>Scenario A · Launch a New B2B SaaS Product</b></summary>

> "We're launching a new AI-powered enterprise software product and need to develop our market positioning and go-to-market strategy."

| # | Step | Agent | What happens |
|---|------|-------|--------------|
| 1 | Assess existing market and product context | PMM Orchestrator | Reviews the product brief and objectives. Context coverage: product ✓ · objectives ✓ · audience ◐ · competitors ✕ |
| 2 | Identify missing ICP and competitive information | ICP Strategist | Flags gaps: primary buyer persona undefined; no competitor shortlist. Requests 3 inputs before proceeding |
| 3 | Recommend AI agents | PMM Orchestrator | Activates Market Research Analyst, Competitive Intelligence Analyst, Positioning Strategist, GTM Strategist |
| 4 | Generate a proposed positioning framework | Positioning Strategist | For [target segment] who need [job-to-be-done], [Product] is the [category] that [key differentiator]. Placeholders require PMM validation |
| 5 | Map the required GTM deliverables | GTM Strategist | Messaging House · Launch Tiering · Pitch Narrative · External Announcement Draft · KPI Framework |
| 6 | Identify human review and approval gates | Governance Check | Gate 1: Positioning approval. Gate 2: Factual claims review. Gate 3: Launch go/no-go |

</details>

<details>
<summary><b>Scenario B · Reposition Against a New Competitor</b></summary>

> "A new competitor is entering our market with aggressive pricing and messaging. We need to sharpen our differentiation."

| # | Step | Agent | What happens |
|---|------|-------|--------------|
| 1 | Capture competitor signals | Competitive Intelligence Analyst | Structures the inputs: public pricing page, launch messaging, target segment claims |
| 2 | Compare against current positioning | Positioning Strategist | Maps overlap areas and where the existing narrative is vulnerable on price-led comparisons |
| 3 | Surface customer value evidence | Customer Insights Agent | Requests win/loss notes and customer quotes to ground differentiation in real outcomes |
| 4 | Propose sharpened differentiation | Messaging Architect | Drafts value pillars shifting from feature parity to total value and outcomes, for the PMM to validate |
| 5 | Approve and propagate updates | Governance Check | The PMM approves the revised narrative; dependent battlecards and pitch are flagged for refresh |

</details>

<details>
<summary><b>Scenario C · Improve Sales Enablement</b></summary>

> "Our sales team needs better competitive battlecards and clearer buyer-specific messaging."

| # | Step | Agent | What happens |
|---|------|-------|--------------|
| 1 | Audit existing enablement assets | Sales Enablement Agent | Inventories the assets; flags outdated claims and missing competitors |
| 2 | Connect research to buyer personas | Persona Researcher | Links buying committee roles to their priorities and likely objections |
| 3 | Generate persona-specific messaging | Messaging Architect | Creates message variants for the Economic Buyer, Technical Evaluator, and Champion |
| 4 | Draft competitive battlecards | Battlecard Writer | Structure: Why we win · Landmines · Objection responses · Proof points (to be validated) |
| 5 | Field review and release | Governance Check | Sales leadership review; the PMM approves claims before publishing to the field |

</details>

Guide: [docs/guides/guided-workflow.md](docs/guides/guided-workflow.md).

---

## The Differentiator

**Not another collection of prompts. A connected PMM operating model.**

| | What it means |
|---|---------------|
| **Specialized AI Roles** | Purpose-built agents support distinct PMM disciplines instead of relying on a single generic assistant. |
| **Guided Mode** | A context-aware workflow assesses the current state of an initiative, identifies missing information, and recommends the next action. |
| **Connected Knowledge** | Research, strategy, messaging, and launch deliverables are designed to reference shared context rather than exist independently. |
| **Reusable PMM Standards** | Consistent templates, frameworks, review criteria, and structured outputs improve repeatability. |
| **Human Decision Control** | PMMs retain responsibility for strategic choices, factual claims, approvals, and publication decisions. |

<p align="center">
  <img src="docs/images/loop.svg" alt="The learning loop: Context, Intelligence, Strategy, Execution, Measurement, Learning. Learning feeds the next cycle of context." width="70%">
</p>

Context → Intelligence → Strategy → Execution → Measurement → Learning. Learning feeds the next cycle of context.

---

## Multi-Workstream

An initiative can run in several chats, or with several people, without losing its place.

1. Each chat or person owns one workstream you name: "Intelligence", "Positioning", "Enablement", "Launch"
2. The handover lives on the PMM OS Board; a new chat starts from the board link and one prompt
3. Every chat reads the board first and writes only its own part
4. "Status of <workstream>" works in any chat
5. Stages that run in parallel: 02 + 03 once 01 is done; 07 + 08 preparation once 06 is done

Guide: [docs/guides/multi-workstream.md](docs/guides/multi-workstream.md).

---

## What It Always Does

| Always on | What it means for you |
|-----------|-----------------------|
| **Clear output style** | Next action first, numbered steps, short lists, one next step at the end. [Guide](docs/guides/clear-output-style.md) |
| **Guided questions** | It asks before it writes: one question at a time, short options, the recommended one marked, "I don't know yet" always allowed |
| **Never fake data** | No invented numbers, customers, quotes, competitors or results. Every claim has a source or an assumption label |
| **Approval gates** | You approve each deliverable. Governance Check runs first. Nothing publishes without your explicit yes |
| **Current state only** | Deliverables show the final state, with no version banners or change history |

Every deliverable opens with a standard header and TL;DR: [docs/reference/document-format.md](docs/reference/document-format.md).

---

## Designed for Impact

**Less operational friction. More strategic impact.**

| Objective | What it means |
|-----------|---------------|
| **Accelerate PMM Execution** | Reduce the time spent recreating standard research, planning, and enablement deliverables. |
| **Improve Strategic Consistency** | Connect market insights, customer understanding, positioning, and GTM execution. |
| **Strengthen Cross-Functional Alignment** | Create structured deliverables and review points that make coordination more predictable. |
| **Expand Strategic Capacity** | Help Product Marketing teams focus more attention on differentiation, customer value, and revenue outcomes. |

*Intended benefits and design objectives — not measured commercial results.*

---

## Publishing Destinations

After you approve, the Publisher sends deliverables where you chose:

| Destination | Setup |
|-------------|-------|
| Claude docs and artifacts | Default, no setup |
| Google Docs / Drive | Google Drive connector |
| Notion | Notion connector |
| Confluence | Confluence (Atlassian) connector |

Without a connector, the Publisher says what happens instead (a file, or text to paste) and never blocks. Setup: [docs/setup/connectors.md](docs/setup/connectors.md).

---

## Commands

In Claude Code, every command is `/pmm-os:<command>`. In Claude, Cursor and ChatGPT, say the same thing in plain words. 36 commands in all.

| Run the initiative | What it does |
|--------------------|--------------|
| `/pmm-os:new-initiative` | Start a new initiative |
| `/pmm-os:guide` | Start or resume guided mode |
| `/pmm-os:next` | Do the next step |
| `/pmm-os:status` | Where the initiative stands |
| `/pmm-os:board` | The PMM OS Board |
| `/pmm-os:docs` | Every document with its link |
| `/pmm-os:review` | Governance Check |
| `/pmm-os:critique` | A fresh-eyes critique of a draft |
| `/pmm-os:publish` | Publish approved deliverables (after your yes) |
| `/pmm-os:handover` | Hand over a session or workstream |
| `/pmm-os:cleanup` | Remove version history from deliverables |
| `/pmm-os:connectors` | What is connected, and how to connect one |
| `/pmm-os:settings` | Destination, approvers, path, workstreams |

| Keep it on track | What it does |
|------------------|--------------|
| `/pmm-os:workstreams` | Workstreams and their status |
| `/pmm-os:decisions` | Decisions and open items |
| `/pmm-os:risks` | Launch and GTM risks |
| `/pmm-os:dependencies` | What other teams owe the initiative |
| `/pmm-os:update` | A status update for leadership |

| PMM work | What it does |
|----------|--------------|
| `/pmm-os:discovery` | Plan customer interviews, surveys and win/loss calls |
| `/pmm-os:campaign` | Run one campaign from brief to go-live |
| `/pmm-os:social` | The Social Media Plan and Content Calendar |
| `/pmm-os:campaigns` | The live Campaign Tracker |
| `/pmm-os:deck` | A pitch or launch deck |
| `/pmm-os:dashboard` | The live performance dashboard |
| `/pmm-os:assets` | Landing pages, emails, one-pagers, social posts |
| `/pmm-os:voice` | The brand voice check |

One command per stage: `intake`, `intelligence`, `audience`, `positioning`, `pricing`, `gtm`, `enablement`, `launch`, `measure`, `learn` (for example `/pmm-os:positioning`). Full list: [docs/reference/commands.md](docs/reference/commands.md).
---

## Repo Map

```
PMM-OS/
├── .claude/
│   ├── agents/        # the 48 agents
│   ├── commands/      # the /pmm-os: commands
│   └── skills/        # playbooks: output style, guided questions, stages, publishing
├── .cursor/           # Cursor agents and rule
├── templates/         # the 46 deliverable templates, one folder per stage
├── artifact/          # the PMM OS Board page
├── claude-ai/         # setup for Claude
├── chatgpt/           # setup for ChatGPT
│   └── pack/          # the 10 files to upload (built by scripts/build-chatgpt-pack.py)
├── marketplace/
│   └── pmm-os/        # the Claude Code plugin (built by scripts/build-plugin.py)
├── .claude-plugin/    # marketplace.json and the plugin icon
├── initiatives/       # your own work (stays on your machine, not committed)
├── scripts/           # builds, generators and checks (validate.sh runs them all)
├── .github/workflows/ # runs scripts/validate.sh on every push and pull request
├── docs/
│   ├── guides/        # concept, guided workflow, multi-workstream, platforms, pipeline, agents
│   ├── reference/     # commands and document format
│   ├── setup/         # installation and connectors
│   └── images/        # the images in this README, and the plugin icon source
├── CLAUDE.md          # instructions every agent follows
├── NOTICE.md          # third-party attributions
└── LICENSE            # MIT
```

Your work is saved in `initiatives/<initiative>/`, one folder per stage, with `progress.yaml` tracking where you are. See [initiatives/README.md](initiatives/README.md).

---

## The Vision

**The future of Product Marketing isn't more tools. It's connected intelligence.** PMM OS explores a future where Product Marketing operates through a shared intelligence layer: one that connects research, positioning, GTM planning, sales enablement, and business performance.

| Horizon | What it is |
|---------|------------|
| **Current · AI-Powered PMM Framework** | This repo: AI agents, structured skills, templates, guided workflows and human approval gates, in Claude (with a live board), Claude Code, Cursor and ChatGPT. |
| **Next · Connected PMM Workspace** | A visual interface for collaborative initiatives, shared market intelligence, reusable messaging, launch planning, and workflow management. |
| **Future · Intelligent GTM Orchestration** | Potential integrations with CRM, analytics, product management, content systems, and commercial performance data. |

<details>
<summary><b>The thinking behind PMM OS</b></summary>

**Built from a Product Marketer's perspective.** PMM OS was designed around a simple observation: Product Marketing has become increasingly strategic, cross-functional, and data-intensive, but the operating model has not evolved at the same pace. The concept explores how AI-native workflows can help Product Marketing teams connect insight, strategy, execution, and measurement, without sacrificing human judgment.

| | Step | What it set out to do |
|---|------|-----------------------|
| 01 | **Problem Definition** | Identify repetitive work and disconnected workflows across the PMM lifecycle. |
| 02 | **Product Strategy** | Create a connected operating model rather than another isolated AI writing assistant. |
| 03 | **System Architecture** | Organize AI agents, skills, templates, and guided processes. |
| 04 | **Experience Design** | Make sophisticated workflows understandable through progressive guidance and human control. |
| 05 | **Business Vision** | Improve PMM operational efficiency, strategic alignment, and commercial execution. |

</details>

<h3 align="center">Better intelligence. Better positioning. Better go-to-market.</h3>

<p align="center">PMM OS is a vision for what Product Marketing can become when strategic expertise and AI-native workflows work together.</p>

The full concept, section by section: [docs/guides/concept.md](docs/guides/concept.md).

---

## Contributing

Free and public: clone or fork it. The repo itself accepts changes only from the maintainers.

---

## Credits

1. Concept and product strategy by **Hernán Cristaldi**, Product Marketing & GTM Leader, AI & Enterprise Technology ([LinkedIn](https://www.linkedin.com/in/hernanc-d182022/))
2. Clear Output style adapted from [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) (MIT)
3. Full attributions: [NOTICE.md](NOTICE.md)

## License

MIT License. Copyright © 2026 Hernán Cristaldi. See [LICENSE](LICENSE).
