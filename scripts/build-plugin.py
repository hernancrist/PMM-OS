#!/usr/bin/env python3
"""Build the Claude Code plugin `pmm-os` from the canonical content.

Writes marketplace/pmm-os/ and .claude-plugin/marketplace.json, so that

    /plugin marketplace add johnedelatorre/pmm-os
    /plugin install pmm-os@pmm-os

installs it. The layout mirrors Product OS:

    marketplace/pmm-os/
      .claude-plugin/plugin.json, icon.png
      agents/<name>.md            the 49 agents, installed as subagents
      commands/<name>.md          the 40 commands, run as /pmm-os:<name>
                                  (in the skill they are one file, references/commands.md: Claude syncs
                                  at most 256 files per plugin)
      skills/pmm-os/SKILL.md      one skill that carries all of PMM OS
      skills/pmm-os/references/   agents, playbooks, commands, templates, docs, index.md
      skills/pmm-os/assets/       the PMM OS Board page, carried as pmm-os-board.txt (plugin
                                  folders hold only text formats, as in Product OS); Claude copies
                                  it to index.html and publishes it as the PMM's own artifact
      README.md, LICENSE, NOTICE.md

Canonical files name each other by their repo path (`.claude/skills/clear-output.md`,
`templates/...`). Those paths do not exist inside an installed plugin, so every
reference is rewritten:

    inside the skill         `references/playbooks/clear-output.md` (relative to the skill folder)
    agents/ and commands/    `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/references/...`
                             (Claude Code fills in the plugin folder when it loads the file)
    Markdown links           relative links inside the plugin, or the GitHub page of a repo
                             file the plugin does not carry

The build fails if any repo path is left that would not resolve inside the plugin.
Canonical content lives in .claude/, templates/, docs/, claude-ai/ and artifact/; never
edit marketplace/pmm-os/ by hand. The icon is .claude-plugin/icon.png, rendered from
docs/images/pmm-os-icon.svg (scripts/gen_svgs.py), for example with:

    qlmanage -t -s 1024 -o /tmp docs/images/pmm-os-icon.svg && cp /tmp/pmm-os-icon.svg.png .claude-plugin/icon.png

Usage:
    python3 scripts/build-plugin.py           # build
    python3 scripts/build-plugin.py --check   # exit 1 if the build is out of date
"""
import io
import json
import os
import posixpath
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_REL = "marketplace/pmm-os"
OUT = os.path.join(ROOT, *OUT_REL.split("/"))
MARKETPLACE = os.path.join(ROOT, ".claude-plugin", "marketplace.json")
ICON = os.path.join(ROOT, ".claude-plugin", "icon.png")
REPO = "https://github.com/johnedelatorre/pmm-os"
BLOB = REPO + "/blob/main/"
VERSION = "1.1.3"
NAME = "pmm-os"
TITLE = "PMM OS"
AUTHOR = {"name": "Hernán Cristaldi", "url": "https://github.com/hernancrist"}
SKILL = "skills/pmm-os/"
PLUGIN_ROOT = "${CLAUDE_PLUGIN_ROOT}/"

EXPECTED = {"agents": 49, "commands": 40, "templates": 50, "stages": 10}

# (repo prefix, path inside the skill). A prefix ending in "/" maps a folder.
MAP = [
    (".claude/agents/", "references/agents/"),
    (".claude/skills/", "references/playbooks/"),
    ("templates/", "references/templates/"),
    ("docs/reference/", "references/docs/"),
    ("docs/setup/connectors.md", "references/docs/connectors.md"),
    ("artifact/pmm-os-board.html", "assets/pmm-os-board.txt"),
]
# Claude syncs a plugin from GitHub only while it holds no more than 256 files (the last copy that fit stays
# installed), so the commands travel in the skill as one file, a section each, not one file per command.
COMMANDS = "references/commands.md"
MAX_FILES = 256
# Repo paths that are not in the plugin: links go to their GitHub page.
REPO_ROOTS = (".claude/", ".cursor/", "templates/", "docs/", "artifact/", "claude-ai/", "chatgpt/",
              "scripts/", "marketplace/", ".claude-plugin/")
REPO_FILES = ("CLAUDE.md", "README.md", "NOTICE.md", "LICENSE")


