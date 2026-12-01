#!/usr/bin/env python3
"""Generate the 50 deliverable templates, templates/README.md and the 10 stage playbooks
(.claude/skills/stage-*.md) from the data in this folder.

Usage:
    python3 scripts/templates/gen.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data_stages import STAGES, AGENTS, T, ORDER
from data_playbooks import P
import bodies_a, bodies_b, bodies_c, bodies_d, bodies_e

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
B = {}
for m in (bodies_a, bodies_b, bodies_c, bodies_d, bodies_e):
    B.update(m.B)
assert set(B) == set(T), (set(T) ^ set(B))
assert len(T) == 50

SFOLDER = {n: f"{n}-{k}" for n, k, _ in STAGES}
SNAME = {n: name for n, _, name in STAGES}

def agent(slug):
    return f"{AGENTS[slug]} (`{slug}`)"

def link(slug, rel="../"):
    d = T[slug]
    return f"[{d['name']}]({rel}{SFOLDER[d['stage']]}/{slug}.md)"

# Reverse map for Informs
informs = {s: [] for s in T}
nextcycle = {s: [] for s in T}
for s, d in T.items():
    for u in d["up"]:
        informs[u].append(s)
    for u in d["prev"]:
        nextcycle[u].append(s)

def template(slug):
    d, b = T[slug], B[slug]
    st = d["stage"]
    contrib = ", ".join(agent(c) for c in d["contrib"]) or "None"
    out = []
    out.append(f"# [Initiative name] — {d['name']}\n")
    out.append(f"**[Subtitle: {b['sub']}]**\n")
    out.append("| Initiative | Stage | Owner | Status | Last updated |")
    out.append("|------------|-------|-------|--------|--------------|")
    out.append(f"| [Initiative name] | {st} {SNAME[st]} | [PMM name] · {AGENTS[d['owner']]} (`{d['owner']}`) | In progress / In review / Approved / Published | [YYYY-MM-DD] |\n")
    out.append(f"> **TL;DR:** [{b['tldr']}]\n")
    out.append("## Description")
    out.append(f"[{b['desc']}.]")
    if slug not in ("initiative-brief", "objectives-success-criteria"):
        out.append("Objectives and success criteria: see the [Initiative Brief](../01-intake-alignment/initiative-brief.md).")
    out.append("")
    out.append(f"**Contributors:** {contrib}\n")
    if d["up"]:
        out.append("**Builds on:** " + " · ".join(f"{link(u)} ({T[u]['stage']})" for u in d["up"]) + "\n")
    else:
        out.append("**Builds on:** None. This is the first deliverable of the initiative.\n")
    if d["prev"]:
        out.append("**Previous cycle (if any):** " + " · ".join(f"{link(u)} ({T[u]['stage']})" for u in d["prev"]) + "\n")
    inf = [f"{link(s)} ({T[s]['stage']})" for s in informs[slug]] + [f"{link(s)} ({T[s]['stage']}, next cycle)" for s in nextcycle[slug]]
    if not inf:
        raise SystemExit(f"no informs for {slug}")
    out.append("**Informs:** " + " · ".join(inf) + "\n")
    if slug == "initiative-brief":
        out.append("## Objective")
        out.append("[The business objective this initiative serves, in one or two sentences.]\n")
        out.append("## Audience")
        out.append("[Who the initiative targets. Links to the ICP Definition once Stage 03 is done.]\n")
        out.append("## Success Criteria")
        out.append("| Criterion | Baseline | Target | How we measure |")
        out.append("|-----------|----------|--------|----------------|")
        out.append("| [criterion] | [value or TBD: who provides it] | [value or TBD: who provides it] | [source] |\n")
    out.append("## Next Action")
    out.append("[One action, one owner.]\n")
    out.append("---\n")
    out.append(b["body"].strip() + "\n")
    out.append("## Open Items")
    out.append("| # | Named TBD | What is missing | Who provides it | Blocks |")
    out.append("|---|-----------|-----------------|-----------------|--------|")
    out.append("| 1 | [TBD: short name] | [what is missing] | [name, role] | [section or downstream deliverable, or Nothing] |\n")
    out.append("---\n")
    out.append("## Sources and Assumptions")
    out.append("| # | Claim | Source or assumption | Confidence |")
    out.append("|---|-------|----------------------|------------|")
    out.append("| S1 | [Claim used in this document] | [Source: name, link, date] or [Assumption: why we believe it, who validates it] | High / Medium / Low |\n")
    out.append("Every factual claim above cites its row here (S1, S2 …) in its Source / Assumption column. Nothing is invented: a missing fact is a named TBD.\n")
    out.append("## Approval")
    out.append("| Reviewer | Role | Decision | Date |")
    out.append("|----------|------|----------|------|")
    out.append("| Governance Check (`governance-check`) | Check before approval and publishing | Pass / Changes needed: [list them] | [YYYY-MM-DD] |")
    out.append("| [PMM name] | PMM, owner | Approved / Changes requested / Pending | [YYYY-MM-DD] |")
    out.append("| [Other approver named in the Stakeholder Map, if any] | [Role] | Approved / Changes requested / Pending | [YYYY-MM-DD] |\n")
    out.append("Nothing in this document is published until the Governance Check has passed and the PMM has approved it. The Publisher (`pmm-publisher`) then publishes it to [Claude docs / Google Docs / Notion / Confluence].")
    return "\n".join(out) + "\n"

for slug in ORDER:
    d = T[slug]
    path = os.path.join(ROOT, "templates", SFOLDER[d["stage"]], slug + ".md")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(template(slug))

# README
r = ["# PMM OS Templates", "",
     "**The 50 deliverable templates, one folder per stage, with the AI agent that owns each.**", "",
     "## Description",
     "Each template is the skeleton an agent fills in with the PMM. Every one follows `docs/reference/document-format.md`: Title, Subtitle, the header table (Initiative, Stage, Owner, Status, Last updated), TL;DR, Description (with contributors, what it builds on and what it informs) and Next Action; then the template's own sections and Open Items; then Sources and Assumptions and the Approval table. Templates use bracketed placeholders and short prompts instead of sample content, and every fact cites a source or is labeled an assumption. The stage playbooks in `.claude/skills/stage-*.md` say who works on what, in which order.", "",
     "## Templates", "",
     "| Stage | Deliverable | Owner agent | Contributors | Template |",
     "|-------|-------------|-------------|--------------|----------|"]
for slug in ORDER:
    d = T[slug]
    contrib = ", ".join(AGENTS[c] for c in d["contrib"]) or "—"
    r.append(f"| {d['stage']} {SNAME[d['stage']]} | {d['name']} | {AGENTS[d['owner']]} | {contrib} | [{SFOLDER[d['stage']]}/{slug}.md]({SFOLDER[d['stage']]}/{slug}.md) |")
r += ["", "## Rules for Filling a Template", "",
      "1. The agent asks its guided questions first, one at a time, and never asks what a source or the initiative's progress file already answers.",
      "2. Placeholders in `[brackets]` are replaced with real content from a source, or with a named TBD (what is missing, who provides it). Never with invented facts, numbers, competitors or customers.",
      "3. Every evidence row fills its Source / Assumption column with a Sources and Assumptions row (S1, S2 …).",
      "4. Sections that do not apply are removed, not left empty.",
      "5. The document shows its final state only. Governance Check runs, then the PMM approves, then the Publisher publishes.", ""]
open(os.path.join(ROOT, "templates", "README.md"), "w").write("\n".join(r))

# Playbooks
for n, key, name in STAGES:
    p = P[n]
    slugs = [s for s in ORDER if T[s]["stage"] == n]
    o = [f"# Skill: Stage {n} {name} Playbook", "",
         f"> {p['objective']} Output: {p['output']}", "",
         "**Output Style:** Follow `.claude/skills/clear-output.md` for every response. Lead with the next action, number the steps, end with one next step.", "",
         "**Guided Questions:** Every agent asks before it writes: one question at a time, short numbered options with the recommended one marked, at most 5 before a draft and a second round after it. Follow `.claude/skills/guided-questions.md`.", "",
         "**Format:** Every deliverable uses its template in `templates/" + SFOLDER[n] + "/` and the standard header in `docs/reference/document-format.md`.", "",
         "**Evidence:** Every fact carries a source or is labelled as an assumption. Follow `.claude/skills/evidence-and-claims.md`.", "",
         "## Objective", "", p["objective"], "",
         "## When to Use", ""]
    o += [f"- {w}" for w in p["when"]]
    o += ["", "## Entry Criteria", ""]
    o += [f"- [ ] {e}" for e in p["entry"]]
    o += ["", "When an entry criterion is not met, the PMM Orchestrator names what is missing and asks the PMM:",
          "1. Run the upstream deliverable first (recommended).",
          "2. Go ahead with it explicitly deferred: the gap is logged as an open item and the affected sections are labelled as assumptions.",
          "3. Stop here for now.", "",
          "## Agents and Order", ""]
    for i, (a, what) in enumerate(p["order"], 1):
        o.append(f"{i}. **{AGENTS[a]}** (`{a}`): {what}")
    o += ["", "Independent Reviewer (`independent-reviewer`) gives each draft a fresh-eyes critique before the PMM reviews it. Governance Check (`governance-check`) reviews every deliverable before the PMM approves it and stays the final gate (`.claude/skills/governance-review.md`). The Publisher (`pmm-publisher`) publishes only approved deliverables.", "",
          "## Deliverables", "",
          "| # | Deliverable | Owner agent | Contributors | Template |",
          "|---|-------------|-------------|--------------|----------|"]
    for i, s in enumerate(slugs, 1):
        d = T[s]
        contrib = ", ".join(f"{AGENTS[c]}" for c in d["contrib"]) or "—"
        o.append(f"| {i} | {d['name']} | {AGENTS[d['owner']]} (`{d['owner']}`) | {contrib} | `templates/{SFOLDER[n]}/{s}.md` |")
    o += ["", "## How the Stage Runs", "",
          "1. **Read the board.** The PMM Orchestrator reads the PMM OS Board and `initiatives/<initiative-slug>/progress.yaml`, restates where the initiative stands, and checks the entry criteria.",
          "2. **Ask.** The first agent asks its guided questions (at most 5), skipping anything a source or the progress file already answers.",
          "3. **Draft.** Agents draft in the order above, from the templates. Every fact carries a source or is labelled as an assumption; every gap is a named TBD.",
          "4. **Review.** The agent asks the second round of questions on the draft, the Independent Reviewer critiques it with fresh eyes, then Governance Check runs and lists what must be fixed.",
          "5. **Approve.** The PMM approves, or asks for changes. Nothing moves on without explicit approval.",
          "6. **Publish.** The Publisher publishes approved deliverables to the PMM's chosen destination, or says what happens instead when no connector is set up.",
          "7. **Update the board.** Deliverable status, open items and links are written to the progress file, and the Orchestrator recommends the next action.", "",
          "## Parallel Work and Workstreams", ""]
    o += [f"- {x}" for x in p["parallel"]]
    o += ["- Each chat or person owns one named workstream, reads the board first, and writes only its own part. \"Status of <workstream>\" works from any chat.", "",
          "## Exit Criteria", ""]
    o += [f"- [ ] {e}" for e in p["exit"]]
    o += ["- [ ] Open items for this stage are on the board with owners.", "",
          "## Output and Informs", "",
          f"**Output:** {p['output']}", ""]
    inf = []
    for x in p["informs"]:
        k = SFOLDER[x].split("-", 1)[1]
        label = f"Stage {x} {SNAME[x]}" + (" (next cycle of context)" if n == "10" else "")
        inf.append(f"[{label}](stage-{x}-{k}.md)")
    o.append("**Informs:** " + " · ".join(inf))
    o.append("")
    path = os.path.join(ROOT, ".claude", "skills", f"stage-{n}-{key}.md")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write("\n".join(o))

print("ok")
