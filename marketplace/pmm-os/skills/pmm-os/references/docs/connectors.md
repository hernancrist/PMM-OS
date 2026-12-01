# Connectors

> **TL;DR:** Connectors let PMM OS read your files and publish approved documents to Google Docs/Drive, Notion or Confluence. Claude docs need no setup. Every connector is optional: without one, PMM OS gives you a file or text to paste instead. Nothing is ever published without your yes.

## What Each Connector Does

| Connector | Reads | Publishes | Without it |
|-----------|-------|-----------|------------|
| Claude docs and artifacts | Your earlier deliverables | Docs and pages (default) | Outside Claude, deliverables are files |
| Google Docs / Drive | Docs and files you point to | A Google Doc per deliverable, one folder per initiative | Upload files yourself; you get a file to import |
| Notion | Pages you point to | A page per deliverable under one initiative page | You get Markdown to paste |
| Confluence | Pages you point to | A page per deliverable under one initiative page | You get each page's content to paste |
| Web search | Public pages, with links | Nothing | PMM OS works only from your sources, and says so |

Reply `connectors` any time to see what is connected in this chat.

## Claude

1. Open **Settings → Connectors** (or the **+** menu in a chat, then **Connectors**)
2. Find **Google Drive**, **Notion** or **Atlassian** (for Confluence) and choose **Connect**
3. Sign in and allow access when asked
4. In the chat, reply `connectors` to check it shows "connected"

If a connector is not in the list, your workspace admin may need to turn it on.

## ChatGPT

1. Open **Settings → Apps** (called Connectors on some plans)
2. Connect **Google Drive**, **Notion** or **Atlassian Rovo** (for Confluence), where your plan and region offer it
3. In the chat, reply `connectors` to check

## Claude Code and Cursor

These connect through MCP servers your team sets up. Ask whoever manages your tools to add the Google Drive, Notion or Atlassian server. Until then, the Publisher gives you files to upload or paste.

## Choosing Where Documents Go

PMM OS asks at Start step 5. To change it later, reply `settings` and pick **Destination**. You can also say where: a Drive folder, a Notion page, a Confluence space and parent page.

## How Publishing Works

1. You approve a deliverable
2. Governance Check confirms it is ready
3. The Publisher shows a plan: each page, create or update
4. You reply "publish"
5. You get the list of links

Existing pages are updated in place, never duplicated. Nothing is deleted.

## Privacy

Connectors read only what you point PMM OS to, or what a step needs. Do not share passwords or private customer data in a chat.
