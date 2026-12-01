# PMM OS in ChatGPT

> **TL;DR:** Download [`pmm-os-chatgpt-plugin.zip`](pmm-os-chatgpt-plugin.zip), then in ChatGPT open **Plugins → Add → Upload plugin archive**, choose the file, and choose **Add plugin**, then **Install plugin**. Open a new chat and type **@PMM OS Start PMM OS** (type `@`, pick PMM OS, then "Start PMM OS"). It is the same PMM OS as in Claude: the same agents, questions, deliverables, Governance Check and approval rules, and the same PMM OS Board, which ChatGPT gives you as a page to open beside the chat.

## What It Looks Like

1. **You type "@PMM OS Start PMM OS"**, and ChatGPT gives you the **PMM OS Board** (`pmm-os-board.html`). Open it in a browser tab next to ChatGPT
2. **ChatGPT asks, one question at a time**, with numbered choices and a recommended answer. Reply with a number, "recommended", or your own words
3. **You share what you have**: product docs, research, win/loss notes, current messaging
4. **ChatGPT plays back the plan.** Nothing is written before you say yes
5. **Each deliverable arrives as a file** you can open, download or edit in canvas, with a source for every claim. The board shows every task, step and to-do; say `board` for a fresh copy

## Setup: the PMM OS plugin (about 5 minutes)

![The 7 steps to add PMM OS to ChatGPT](../docs/images/setup/setup-overview-chatgpt.png)

1. **Download the plugin:** open [`pmm-os-chatgpt-plugin.zip`](pmm-os-chatgpt-plugin.zip) on GitHub and choose **Download raw file**. Keep it as a `.zip` file
2. **Open Plugins:** in ChatGPT, choose **Plugins** in the left sidebar. Not there? Open **Settings**, then **Plugins**
3. **Upload it:** choose **Add**, then **Upload plugin archive**, and pick `pmm-os-chatgpt-plugin.zip`
4. **Install it:** choose **Add plugin**, then **Install plugin**
5. **Start:** open a new chat, type **@**, pick **PMM OS**, then type **Start PMM OS**. Without @PMM OS, ChatGPT answers on its own and does not use the plugin. Or open **PMM OS** in **Plugins** and choose **Try in chat**: it opens a chat with the start ready to send

![The PMM OS page in ChatGPT Plugins, with Try in chat](../docs/images/setup/gpt-5b-try-in-chat.png)

You should see: Start question 1 of 6, "What are you working on?", with numbered choices, and the board file to open.

**Only the skill, not the whole plugin?** Some workspaces show only **Plugins → Skills**. There, choose **Add → Upload from your computer** and pick [`pmm-os-chatgpt-skill.zip`](pmm-os-chatgpt-skill.zip). It holds the same PMM OS.

**Which plans have it:** plugins and skills depend on your ChatGPT plan and your workspace's settings, and OpenAI changes them. On Business, Enterprise and Edu, an admin may need to turn on skill uploads (Permissions & roles). If you do not see Plugins or Skills at all, use a ChatGPT Project instead (below).

## Without plugins: a ChatGPT Project (about 10 minutes)

1. **Download PMM OS:** on the [repository page](https://github.com/johnedelatorre/pmm-os) choose **Code → Download ZIP**, then unzip it. Open the `chatgpt` folder
2. **Create a Project** in ChatGPT (for example "PMM OS")
3. **Instructions:** open [`project-instructions.md`](project-instructions.md), copy everything below its line, and paste it into the project's **Instructions**
4. **Files:** upload the files in `pack/`
5. **Start:** open a chat in the project and say *"Start PMM OS."*

A Project gives the board as text (`board`). A team lead can also make it one custom GPT: paste the same instructions, upload `pack/` as Knowledge, and share the GPT's link.

## Apps (optional)

Connect Google Drive, Notion or Atlassian Rovo (Confluence) in ChatGPT (**Settings → Apps**) where your plan offers them, so PMM OS can publish approved work there. Without them, ChatGPT gives you the text to paste.

## On Your Phone

Set up once on a computer, then use the ChatGPT app. Short replies work any time: `board`, `task 4`, `docs`, `next`, `later`, `connectors`, `settings`. Replies are short lists that fit a phone screen.

## What Is in the Plugin

The plugin is built by `scripts/build-chatgpt-plugin.py` from the same files as the Claude plugin, so the two always match. Unzipped, it is in [`plugin/pmm-os/`](plugin/pmm-os/).

| Part | Holds |
|------|-------|
| `plugin.json` | Its name, version and description |
| `skills/pmm-os/SKILL.md` | How ChatGPT runs PMM OS: Start, the 10 stages, the board, approval and publishing |
| `skills/pmm-os/references/` | Every agent, playbook, command and deliverable template |
| `skills/pmm-os/assets/pmm-os-board.html` | The PMM OS Board page |
| `skills/pmm-os/scripts/board.py` | Puts the initiative's state into the board page |

## How It Differs From Claude

| | ChatGPT | Claude |
|---|---------|--------|
| Choices | Numbered | Tap to choose |
| Deliverables | Files in the chat or canvas | Claude docs and pages |
| The board | The same page, as a file ChatGPT refreshes (`board`) | The same page, live beside the chat |
| To-dos | Tell ChatGPT one is done | Tick it on the board |
| Progress between chats | `board-state.json` and a handover you add to the next chat | Saved on the board |

The agents, the questions, the deliverables, the format and the approval rules are the same.
