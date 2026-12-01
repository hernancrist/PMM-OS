# Skill: Publishing

> **TL;DR:** After the PMM approves a deliverable and Governance Check passes, the Publisher (`pmm-publisher`) sends it to the PMM's chosen destination: Claude docs and artifacts (default, no setup), Google Docs/Drive, Notion or Confluence. It shows a publish plan first and writes nothing until the PMM says yes. When the connector is missing, it says what happens instead and never blocks.

## When to Use

- A deliverable is approved and the PMM wants it shared
- The PMM asks to publish a stage, or the whole initiative
- An approved deliverable changed and its published page must be updated

## Ground Rules

1. **Approval first.** Only deliverables with status `approved` are published. The Publisher shows the publish plan and waits for an explicit "yes" or "publish". Silence is not approval.
2. **Governance Check first.** Every deliverable in the plan has `governance: pass` (`references/playbooks/governance-review.md`).
3. **Check the connector, never assume it.** A destination is available only when its tool is in this session.
4. **Update in place.** Find the page by the link in `progress.yaml` first, then by title. Update it; never create a duplicate.
5. **Record every link** in `progress.yaml` (`url` on the deliverable, and `links`).
6. **Final documents only.** Drafts, review notes and working files are never published.

## Destinations

| Destination | What it creates | Needs | Without it |
|-------------|-----------------|-------|------------|
| **Claude docs and artifacts** (default) | A Claude doc per deliverable; a page (artifact) for the Messaging House and Competitive Battlecards | Nothing: works in Claude | In Claude Code, Cursor and ChatGPT the deliverable is a Markdown file the PMM can paste anywhere |
| **Google Docs / Drive** | A Google Doc per deliverable, in one folder per initiative with a subfolder per stage | The Google Drive connector | A `.md` or `.docx` file to upload, and the folder layout to follow |
| **Notion** | A page per deliverable under one parent page per initiative | The Notion connector | Markdown to paste into Notion, which keeps headings and tables |
| **Confluence** | A page per deliverable under one parent page per initiative | The Confluence (Atlassian) connector | Each page's content to paste, in order |

The PMM picks the destination at Start step 5 (`references/playbooks/guided-workflow.md`) and can change it any time with `settings`.

## The Publish Plan

Before writing anything, show:

```
Publish plan · [Initiative] → [Destination: location]

1. [Initiative] — Initiative Brief · create
2. [Initiative] — Messaging House · update (approved [YYYY-MM-DD])
3. [Initiative] — Competitive Battlecards · create (page)

Governance Check: passed on all 3
Reply "publish" to go ahead, or name what to leave out.
```

Rules:
1. One line per page: title, create or update.
2. Lead with the count when there are more than 5 pages, and group by stage.
3. Approval covers only what was shown.

## Page Structure

Pages follow `references/docs/document-format.md` §5: one parent page per initiative (the Initiative Brief), one group per stage in stage order, titles `[Initiative] — [Deliverable]`. A stage with no approved deliverables is left out.

## After Publishing

1. Set each deliverable's status to `published` and record its `url`.
2. Show the result: each page with its link, as one list.
3. Update the PMM OS Board (Claude) or `progress.yaml`.

```
Published 3 of 3 to Google Drive · [Initiative]

1. Initiative Brief · [link]
2. Messaging House · [link]
3. Competitive Battlecards · [link]

Next: share the folder link with [Approver]. [link]
```

## When Something Fails

State the cause and the fix in one line, then keep going with the rest:

- "Not published: Notion is not connected. Fix: connect Notion (`references/docs/connectors.md`), or reply `copy` for the Markdown."
- "Not published: no access to the [Space] space. Fix: ask the space owner for edit access, or pick another location."

Never report a page as published unless the write succeeded and the link opens.

## Quality Checklist

- [ ] Every deliverable in the plan is `approved` with `governance: pass`
- [ ] The PMM said yes to this exact plan
- [ ] The connector was checked in this session
- [ ] Existing pages updated in place; no duplicates
- [ ] Every link recorded in `progress.yaml`
- [ ] Titles follow `[Initiative] — [Deliverable]`; stages in order
- [ ] A missing connector gave a fallback, never a dead end

## Related

- `/pmm-os:publish`: the command
- `references/agents/pmm-publisher.md`: the Publisher agent
- `references/docs/connectors.md`: connecting Google, Notion and Confluence