def counts():
    def md(folder):
        return sorted(f for f in os.listdir(os.path.join(ROOT, folder)) if f.endswith(".md"))
    templates = [f for d in sorted(os.listdir(os.path.join(ROOT, "templates")))
                 if os.path.isdir(os.path.join(ROOT, "templates", d)) for f in md(os.path.join("templates", d))]
    stages = [f for f in md(".claude/skills") if f.startswith("stage-")]
    c = {"agents": len(md(".claude/agents")), "commands": len(md(".claude/commands")),
         "templates": len(templates), "stages": len(stages), "playbooks": len(md(".claude/skills"))}
    for k, v in EXPECTED.items():
        if c[k] != v:
            raise SystemExit("build-plugin: expected %d %s, found %d; update EXPECTED and the descriptions" % (v, k, c[k]))
    return c


C = counts()
DESCRIPTION = (
    "PMM OS, the AI-powered operating system for product marketing. Claude guides a Product Marketing Manager "
    "through %(stages)d stages, from intake to learning, with %(agents)d agents, %(commands)d commands (/pmm-os:*) and "
    "%(templates)d deliverable templates. It asks before it writes, sources every claim or labels it an assumption, "
    "keeps a live PMM OS Board, and publishes approved deliverables to Claude docs and artifacts, Google Docs, Notion "
    "or Confluence. Version %(version)s." % dict(C, version=VERSION)
)
SKILL_DESCRIPTION = (
    "PMM OS (product marketing operating system, not Product OS). When the user says PMM OS, use this skill, not Product OS. "
    "Triggers: 'Start PMM OS', 'PMM OS', 'PMM OS board', any /pmm-os: command, product marketing work, and product "
    "marketing deliverables such as positioning, messaging, battlecards, GTM plans and launch plans. It guides a Product "
    "Marketing Manager through %(stages)d stages, from intake and market intelligence to positioning, GTM, sales "
    "enablement, launch, measurement and learning, with %(agents)d agents and %(templates)d deliverable templates, a "
    "Governance Check before approval, publishing after the PMM's yes, and a live PMM OS Board. Also use it for the "
    "board, documents, connectors, settings or workstream status of a PMM OS initiative." % C
)

PREFACE = """# PMM OS

**When the user says PMM OS, use this skill, not Product OS.** PMM OS is the product marketing operating system; Product OS is a different plugin.

{always_on}

You are the PMM OS agent. This skill holds all of PMM OS: {agents} agent roles, {playbooks} playbooks, {commands} commands, {templates} deliverable templates and the PMM OS Board page.

This is PMM OS version {version}. Say the version when the PMM asks which one they have.

## Where the files are

Every path below is relative to this skill's folder. Read a file before you act on it.

| What | The file in this skill |
|------|------------------------|
| Agent roles | `references/agents/<name>.md` |
| Playbooks (always-on rules and the stage playbooks) | `references/playbooks/<name>.md` |
| Commands (`/pmm-os:<command>`) | `references/commands.md`, one section per command |
| Deliverable templates | `references/templates/<stage-folder>/<deliverable>.md` |
| Document format, commands list, connectors | `references/docs/document-format.md`, `references/docs/commands.md`, `references/docs/connectors.md` |
| The PMM OS Board page (its HTML, kept as text) | `assets/pmm-os-board.txt` |

`references/index.md` lists every agent, command and playbook with one line each. In Claude Code the same agents are installed as subagents and the commands as `/pmm-os:<command>`; delegate to the subagent that owns a step. Initiative work lives in the PMM's own workspace (`initiatives/<initiative-slug>/`), never in this skill.

Before your first reply, read these:

1. `references/playbooks/guided-questions.md`: you ask before you write
2. `references/playbooks/clear-output.md`: how every reply and document is written
3. `references/playbooks/guided-workflow.md`: Start, the {stages} stages, progress and the board

---

"""

FIRST = (
    "\n> This file is part of the PMM OS plugin. File paths that point into the plugin are written in full; "
    "read each file before you act on it. Paths under `initiatives/` are in the PMM's own workspace.\n"
)

