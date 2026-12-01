# Installation

> **TL;DR:** Pick where you work. Claude: add the PMM OS plugin, or set up a Claude Project. ChatGPT: set up a Project with the instructions and file pack. Claude Code: add the `pmm-os` plugin. Cursor: download PMM OS into your project folder. Each path takes about 10 minutes, and none needs coding.

PMM OS is free and public. You download it; you do not need an account with us.

**Repository address:** https://github.com/johnedelatorre/pmm-os (public and free; you download or clone it, nobody outside the project can change it).

## Claude (web, desktop, mobile)

### Option 1: The plugin (fastest)

1. In Claude, open **Plugins** (left sidebar, or under Settings or Customize, depending on your app)
2. Choose **Add**, then **Add marketplace**, then **Add from a repository**
3. Paste `https://github.com/johnedelatorre/pmm-os` and choose **Sync**. If **PMM OS** shows an **Add** button, click it
4. Start a chat and say: *"Start PMM OS."*

### Option 2: A Claude Project

1. **Download PMM OS:** on the [repository page](https://github.com/johnedelatorre/pmm-os) choose **Code → Download ZIP**, then unzip it
2. **Show hidden folders:** on a Mac press **Cmd+Shift+.** in Finder; on Windows turn on **View → Show → Hidden items**. The agent files are in a folder named `.claude`
3. **Create a Project** in Claude (for example "PMM OS")
4. **Instructions:** open `claude-ai/project-instructions.md`, copy everything below its line, and paste it into the project's **Instructions**
5. **Knowledge:** upload the starter files listed in [claude-ai/README.md](../../claude-ai/README.md)
6. Start a chat in the project and say: *"Start PMM OS."*

To publish to Google Drive, Notion or Confluence, turn on that connector: [connectors.md](connectors.md).

## ChatGPT

**The plugin (recommended):**

1. **Download** [`chatgpt/pmm-os-chatgpt-plugin.zip`](../../chatgpt/pmm-os-chatgpt-plugin.zip) (Download raw file). Keep it as a `.zip`
2. In ChatGPT, open **Plugins** (sidebar, or Settings → Plugins)
3. Choose **Add → Upload plugin archive** and pick the file
4. Choose **Add plugin**, then **Install plugin**
5. Open a new chat and type *"@PMM OS Start PMM OS"* (type `@`, pick PMM OS). Without @PMM OS, ChatGPT does not use the plugin. ChatGPT gives you the PMM OS Board as a page to open beside the chat

Only a Skills tab? Upload [`chatgpt/pmm-os-chatgpt-skill.zip`](../../chatgpt/pmm-os-chatgpt-skill.zip) with **Add → Upload from your computer**.

**Without plugins, a Project:** create a ChatGPT Project, paste everything below the line in `chatgpt/project-instructions.md` into its **Instructions**, upload the files in `chatgpt/pack/`, and say *"Start PMM OS."*

Details and plan limits: [chatgpt/README.md](../../chatgpt/README.md).

## Claude Code

1. Open Claude Code in the folder where you want your initiatives to live
2. Add the marketplace: `/plugin marketplace add johnedelatorre/pmm-os`
3. Install the plugin: `/plugin install pmm-os@pmm-os`
4. Start: `/pmm-os:guide`

Your deliverables are saved in `initiatives/<initiative>/` in that folder. Commands: [commands.md](../reference/commands.md).

## Cursor

1. **Download PMM OS** (as above)
2. **Copy into your project folder:** the `.claude`, `.cursor`, `templates` and `docs` folders
3. Open the folder in Cursor. The rule in `.cursor/rules/pmm-os.mdc` loads PMM OS automatically
4. In the chat, say: *"Read `.claude/agents/pmm-orchestrator.md` and start PMM OS."*

## Check It Works

On any platform, the first reply after "Start PMM OS" should:
1. Ask Start question 1 of 6, with numbered or tappable choices
2. Show the connectors in one line

If it does not, the instructions were not loaded. Re-check the Instructions step for your platform.

## Updating

| Platform | How |
|----------|-----|
| Claude plugin | Turn on **Sync automatically** on the johnedelatorre/pmm-os marketplace (Customize → Plugins), or choose **Check for updates** there |
| Claude Project | Download again; replace the Instructions and the knowledge files |
| ChatGPT plugin | Download the new `chatgpt/pmm-os-chatgpt-plugin.zip`, remove PMM OS in Plugins, and upload the new file |
| ChatGPT Project | Download again; replace the Instructions and the pack files |
| Claude Code | Turn on auto-update: `/plugin` → **Marketplaces** → pmm-os → auto-update. Or now: `claude plugin update pmm-os@pmm-os` |
| Cursor | Download again; replace the copied folders |

Your initiatives are never changed by an update.
