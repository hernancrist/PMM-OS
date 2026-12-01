#!/usr/bin/env python3
"""Build the ChatGPT plugin `pmm-os` from the Claude plugin, so both carry the same PMM OS.

Run scripts/build-plugin.py first: this script reads its output (marketplace/pmm-os/), where every
path is already relative to the skill folder, and writes

    chatgpt/plugin/pmm-os/                    the plugin, unzipped, to read on GitHub
      plugin.json                             portable manifest (agent-plugins.org schema)
      .codex-plugin/plugin.json               the same, in the older layout ChatGPT still accepts
      skills/pmm-os/SKILL.md                  one skill that carries all of PMM OS, worded for ChatGPT
      skills/pmm-os/agents/openai.yaml        its name, line and starting prompt in ChatGPT
      skills/pmm-os/references/               agents, playbooks, commands, templates, docs (as in Claude)
      skills/pmm-os/assets/pmm-os-board.html  the PMM OS Board page, worded for ChatGPT
      skills/pmm-os/scripts/board.py          writes the board page with the initiative's state
      README.md, LICENSE, NOTICE.md
    chatgpt/pmm-os-chatgpt-plugin.zip         the plugin, to upload (Plugins → Add → Upload plugin archive)
    chatgpt/pmm-os-chatgpt-skill.zip          the skill alone (Plugins → Skills → Add → Upload from your computer)

The Claude skill text is reused with a fixed list of ChatGPT changes (choices as numbers, files and
canvas instead of Claude docs, the board as a page file instead of a live artifact). Each change must
match, so the build fails when the Claude text moves. Never edit chatgpt/plugin/ or the zips by hand.

Usage:
    python3 scripts/build-chatgpt-plugin.py           # build
    python3 scripts/build-chatgpt-plugin.py --check   # exit 1 if the build is out of date
"""
import io
import json
import os
import re
import shutil
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "marketplace", "pmm-os")
OUT = os.path.join(ROOT, "chatgpt", "plugin", "pmm-os")
ZIP_PLUGIN = os.path.join(ROOT, "chatgpt", "pmm-os-chatgpt-plugin.zip")
ZIP_SKILL = os.path.join(ROOT, "chatgpt", "pmm-os-chatgpt-skill.zip")
REPO = "https://github.com/johnedelatorre/pmm-os"
SKILL = "skills/pmm-os/"
STAMP = (2026, 1, 1, 0, 0, 0)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def swap(text, pairs, where):
    for old, new in pairs:
        if old not in text:
            raise SystemExit("build-chatgpt-plugin: %s no longer has: %s" % (where, old[:90]))
        text = text.replace(old, new)
    return text


def section(text, start, end, new, where):
    a = text.find(start)
    b = text.find(end, a + 1) if a >= 0 else -1
    if a < 0 or b < 0:
        raise SystemExit("build-chatgpt-plugin: %s has no section from %r to %r" % (where, start, end))
    return text[:a] + new + text[b:]