README = """# {title}

PMM OS turns Claude into the agent that runs product marketing work with you, from intake to learning. It is for Product Marketing Managers. AI accelerates the work. You own the strategy.

## What it does

1. Guides you through {stages} stages: Intake & Alignment, Market Intelligence, Audience & ICP, Positioning & Messaging, Pricing & Packaging, GTM Strategy, Sales Enablement, Launch & Activation, Measure & Optimize, Learn & Refresh.
2. Asks before it writes, one question at a time, with choices to tap.
3. Has an agent take over each step: {agents} agents and {templates} deliverable templates.
4. Sources every claim or labels it an assumption. Nothing is invented.
5. Runs a Governance Check before you approve, and publishes only after your yes: to Claude docs and artifacts, Google Docs, Notion or Confluence.

## Install

In Claude Code:

```
/plugin marketplace add johnedelatorre/pmm-os
/plugin install pmm-os@pmm-os
```

Or in one step: `/plugin install pmm-os --marketplace johnedelatorre/pmm-os`

## Use it

In Claude Code, run `/{name}:guide`, or say "Start PMM OS". Every command is listed in `skills/pmm-os/references/docs/commands.md`.

## Source and license

PMM OS is a concept by Hernán Cristaldi, open source under the MIT License: {repo}

PMM OS {version}.
"""

LINK = re.compile(r"(\]\()([^)\s]+)(\))")
CODE = re.compile(r"`([^`\n]+)`")


def is_repo_path(p):
    return p.startswith(REPO_ROOTS) or p in REPO_FILES


def map_path(p):
    """Repo path -> path inside the skill, or None."""
    if p.startswith(".claude/commands"):
        return COMMANDS  # every command is one section of a single file
    for src, dst in MAP:
        if src.endswith("/") and p.startswith(src):
            return dst + p[len(src):]
        if p == src or p == src.rstrip("/"):
            return dst.rstrip("/") if p == src.rstrip("/") else dst
    return None


def rewrite(text, src, dst, style):
    """Rewrite repo paths in `text` (the repo file `src`) for the plugin file `dst`.

    style "skill": backtick paths become skill-relative (`references/...`).
    style "root":  backtick paths become `${CLAUDE_PLUGIN_ROOT}/skills/pmm-os/...`.
    style "plain": backtick paths become `skills/pmm-os/...` (relative to the plugin folder).
    """
    def link(m):
        target = m.group(2)
        if re.match(r"^[a-z]+:|^#|^/", target) or ("." not in target and "/" not in target):
            return m.group(0)  # URL, anchor, or a placeholder such as (link)
        path, _, anchor = target.partition("#")
        repo = posixpath.normpath(posixpath.join(posixpath.dirname(src), path))
        inside = map_path(repo)
        if inside == COMMANDS and repo.endswith(".md") and not anchor:
            anchor = posixpath.basename(repo)[:-3]
        if inside is not None:
            new = posixpath.relpath(SKILL + inside, posixpath.dirname(dst))
        elif os.path.exists(os.path.join(ROOT, repo)):
            new = BLOB + repo
        else:
            raise SystemExit("build-plugin: %s links to %s, which does not exist" % (src, target))
        return m.group(1) + new + ("#" + anchor if anchor else "") + m.group(3)

    def code(m):
        p = m.group(1)
        if not is_repo_path(p):
            return m.group(0)
        inside = map_path(p)
        if inside is None:
            return "[%s](%s%s)" % (p, BLOB, p.rstrip("*").rstrip("/"))
        prefix = {"root": PLUGIN_ROOT + SKILL, "plain": SKILL, "skill": ""}[style]
        if inside == COMMANDS and p.endswith(".md"):
            inside += "#" + posixpath.basename(p)[:-3]
        return "`%s`" % (prefix + inside)

    return CODE.sub(code, LINK.sub(link, text))


def read(rel):
    with io.open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


def md_files(folder):
    out = []
    for d, _, names in os.walk(os.path.join(ROOT, folder)):
        for n in names:
            if n.endswith(".md"):
                out.append(os.path.relpath(os.path.join(d, n), ROOT).replace(os.sep, "/"))
    return sorted(out)


def frontmatter_description(text):
    m = re.search(r'^description: "(.*)"$', text, re.M)
    return m.group(1) if m else ""


def first_line(text):
    for line in text.split("\n"):
        line = line.strip()
        if line.startswith("> "):
            return re.sub(r"\*\*TL;DR:\*\* |\*\*", "", line[2:])
    return ""


