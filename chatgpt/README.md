# PMM OS in ChatGPT

> **TL;DR:** Create a ChatGPT Project, paste [`project-instructions.md`](project-instructions.md) into its Instructions, upload the files in `pack/`, then say "Start PMM OS." ChatGPT asks one question at a time, writes each deliverable as a file, and waits for your yes at every step. A team lead can also set it up once as a custom GPT and share one link.

## What It Looks Like

1. **You say what you are working on**, or pick a starting scenario: Launch a New B2B SaaS Product, Reposition Against a New Competitor, Improve Sales Enablement
2. **ChatGPT asks, one question at a time**, with numbered choices and a recommended answer. Reply with a number, "recommended", or your own words
3. **You share what you have**: product docs, research, win/loss notes, current messaging
4. **ChatGPT plays back the plan.** Nothing is written before you say yes
5. **Each deliverable arrives as a file** you can open, download or edit in canvas, with a source for every claim

## Setup: a ChatGPT Project (about 10 minutes)

1. **Download PMM OS:** on the [repository page](https://github.com/hernancrist/PMM-OS) choose **Code → Download ZIP**, then unzip it. Open the `chatgpt` folder
2. **Create a Project** in ChatGPT (for example "PMM OS")
3. **Instructions:** open [`project-instructions.md`](project-instructions.md), copy everything below its line, and paste it into the project's **Instructions**
4. **Files:** upload the files in `pack/`
5. **Apps (optional):** connect Google Drive, Notion or Atlassian Rovo (Confluence) where your plan offers them. Without them, ChatGPT gives you the text to paste
6. **Start:** open a chat in the project and say *"Start PMM OS."*

## Setup for a Team: One Custom GPT

1. One person creates a custom GPT named "PMM OS"
2. They paste the text below the line in [`project-instructions.md`](project-instructions.md) into its Instructions
3. They upload the files in `pack/` as Knowledge
4. They share the GPT's link
5. Each PMM opens the link and says "Start PMM OS"

If your workspace cannot create custom GPTs, share a ChatGPT Project instead.

## On Your Phone

Set up once on a computer, then use the ChatGPT app. Short replies work any time: `board`, `task 4`, `docs`, `next`, `later`, `connectors`, `settings`. Replies are short lists that fit a phone screen.

## What Is in the Pack

The pack is built from the PMM OS source files by a script, so it always matches them. Each pack file bundles several source files; each bundled file starts with a line `FILE: <path>`.

| Pack file | Holds |
|-----------|-------|
| `01-how-to-work.md` | Clear Output style, guided questions, evidence and claims, current state only |
| `02-guided-workflow.md` | Start, the 10 stages, progress, the board, workstreams, handover, the PMM Orchestrator, and the run-the-OS and tracking agents |
| `03-governance-publishing.md` | Independent Reviewer, Governance Check, publishing, the Publisher, the producer agents (decks, dashboard, assets, brand voice), the document format |
| `04-intelligence-agents.md` | Stage 01–03 agents |
| `05-strategy-agents.md` | Stage 04–06 agents |
| `06-activation-agents.md` | Stage 07–08 agents |
| `07-optimization-agents.md` | Stage 09–10 agents |
| `08-templates-intelligence.md` | Stage 01–03 templates |
| `09-templates-strategy.md` | Stage 04–06 templates |
| `10-templates-activation-optimization.md` | Stage 07–10 templates |

## Which Plans It Fits

Check OpenAI's help pages for your plan's file limits, as they change. The pack is 10 files, which fits one upload. On a plan with fewer file slots, upload `01`, `02` and `03` first, then the agents and templates for the stages you are working on.

## How It Differs From Claude

| | ChatGPT | Claude |
|---|---------|--------|
| Choices | Numbered | Tap to choose |
| Deliverables | Files in the chat or canvas | Claude docs and pages |
| The board | Text, on request (`board`) | A live page |
| Progress between chats | A handover you paste into the next chat | Saved on the board |
| Agents | One role at a time | One at a time (all 48 with the plugin) |

The questions, the deliverables, the format and the approval rules are the same.