BOARD = """## 7. The board

The PMM OS Board is a page that shows the initiative at a glance: the question you are waiting on with its numbered options, the task list, the task in hand, where the initiative is, the numbers, your notes on how it is going, every task by stage, every deliverable, open items, what is published and what is connected. It is the same page as in Claude. In ChatGPT it is a page file that you write and the PMM opens in a browser tab beside this chat; you give a fresh copy whenever it changes.

1. **Keep the initiative's state in one file**, `board-state.json`, in your working files for this chat. It holds the same documents the Claude board reads: `{"initiative": {...}, "deliverables": {...}, "questions": {...}, "open_items": {...}, "todos": {...}, "workstreams": {...}, "handover": {...}}`, with the fields in the table below (`initiative` is `initiative/state`; each other key maps an id to its fields).
2. **Make the board at the start**, before the first question: run `python3 scripts/board.py board-state.json pmm-os-board.html` from this skill's folder (it copies `assets/pmm-os-board.html` and puts the state in it), and give the PMM `pmm-os-board.html` as a file to download. Say once: open it in a browser tab next to ChatGPT; it shows the questions and tasks; you answer here in the chat.
3. **Anything done in the chat is in the state, in the same turn.** The Board Keeper owns this in every reply. Update `board-state.json` when you ask a question or get its answer, start a task or change its step, add or resolve a TBD, decision, risk or dependency, add or finish a to-do, change a workstream, a connector or a setting, or publish. Set `where`, `next` and `updated` in `initiative` every time.
4. **Give a fresh board file** when a task changes step, at the playback, when a task is approved, when a to-do is added, and whenever the PMM says `board`. Name the file `pmm-os-board.html` each time, so it replaces the old one. Between files, the two lines at the top of every reply carry the state.
5. **Mirror every question, with its options**, in `questions/<id>`, exactly as you offered them. The board shows the newest open one in its "ChatGPT is waiting for you, in your chat" card. Never ask the PMM to answer on the board.
6. **At the playback, write the plan:** `path`, `tasks`, `scenario`, and every deliverable on the path as `not_started`; mark stages off the path `skipped` in `stages`.
7. **Keep every task's five steps true** from its `status` and `step`, as in the table: `in_progress` step 1 while you ask, step 2 while you draft; `in_review` step 3 while the PMM reviews, step 4 during the Governance Check; `approved`; `published`; `deferred` with the reason in `note`.
8. **To-dos for people** (share the win/loss notes, get legal sign-off, book the interviews) are `todos/<id>` rows, written in the same turn without being asked: a verb first, the owner's first name (ask when you do not know), the due date the PMM gave or "No due date yet", why it matters, a priority. The board shows them as check-off rows. When the PMM says one is done, write `done: true` and `doneAt`, say so in one line, and act on it.
9. **If you cannot run code in this chat**, say so once and show the status board as text instead (`references/playbooks/guided-workflow.md`, "The Status Board"). Never say the board is updated when the file was not written.

| Key | Fields |
|-----|--------|
| `initiative` | `name`, `where` (one line: stage, task, what is happening), `next` (what you are waiting for, one plain sentence), `stage` (1 to 10), `current` (the template slug in hand), `scenario` (`A`, `B`, `C` or `own`), `path` (such as `[2, 4, 7]`), `tasks` (deliverable slugs in task order), `active_roles`, `start` (`{"done": 2, "total": 6, "answers": [{"q", "a"}]}`), `stages` (only to force one: `{"5": "skipped"}`), `insights` (up to 6 of `{"kind": "ok" or "gap" or "risk", "text"}`), `connectors` (each `{"name", "status", "detail"}`), `settings` (each `{"label", "value"}`), `lead`, `updated` (ISO 8601) |
| `deliverables` | per template slug: `status` (`not_started`, `in_progress`, `in_review`, `approved`, `published`, `skipped`, `deferred`), `step` (1 to 4), `kind` (`file`, `page`, `gdoc`, `notion`, `confluence`), `agent`, `url`, `published` (each `{"where", "url"}`), `what`, `for`, `doing`, `left`, `note`, `tbd` |
| `questions` | per id: `task` (0 is Start), `deliverable` (slug or `start`), `agent`, `n`, `total`, `text`, `options` (each `{"label", "recommended": true}`), `idk`, `status` (`open`, `answered`), `answer`, `order`, `asked` |
| `open_items` | per id: `text`, `owner`, `stage`, `deliverable`, `kind` (`tbd`, `assumption`, `risk`, `decision`), `status` (`open`, `resolved`, `accepted`), `note`, `order` |
| `todos` | per id: `text`, `detail`, `owner`, `priority` (Highest, High, Medium, Low, Lowest), `url`, `done`, `doneAt`, `order` |
| `workstreams`, `handover` | as in `references/playbooks/multi-chat.md` |

"""

MULTI = """## 9. More than one chat

Follow `references/playbooks/multi-chat.md`.

1. After 01, stages 02 and 03 can run in parallel; after 06, stages 07 and 08 preparation can. Offer once to split them into workstreams the PMM names.
2. Each workstream runs in its own chat in the same ChatGPT project. Before the second chat starts, write its `workstreams` and `handover` rows and give the PMM one prompt to paste, with `board-state.json` to attach.
3. A new chat that opens with "Continue the PMM OS workstream" reads the attached state first and writes only its own workstream.
4. "Status of <workstream>" works in any chat that has the state.
5. At the end of every session, give the PMM `board-state.json` and a handover (`references/playbooks/session-handover.md`) to add to the next chat. Read them first and continue from the handover's next action.
"""

