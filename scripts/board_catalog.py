#!/usr/bin/env python3
"""Rewrite the catalog JSON block in artifact/pmm-os-board.html from the files on disk.

Read from disk, so the board always matches PMM OS:
1. Deliverables: every template in templates/<stage-folder>/*.md, in the order of the stage
   table in CLAUDE.md. Title from the template heading, owner and contributors from its
   header and Contributors line, "what" from its subtitle line, "informs" from its Informs line.
2. Agents: every agent in .claude/agents/*.md, described in the words of its description.
   Stage agents take the first stage that lists them in the CLAUDE.md stage table; the
   system agents take their group from the CLAUDE.md "System Agents" table.
3. Start: the six steps in .claude/skills/guided-workflow.md, with the options the step
   names (step 1: the starting scenarios; step 5: the destinations; step 6: accept or change).
4. Scenarios: the walkthroughs and recommended paths in .claude/skills/guided-workflow.md.

Kept from the block as it is: each stage's name, objective, output, informs and parallel
note, and the four publish destinations.

Usage:
    python3 scripts/board_catalog.py
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOARD = os.path.join(ROOT, "artifact", "pmm-os-board.html")
OPEN = '<script type="application/json" id="catalog">'

# What to say to call each agent, in plain words. An agent missing here gets a line made from its name.
SAY = {
    "pmm-orchestrator": "Start PMM OS", "stakeholder-alignment-lead": "Map the stakeholders", "product-context-analyst": "Write the initiative brief",
    "market-research-analyst": "Map the market landscape", "competitive-intelligence-analyst": "Profile the competitors", "customer-insights-agent": "Synthesize the customer insights",
    "discovery-researcher": "Plan the customer discovery", "icp-strategist": "Define the ICP", "persona-researcher": "Write the persona profiles", "buyer-journey-designer": "Map the buyer journey",
    "positioning-strategist": "Draft the positioning statement", "messaging-architect": "Build the messaging house", "pricing-strategist": "Write the pricing rationale",
    "packaging-analyst": "Lay out the packaging options", "value-modeling-agent": "Analyze the value metric", "gtm-strategist": "Write the GTM plan", "channel-planner": "Plan the channels",
    "campaign-architect": "Design the campaign framework", "campaign-manager": "Write the campaign brief", "social-media-marketing-manager": "Plan the social media", "video-campaign-agent": "Plan the video campaign",
    "sales-enablement-agent": "Plan the sales enablement", "battlecard-writer": "Write the battlecards", "pitch-narrative-designer": "Write the pitch narrative",
    "launch-manager": "Plan the launch", "readiness-assessor": "Check launch readiness", "communications-lead": "Draft the launch comms",
    "performance-analyst": "Set up the KPI framework", "experimentation-lead": "Plan an experiment", "adoption-insights-agent": "Read the adoption results", "campaign-tracker": "Track the campaigns",
    "retrospective-facilitator": "Run the retrospective", "win-loss-analyst": "Synthesize the win/loss", "knowledge-curator": "Recommend messaging refreshes",
    "board-keeper": "Show me the board", "workstream-coordinator": "Status of <workstream>", "doc-librarian": "Show me every document", "connector-setup-guide": "Show my connectors",
    "decision-logger": "Show the open items", "risk-manager": "List the launch risks", "dependency-tracker": "What do other teams owe us?", "stakeholder-update-writer": "Write a status update",
    "presentation-designer": "Make the pitch deck", "dashboard-builder": "Build the performance dashboard", "content-asset-writer": "Write the launch assets", "brand-voice-editor": "Check the brand voice",
    "independent-reviewer": "Critique this draft", "governance-check": "Run the governance check", "pmm-publisher": "Publish the approved documents",
}
NAME_FIX = {"pmm-publisher": "Publisher"}


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as fh:
        return fh.read()


def section(text, title):
    m = re.search(r"^##+ " + re.escape(title) + r".*?$(.*?)(?=^## )", text + "\n## END", re.S | re.M)
    if not m:
        sys.exit("no section %r" % title)
    return m.group(1)


def table_rows(text):
    return [[c.strip() for c in line.strip().strip("|").split("|")] for line in text.splitlines()
            if line.strip().startswith("|") and not re.match(r"^\|[\s|:-]+\|$", line.strip())][1:]


def main():
    html = read("artifact/pmm-os-board.html")
    a = html.index(OPEN) + len(OPEN)
    b = html.index("</script>", a)
    old = json.loads(html[a:b])
    claude, gw = read("CLAUDE.md"), read(".claude/skills/guided-workflow.md")

    # Agents on disk, with the display names the templates and CLAUDE.md use.
    agents, names = {}, {}
    for f in sorted(glob.glob(os.path.join(ROOT, ".claude", "agents", "*.md"))):
        t = open(f, encoding="utf-8").read()
        slug = os.path.basename(f)[:-3]
        desc = re.search(r'^description: "?(.*?)"?\s*$', t, re.M)
        head = re.search(r"^# (.+?)(?: Agent)?\s*$", t, re.M)
        agents[slug] = {"does": desc.group(1) if desc else "", "head": head.group(1).strip() if head else slug}
    for m in re.finditer(r"([A-Z][A-Za-z/&' .-]+?) \(`([a-z0-9-]+)`\)", claude + "\n" + "\n".join(open(f, encoding="utf-8").read() for f in glob.glob(os.path.join(ROOT, "templates", "*", "*.md")))):
        if m.group(2) in agents:
            names.setdefault(m.group(2), m.group(1).strip())
    for slug, x in agents.items():
        names.setdefault(slug, x["head"])
    names.update(NAME_FIX)
    by_name = {v.lower(): k for k, v in names.items()}

    def slug_of(name):
        n = name.strip().lstrip("+").strip().lower()
        if n in by_name:
            return by_name[n]
        sys.exit("unknown agent name %r" % name)

    # The stage table in CLAUDE.md: the order of deliverables and the agents of each stage.
    order, stage_roles = {}, {}
    for row in table_rows(section(claude, "The 10 Stages")):
        n = int(row[0])
        stage_roles[n] = [slug_of(x) for x in re.split(r",\s*", row[2].replace("+ ", "")) if x.strip()]
        order[n] = [x.strip().lower() for x in row[3].split(",")]

    # Deliverables from the templates.
    stages = old["stages"]
    total = 0
    for s in stages:
        dels = []
        for f in glob.glob(os.path.join(ROOT, "templates", s["slug"], "*.md")):
            t = open(f, encoding="utf-8").read()
            did = os.path.basename(f)[:-3]
            title = re.search(r"^# \[Initiative name\] — (.+)$", t, re.M).group(1).strip()
            owner = re.search(r"· [^|(]+\(`([a-z0-9-]+)`\)", t).group(1)
            con = re.search(r"^\*\*Contributors:\*\*(.*)$", t, re.M)
            contributors = re.findall(r"`([a-z0-9-]+)`", con.group(1)) if con else []
            sub = re.search(r"^\*\*\[Subtitle: one line on (.+?)\]\*\*$", t, re.M)
            what = (sub.group(1)[0].upper() + sub.group(1)[1:] + ".") if sub else ""
            inf = re.search(r"^\*\*Informs:\*\*(.*)$", t, re.M)
            informs = re.findall(r"\]\(\.\./[0-9a-z-]+/([0-9a-z-]+)\.md\)", inf.group(1)) if inf else []
            d = {"id": did, "title": title, "owner": owner}
            if contributors:
                d["contributors"] = contributors
            if what:
                d["what"] = what
            if informs:
                d["informs"] = informs
            dels.append(d)
        want = order.get(s["n"], [])
        dels.sort(key=lambda d: (want.index(d["title"].lower()) if d["title"].lower() in want else 99, d["title"]))
        s["deliverables"] = dels
        s["roles"] = stage_roles.get(s["n"], s.get("roles", []))
        total += len(dels)
    ids = {d["id"] for s in stages for d in s["deliverables"]}
    for s in stages:
        for d in s["deliverables"]:
            d["informs"] = [x for x in d.get("informs", []) if x in ids]
            if not d["informs"]:
                d.pop("informs")

    # Agents: stage agents first, by stage; then the system agents, by group.
    groups = {}
    for row in table_rows(section(claude, "System Agents")):
        groups[re.search(r"`([a-z0-9-]+)`", row[1]).group(1)] = row[0]
    first = {}
    for n in sorted(stage_roles):
        for slug in stage_roles[n]:
            first.setdefault(slug, n)
    roles = []
    for slug in sorted(agents, key=lambda x: (first.get(x, 99), x not in groups, list(groups).index(x) if x in groups else 0, x)):
        r = {"slug": slug, "name": names[slug], "stage": first.get(slug, 0), "does": agents[slug]["does"],
             "say": SAY.get(slug) or ("Ask the " + names[slug])}
        if slug in groups:
            r["system"] = True
            r["group"] = groups[slug]
            r["stage"] = 0
        roles.append(r)
    roles.sort(key=lambda r: (r["stage"] or 99, list(groups).index(r["slug"]) if r["slug"] in groups else stage_roles[r["stage"]].index(r["slug"])))

    # Start: the six steps, with their options.
    start_txt = section(gw, "Start (before Stage 01)")
    scen_rows = table_rows(section(gw, "Starting Scenarios"))
    start = []
    for row in table_rows(start_txt.split("### ")[0]):
        n = int(row[0])
        ask_m = re.search(r"\"([^\"]+)\"", row[1])
        step = {"n": n, "label": "", "ask": ask_m.group(1) if ask_m else re.sub(r"\*", "", row[1]).strip()}
        rest = row[1][ask_m.end():].strip() if ask_m else ""
        if step["ask"].endswith(" (pick all that apply)"):  # several answers can be true together
            step["ask"] = step["ask"][:-len(" (pick all that apply)")]
            step["multi"] = True
        if n == 1:
            opts = []
            for sr in scen_rows:
                m = re.match(r"\*\*([A-Z])\. (.+?)\*\*", sr[0])
                opts.append({"label": m.group(2) + ("" if m.group(1) == "D" else " (Scenario %s)" % m.group(1)), "scenario": m.group(1)})
            opts[0]["recommended"] = True
            step["options"] = opts
        elif n in (4, 5):
            opts = []
            for part in re.split(r",\s*(?![^()]*\))", rest.split(";")[0]):
                m = re.match(r"(.+?)(?: \((.+)\))?$", part.strip())
                note = re.sub(r"(,\s*)?\b(default|recommended)\b(,\s*)?", "", m.group(2) or "").strip()
                label = m.group(1).strip()
                o = {"label": label[0].upper() + label[1:] + (" (" + note + ")" if note else "")}
                if m.group(2) and ("default" in m.group(2) or "recommended" in m.group(2)):
                    o["recommended"] = True
                opts.append(o)
            step["options"] = opts
        elif n == 6:
            step["ask"] = "Here is what I understood: the stage path, the deliverables and the workstreams. Accept or change it."
            step["options"] = [{"label": "Accept the playback", "recommended": True}, {"label": "Change it"}]
            step["idk"] = False
        else:
            step["reply"] = rest.rstrip(".").strip() + "." if rest else "Reply in your own words."
        start.append(step)
    labels = {1: "Scenario", 2: "What it is", 3: "Sources", 4: "Approvers", 5: "Destination", 6: "Playback"}
    for s in start:
        s["label"] = labels.get(s["n"], "Step %d" % s["n"])

    # Scenarios A to C: challenge, walkthrough and recommended path.
    scenarios = []
    for sr in scen_rows:
        m = re.match(r"\*\*([A-Z])\. (.+?)\*\*", sr[0])
        key, title = m.group(1), m.group(2)
        if key == "D":
            continue
        path = [int(x) for x in re.findall(r"\b(\d\d)\b", sr[1])]
        path = [n for i, n in enumerate(path) if n != (path[i - 1] if i else None)]
        if key == "A":
            path = list(range(1, 11))
        wt = re.search(r"\*\*Scenario " + key + r" walkthrough\*\* \(\"(.+?)\"\):\s*\n\n(.*?)(?:\n\n|\Z)", gw, re.S)
        steps = []
        for line in wt.group(2).splitlines():
            lm = re.match(r"\d+\. (.+?)(?::[^(]*)? \(([^,)]+)", line.strip())
            if lm:
                steps.append({"label": lm.group(1).strip(), "role": slug_of(lm.group(2))})
        sc = {"key": key, "title": title, "challenge": wt.group(1), "path": path, "steps": steps}
        old_sc = [x for x in old.get("scenarios", []) if x.get("key") == key]
        if old_sc and old_sc[0].get("say"):
            sc["say"] = old_sc[0]["say"]
        else:
            sc["say"] = title[0] + title[1:].lower()
        scenarios.append(sc)

    cat = {"stages": stages, "start": start, "scenarios": scenarios, "roles": roles, "destinations": old["destinations"]}

    def dj(x):
        return json.dumps(x, ensure_ascii=False, separators=(",", ":"))
    out = "{\n" + ",\n".join('"%s": [\n' % k + ",\n".join(" " + dj(x) for x in cat[k]) + "\n]" for k in cat) + "\n}"
    html = html[:a] + out + html[b:]
    with open(BOARD, "w", encoding="utf-8") as fh:
        fh.write(html)
    print("catalog: %d stages, %d deliverables, %d start steps, %d scenarios, %d agents (%d system)" % (
        len(stages), total, len(start), len(scenarios), len(roles), sum(1 for r in roles if r.get("system"))))


if __name__ == "__main__":
    main()
