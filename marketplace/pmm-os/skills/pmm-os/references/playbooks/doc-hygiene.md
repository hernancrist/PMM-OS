# Skill: Doc Hygiene

Keep every PMM OS deliverable and published page in its current, final state only, and clean up the ones that are not.

**Prevention is always on.** Every agent that writes or publishes a deliverable follows the rules below (see "Current State Only" in `references/playbooks/clear-output.md`). The cleanup procedure runs through `/pmm-os:cleanup`.

## When to Use

- After a change in direction that touched several deliverables (new competitor, new segment, new pricing)
- Readers say a document is confusing, or they cannot tell which part is current
- Before publishing deliverables that went through several drafts
- Any time a document carries version banners, history blocks or change tags

## Why

A Messaging House is read to answer "what do we say now?" Version banners, old summaries and change tags force every reader to compare versions in their head. The destination's page history (Google Docs, Notion, Confluence, Claude docs) already keeps every earlier version. The body shows the final state only.

## Scope

| Applies to (living deliverables) | Does not apply to (records of change) |
|----------------------------------|----------------------------------------|
| Every deliverable in Stages 01–09 | Launch Retrospective |
| Messaging Refresh Recommendations (its recommendations stay; no history of the document itself) | Results Readout comparisons of before and after, which are its content |
| Pages published from these deliverables | Session handovers and status files |

---

## Ground Rules

1. **Current state only.** The body states what is true now.
2. **Invent nothing.** A cleanup only deletes text or minimally rewords existing text. No new facts, numbers, names, owners or rationale.
3. **Use the document's own markers.** Remove an item only when the document marks it retired, replaced, removed or dropped. Never guess.
4. **PMM approval before any published page changes.** Show the cleaned content and the list of removed items. Write nothing until the PMM approves.
5. **Update in place.** Republish to the same page. Never create a replacement page. Never delete a page; deletion is the PMM's action.

---

## The 8 Rules

### 1. Delete version banners and history blocks

| Bad | Good |
|-----|------|
| `> v3: repositioned against [Competitor]. v2 text below kept for reference.` | *(deleted)* |
| A second "TL;DR (old)" | One TL;DR, the current one |

### 2. State the current value, not the change

| Bad | Good |
|-----|------|
| `The tagline was "[old line]", now "[new line]".` | `Tagline: "[new line]".` |
| `Pillar 2 (replaces the old pricing pillar)` | `Pillar 2` |

### 3. Remove retired items entirely

Delete retired pillars, personas, competitors, channels and rows. Before deleting one, check the other deliverables in the initiative so every document drops it together.

### 4. Keep Deferred items, labelled plainly

Deferred is a current status. Keep it, labelled just `Deferred`.

### 5. Drop disposition tags

Drop New / Updated / Revised / Amended tags from headings and rows. If an Amended tag changes wording, apply the wording, then drop the tag.

| Bad | Good |
|-----|------|
| `## Proof Points (Updated)` | `## Proof Points` |

### 6. Remove version tokens from prose

Remove `v1`, `v2`, `draft 3`, `rev 2` from titles and text. Keep the `Last updated` date in the header. Never change links, file names or product names that contain a number.

### 7. Make every TBD name what is undecided

| Bad | Good |
|-----|------|
| `Price: TBD` | `Price for [Package name]: TBD (Finance approves after the Value Metric Analysis)` |

### 8. Leave the document valid

Fix links that pointed at deleted sections. Keep tables whole. If a deletion makes a stated count wrong ("4 pillars"), delete the count rather than recompute it, unless the correct count is already stated in the document.

---

## Cleanup Procedure

1. **Inventory.** List the initiative's deliverables (`initiatives/<slug>/<stage-folder>/*.md`, or the Claude docs on the board) and the published pages in `links`.
2. **Clean the source deliverables.** Apply the 8 rules file by file, in place. Record every retired item you delete and every point you were unsure about. Do not guess on unsure points; list them.
3. **Check nothing was invented.** Compare each cleaned deliverable with the original: every added word must be a minimal reword under rules 2, 5 or 7. Anything else is reverted.
4. **Published pages.** Rebuild from the cleaned deliverables and republish in place through the Publisher (`references/playbooks/publishing.md`), after the PMM approves.
5. **Report.** Per document: size before and after, items removed, unsure points.

## Quality Checklist

- [ ] One TL;DR, the current one
- [ ] No version banners, history blocks or version notes
- [ ] No change narratives; every name and value is the current one
- [ ] No retired items; Deferred items labelled plainly
- [ ] No disposition tags; amended wording applied
- [ ] Every TBD names what is undecided and who provides it
- [ ] Links and tables valid
- [ ] Nothing invented
- [ ] PMM approved before any published page changed

## Related

- `references/playbooks/clear-output.md`: always-on style, including "Current State Only"
- `references/playbooks/publishing.md`: republishing pages in place
- `references/docs/document-format.md`: the standard header