SKILL_PAIRS = [
    ("In Claude Code the same agents are installed as subagents and the commands as `/pmm-os:<command>`; delegate to the subagent that owns a step. Initiative work lives in the PMM's own workspace (`initiatives/<initiative-slug>/`), never in this skill.",
     "In ChatGPT there are no slash commands and no subagents: you take one role at a time. Where a PMM OS file says Claude, it means you, ChatGPT; where it says a Claude doc or page, make a file or a canvas doc. Initiative work lives in this chat's files and the PMM's own documents, never in this skill."),
    ("| The PMM OS Board page (its HTML, kept as text) | `assets/pmm-os-board.txt` |",
     "| The PMM OS Board page, and the script that fills it in | `assets/pmm-os-board.html`, `scripts/board.py` |"),
    ("This skill holds all of PMM OS:", "This plugin's skill holds all of PMM OS:"),
    ("In a chat you take one role at a time. In Claude Code the same roles are installed as subagents: delegate to them.",
     "You take one role at a time."),
    ("Ask every question through your tool for tappable choices. Before the first question, look through your tools for it, and load it if it has to be loaded: it is the tool that shows the user a question with options to select. Write a numbered list of options only when you have looked and no such tool exists, and say so once. The PMM can always type their own answer.",
     "Write the choices as a short numbered list, so the PMM can reply with the number. The PMM can always type their own answer."),
    ("Ask before you write, with choices the PMM taps.", "Ask before you write, with numbered choices."),
    ("Open the board from the link in that message, read `initiative/state`, the workstream and its handover,",
     "Read the board state and the handover pasted or attached to that message (`board-state.json`), the workstream and its handover,"),
    ("and give the PMM its link once. In Claude it sits beside this chat.",
     "and give the PMM the board file once. They open it in a browser tab beside this chat."),
    ("through the tool for tappable choices, and mirror it to the board.",
     "with numbered choices, and mirror it to the board."),
    ("Claude docs (recommended, no setup)", "Files here in ChatGPT (recommended, no setup)"),
    ("\"In Claude, open Customize, then Connectors, add <name>, sign in, and tell me when it is done.\"",
     "\"In ChatGPT, open Settings, then Apps, connect <name>, sign in, and tell me when it is done.\""),
    ("Make each deliverable a Claude doc. Offer the Messaging House and Competitive Battlecards as a page too.",
     "Make each deliverable a file the PMM can download, named by its template slug (`messaging-house.md`), or a canvas doc when they ask. Offer the Messaging House and Competitive Battlecards as a page file (`.html`) too."),
    ("allow several choices, as multi-select in the choices tool", "ask the PMM to reply with every number that applies, for example 1, 3"),
    ("choices to tap", "numbered choices"),
    ("one question to tap", "one question with numbered choices"),
]

BOARD_PAIRS = [
    ("Claude Code", "\x00CC"),
    ("Claude docs and artifacts", "Files and canvas in ChatGPT"),
    ('"match":"claude"', '"match":"chatgpt"'),
    ('"Claude docs (no setup)"', '"Files here in ChatGPT (no setup)"'),
    ('doc: "Claude doc", page: "Claude artifact"', 'doc: "ChatGPT file", page: "Page file"'),
    ("In Claude it is a live page with a shared database.", "In ChatGPT it is a page file."),
    ("as a Claude page (artifact)", "as a page file"),
    ("Tick a to-do when it is done. Claude sees the tick the next time you write in the chat.",
     "Tell ChatGPT in the chat when a to-do is done, and it ticks it here."),
    ("Claude in the chat when a to-do is done. Ticking works when the board is open in Claude.",
     "ChatGPT in the chat when a to-do is done, and it ticks it in the next copy of this board."),
    ('"Snapshot from your files. "], "Claude writes it from the initiative\'s progress file. Open the board in Claude for live updates and task ticks."',
     '"Your PMM OS Board. "], "ChatGPT writes it from your chat and gives you a fresh copy when something changes. Say board in the chat for the newest one."'),
    ("Open it in Claude, signed in as the person it belongs to.", "Ask ChatGPT in the chat for a fresh copy."),
    ("Paste it as the first message of a new Claude chat.", "Paste it as the first message of a new ChatGPT chat in the same project, with board-state.json attached."),
    ("<span>With PMM OS added.</span>", "<span>In the same project, with PMM OS added.</span>"),
    ("This board only shows the initiative, and it updates by itself.", "This board only shows the initiative. Say board in the chat for a fresh copy."),
    ('"From your files · updated " + ago(u) : "From your files"', '"From your chat · updated " + ago(u) : "From your chat"'),
    ("It updates by itself as Claude works.", "ChatGPT gives you a fresh copy as the work moves."),
    ("Tap a choice there or reply with the number.", "Reply there with the number of a choice."),
    ("Tap every choice that fits there, or reply with the numbers, for example 1, 3.", "Reply there with every number that fits, for example 1, 3."),
    ("Claude", "ChatGPT"),
    ("\x00CC", "Claude Code"),
]