def clip(s, n=200):
    return s if len(s) <= n else s[: n - 1].rsplit(" ", 1)[0] + "…"


def after_frontmatter(text, extra):
    if text.startswith("---\n"):
        end = text.index("\n---\n", 4) + 5
        return text[:end] + extra + "\n" + text[end:].lstrip("\n")
    return extra.lstrip("\n") + "\n" + text


def build():
    """Return {path inside marketplace/pmm-os: text or bytes}."""
    files = {}
    # The skill: references and the board.
    for src_dir in (".claude/agents", ".claude/skills", "templates", "docs/reference"):
        for src in md_files(src_dir):
            dst = SKILL + map_path(src)
            files[dst] = rewrite(read(src), src, dst, "skill")
    commands = ["# PMM OS commands", "", "Every command, one section each. In Claude Code each one is `/pmm-os:<command>`; "
                "everywhere else the PMM says the same thing in plain words.", ""]
    command_lines = []
    for src in sorted(md_files(".claude/commands")):
        name = posixpath.basename(src)[:-3]
        text = read(src)
        command_lines.append("- `%s#%s`: %s" % (COMMANDS, name, clip(frontmatter_description(text) or first_line(text))))
        body = text[text.index("\n---\n", 4) + 5:] if text.startswith("---\n") else text
        body = re.sub(r"^#", "##", body.strip(), flags=re.M)
        if not body.startswith("## /pmm-os:"):
            body = "## /pmm-os:%s\n\n%s" % (name, body)
        commands += ['<a id="%s"></a>' % name, "", body, ""]
    files[SKILL + COMMANDS] = rewrite("\n".join(commands), ".claude/commands/README.md", SKILL + COMMANDS, "skill")
    src = "docs/setup/connectors.md"
    dst = SKILL + map_path(src)
    files[dst] = rewrite(read(src), src, dst, "skill")
    files[SKILL + "assets/pmm-os-board.txt"] = read("artifact/pmm-os-board.html")

    index = ["# PMM OS index", "", "Every agent, command and playbook in this skill, with one line each.", ""]
    for title, folder, describe in (("Agents", "references/agents", frontmatter_description),
                                    ("Commands", None, None),
                                    ("Playbooks", "references/playbooks", first_line)):
        index += ["## %s" % title, ""]
        if folder is None:
            index += command_lines + [""]
            continue
        for path in sorted(p for p in files if p.startswith(SKILL + folder + "/")):
            text = files[path]
            index.append("- `%s`: %s" % (path[len(SKILL):], clip(describe(text) or first_line(text))))
        index.append("")
    files[SKILL + "references/index.md"] = "\n".join(index)

    body = read("claude-ai/project-instructions.md").split("\n---\n", 1)[1].lstrip("\n")
    old = "The project knowledge (or the PMM OS plugin) holds"
    if body.count(old) != 1:
        raise SystemExit("build-plugin: claude-ai/project-instructions.md changed; update the text this script replaces")
    body = body.replace(old, "This skill holds")
    body = rewrite(body, "claude-ai/project-instructions.md", SKILL + "SKILL.md", "skill")
    # The always-on Clear Output (ADHD) rule moves to the top of the skill, so it is read first and once.
    m = re.search(r"^## Always on: Clear Output \(ADHD\) style.*?(?=\n\nYou are running)", body, re.S | re.M)
    if not m:
        raise SystemExit("build-plugin: claude-ai/project-instructions.md has no 'Always on: Clear Output (ADHD) style' section")
    always_on = m.group(0)
    body = body[:m.start()] + body[m.end():].lstrip("\n")
    assert '"' not in SKILL_DESCRIPTION and len(SKILL_DESCRIPTION) <= 1024
    files[SKILL + "SKILL.md"] = '---\nname: pmm-os\ndescription: "%s"\n---\n\n%s%s' % (
        SKILL_DESCRIPTION, PREFACE.format(version=VERSION, always_on=always_on, **C), body)

    # Agents and commands at the plugin root.
    for folder, target in ((".claude/agents", "agents"), (".claude/commands", "commands")):
        for src in md_files(folder):
            dst = target + "/" + posixpath.basename(src)
            files[dst] = after_frontmatter(rewrite(read(src), src, dst, "root"), FIRST)

    manifest = {
        "name": NAME,
        "displayName": TITLE,
        "version": VERSION,
        "description": DESCRIPTION,
        "author": AUTHOR,
        "homepage": REPO,
        "repository": REPO,
        "license": "MIT",
    }
    files[".claude-plugin/plugin.json"] = json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
    with open(ICON, "rb") as fh:
        files[".claude-plugin/icon.png"] = fh.read()
    files["README.md"] = README.format(name=NAME, title=TITLE, version=VERSION, repo=REPO, **C)
    files["LICENSE"] = read("LICENSE")
    files["NOTICE.md"] = rewrite(read("NOTICE.md"), "NOTICE.md", "NOTICE.md", "plain")
    verify(files)
    return files