BOARD_PY = '''#!/usr/bin/env python3
"""Write the PMM OS Board page with the initiative's state in it.

    python3 scripts/board.py board-state.json pmm-os-board.html

Run from the skill folder. A missing or empty state file gives the new, empty board (Task 0, Start).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAG = '<script type="application/json" id="board-state">{}</script>'


def main():
    if len(sys.argv) != 3:
        raise SystemExit("usage: python3 scripts/board.py board-state.json pmm-os-board.html")
    state = {}
    if os.path.exists(sys.argv[1]) and os.path.getsize(sys.argv[1]):
        with open(sys.argv[1], encoding="utf-8") as f:
            state = json.load(f)
    with open(os.path.join(HERE, "assets", "pmm-os-board.html"), encoding="utf-8") as f:
        page = f.read()
    if page.count(TAG) != 1:
        raise SystemExit("board.py: the board page has no empty board-state block")
    block = json.dumps(state, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\\\/")
    with open(sys.argv[2], "w", encoding="utf-8") as f:
        f.write(page.replace(TAG, TAG.replace("{}", block)))
    print("Wrote %s (%d deliverables, %d questions, %d to-dos)" % (
        sys.argv[2], len(state.get("deliverables") or {}), len(state.get("questions") or {}), len(state.get("todos") or {})))


if __name__ == "__main__":
    main()
'''


def build():
    if not os.path.isdir(SRC):
        raise SystemExit("build-chatgpt-plugin: run scripts/build-plugin.py first")
    claude_manifest = json.loads(read(os.path.join(SRC, ".claude-plugin", "plugin.json")))
    files = {}
    for base, _, names in os.walk(os.path.join(SRC, "skills", "pmm-os", "references")):
        for n in names:
            p = os.path.join(base, n)
            files[os.path.relpath(p, SRC).replace(os.sep, "/")] = read(p)
    for n in ("LICENSE", "NOTICE.md"):
        files[n] = read(os.path.join(SRC, n))

    skill = read(os.path.join(SRC, SKILL + "SKILL.md"))
    m = re.match(r'---\nname: pmm-os\ndescription: "(.*?)"\n---\n', skill, re.S)
    if not m:
        raise SystemExit("build-chatgpt-plugin: the Claude SKILL.md has no frontmatter")
    counts = re.search(r"with (\d+) agents and (\d+) deliverable templates", m.group(1))
    agents, templates = counts.group(1), counts.group(2)
    description = (
        "PMM OS, the product marketing operating system (not Product OS). Use it when the user says 'Start PMM OS', "
        "'PMM OS' or 'PMM OS board', or asks for product marketing work such as positioning, messaging, battlecards, "
        "GTM plans, campaigns, video campaigns and launch plans. It guides a Product Marketing Manager through 10 stages "
        "with %s agents and %s deliverable templates: one question at a time with numbered choices, a Governance Check "
        "before approval, publishing only after the PMM's yes, and a PMM OS Board page. Do not use it for product "
        "management (PRDs, Jira tickets) unless the user says PMM OS." % (agents, templates))
    body = skill[m.end():]
    body = swap(body, SKILL_PAIRS, "the Claude SKILL.md")
    body = section(body, "## 7. The board", "**Short replies**", BOARD, "the Claude SKILL.md")
    if body.count("## 9. More than one chat") != 1:
        raise SystemExit("build-chatgpt-plugin: the Claude SKILL.md has no section 9")
    body = body[:body.find("## 9. More than one chat")] + MULTI  # section 9 is the last one
    assert '"' not in description and len(description) <= 1024, len(description)
    files[SKILL + "SKILL.md"] = '---\nname: pmm-os\ndescription: "%s"\n---\n\n%s' % (description, body)

    files[SKILL + "assets/pmm-os-board.html"] = swap(read(os.path.join(SRC, SKILL + "assets", "pmm-os-board.txt")),
                                                    BOARD_PAIRS, "the board page")
    files[SKILL + "scripts/board.py"] = BOARD_PY
    files[SKILL + "agents/openai.yaml"] = (
        "interface:\n"
        "  display_name: \"PMM OS\"\n"
        "  short_description: \"Product marketing OS: guided questions, 10 stages, %s agents, a PMM OS Board\"\n"
        "  default_prompt: \"Start PMM OS\"\n"
        "  brand_color: \"#3B5BFD\"\n"
        "policy:\n"
        "  allow_implicit_invocation: true\n" % agents)

    manifest = {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
        "name": "pmm-os",
        "version": claude_manifest["version"],
        "description": "PMM OS, the AI-powered operating system for product marketing: guided questions, 10 stages, "
                       "%s agents, %s deliverable templates and a PMM OS Board. Type \"@PMM OS Start PMM OS\", or choose Try in chat." % (agents, templates),
        "author": {"name": "Hernán Cristaldi"},
        "homepage": REPO,
        "repository": REPO,
        "license": "MIT",
        "keywords": ["product marketing", "pmm", "positioning", "messaging", "go-to-market", "launch", "campaigns"],
    }
    files["plugin.json"] = json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
    legacy = {k: v for k, v in manifest.items() if k != "$schema"}
    legacy["skills"] = "./skills/"
    legacy["interface"] = {"displayName": "PMM OS", "shortDescription": "Product marketing OS with a PMM OS Board",
                           "developerName": "Hernán Cristaldi", "category": "Productivity",
                           "websiteURL": REPO, "defaultPrompt": ["Start PMM OS"], "brandColor": "#3B5BFD"}
    files[".codex-plugin/plugin.json"] = json.dumps(legacy, indent=2, ensure_ascii=False) + "\n"
    files["README.md"] = (
        "# PMM OS for ChatGPT\n\n"
        "Built by `scripts/build-chatgpt-plugin.py` from the same agents, playbooks and templates as the Claude plugin. "
        "Do not edit by hand.\n\n"
        "1. Upload `pmm-os-chatgpt-plugin.zip` in ChatGPT: **Plugins → Add → Upload plugin archive**, or the skill alone, "
        "`pmm-os-chatgpt-skill.zip`: **Plugins → Skills → Add → Upload from your computer**\n"
        "2. Open a new chat and say **Start PMM OS**\n\n"
        "Full steps: [PMM OS in ChatGPT](%s/blob/main/chatgpt/README.md)\n" % REPO)
    return files