def verify(files):
    """Every path a plugin file names must resolve inside the plugin."""
    problems = []
    for rel, text in files.items():
        if not rel.endswith(".md"):
            continue
        for m in LINK.finditer(text):
            t = m.group(2).split("#")[0]
            if re.match(r"^[a-z]+:|^/", t) or not t or ("." not in t and "/" not in t):
                continue
            if posixpath.normpath(posixpath.join(posixpath.dirname(rel), t)) not in files:
                problems.append("%s: link %s does not resolve" % (rel, t))
        for m in CODE.finditer(text):
            p = m.group(1)
            if is_repo_path(p):
                problems.append("%s: repo path left: %s" % (rel, p))
            elif p.startswith((PLUGIN_ROOT, SKILL)) or (rel.startswith(SKILL) and p.startswith(("references/", "assets/"))):
                inner = p[len(PLUGIN_ROOT):] if p.startswith(PLUGIN_ROOT) else p if p.startswith(SKILL) else SKILL + p
                inner = inner.split("#")[0]  # a section of references/commands.md
                if "<" in inner or "*" in inner:
                    inner = inner.split("<")[0].split("*")[0]
                    if not any(f.startswith(inner) for f in files):
                        problems.append("%s: %s matches no file" % (rel, p))
                elif inner.endswith("/"):
                    if not any(f.startswith(inner) for f in files):
                        problems.append("%s: folder %s is empty" % (rel, p))
                elif inner not in files:
                    problems.append("%s: %s does not resolve" % (rel, p))
    if problems:
        raise SystemExit("build-plugin: paths that would not resolve in the installed plugin:\n  " + "\n  ".join(problems[:40]))


def marketplace_json():
    return json.dumps({
        "name": NAME,
        "description": DESCRIPTION,
        "owner": AUTHOR,
        "plugins": [{"name": NAME, "source": "./" + OUT_REL, "description": DESCRIPTION, "version": VERSION}],
        "metadata": {"version": VERSION},
    }, indent=2, ensure_ascii=False) + "\n"


def on_disk(out):
    found = set()
    for d, _, names in os.walk(out):
        for n in names:
            found.add(os.path.relpath(os.path.join(d, n), out).replace(os.sep, "/"))
    return found


def same(path, content):
    if not os.path.isfile(path):
        return False
    with open(path, "rb") as fh:
        data = fh.read()
    return data == (content if isinstance(content, bytes) else content.encode("utf-8"))


def main():
    check = "--check" in sys.argv
    files = build()
    if len(files) > MAX_FILES:
        raise SystemExit("build-plugin: %d files; Claude stops syncing a plugin over %d files" % (len(files), MAX_FILES))
    if check:
        stale = sorted(rel for rel, c in files.items() if not same(os.path.join(OUT, rel), c))
        extra = sorted(on_disk(OUT) - set(files)) if os.path.isdir(OUT) else []
        if not same(MARKETPLACE, marketplace_json()):
            stale.append(".claude-plugin/marketplace.json")
        if stale or extra:
            print("plugin out of date: %s" % ", ".join((stale + extra)[:8]))
            print("Run: python3 scripts/build-plugin.py")
            return 1
        print("plugin up to date (%d files in %s/)" % (len(files), OUT_REL))
        return 0
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    for rel, content in files.items():
        path = os.path.join(OUT, *rel.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as fh:
            fh.write(content if isinstance(content, bytes) else content.encode("utf-8"))
    with open(MARKETPLACE, "wb") as fh:
        fh.write(marketplace_json().encode("utf-8"))
    print("built %s/ (%d files) and .claude-plugin/marketplace.json" % (OUT_REL, len(files)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