def zipped(files, prefix=""):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for path in sorted(files):
            info = zipfile.ZipInfo(prefix + path, STAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, files[path].encode("utf-8"))
    return buf.getvalue()


def main():
    files = build()
    skill_files = {p[len(SKILL):]: t for p, t in files.items() if p.startswith(SKILL)}
    plugin_zip, skill_zip = zipped(files), zipped(skill_files, "pmm-os/")
    if "--check" in sys.argv:
        stale = []
        for path, text in files.items():
            p = os.path.join(OUT, path)
            if not os.path.exists(p) or read(p) != text:
                stale.append(path)
        for base, _, names in os.walk(OUT):
            for n in names:
                rel = os.path.relpath(os.path.join(base, n), OUT).replace(os.sep, "/")
                if rel not in files:
                    stale.append(rel)
        for p, data in ((ZIP_PLUGIN, plugin_zip), (ZIP_SKILL, skill_zip)):
            if not os.path.exists(p) or open(p, "rb").read() != data:
                stale.append(os.path.relpath(p, ROOT))
        if stale:
            print("build-chatgpt-plugin: out of date (%d): %s" % (len(stale), ", ".join(sorted(stale)[:8])))
            sys.exit(1)
        print("build-chatgpt-plugin: up to date (%d files)" % len(files))
        return
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    for path, text in files.items():
        p = os.path.join(OUT, path)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)
    with open(ZIP_PLUGIN, "wb") as f:
        f.write(plugin_zip)
    with open(ZIP_SKILL, "wb") as f:
        f.write(skill_zip)
    print("build-chatgpt-plugin: wrote chatgpt/plugin/pmm-os/ (%d files), %s (%d KB), %s (%d KB)" % (
        len(files), os.path.basename(ZIP_PLUGIN), len(plugin_zip) // 1024, os.path.basename(ZIP_SKILL), len(skill_zip) // 1024))


if __name__ == "__main__":
    main()
