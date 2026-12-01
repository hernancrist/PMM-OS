#!/usr/bin/env python3
"""Check the PMM OS Board page (artifact/pmm-os-board.html).

1. Every <script type="application/json"> block parses as JSON.
2. Every plain <script> block parses as JavaScript (node --check).
3. The catalog matches the files on disk: 10 stages, one deliverable per template in
   templates/<stage-folder>/, one role per agent in .claude/agents/, and every owner and
   contributor is an agent. Rebuild it with python3 scripts/board_catalog.py.
4. Start has 6 steps, and step 1 offers the starting scenarios as options, one recommended.
5. The board-state block ships empty ({}): the board never ships initiative data.

Usage:
    python3 scripts/check_board.py
"""
import json
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOARD = os.path.join(ROOT, "artifact", "pmm-os-board.html")
SCRIPT = re.compile(r"<script([^>]*)>(.*?)</script>", re.S)


def main():
    html = open(BOARD, encoding="utf-8").read()
    problems, json_blocks, js_blocks = [], {}, 0
    for attrs, body in SCRIPT.findall(html):
        if "src=" in attrs:
            continue
        if "application/json" in attrs:
            m = re.search(r'id="([^"]+)"', attrs)
            name = m.group(1) if m else "(no id)"
            try:
                json_blocks[name] = json.loads(body)
            except ValueError as exc:
                problems.append("JSON block %s does not parse: %s" % (name, exc))
            continue
        js_blocks += 1
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as fh:
            fh.write(body)
        try:
            res = subprocess.run(["node", "--check", fh.name], capture_output=True, text=True)
        except FileNotFoundError:
            problems.append("node is not installed; cannot check the board script")
            break
        finally:
            os.unlink(fh.name)
        if res.returncode:
            problems.append("script block %d does not parse:\n%s" % (js_blocks, res.stderr.strip()[:600]))

    agents = {f[:-3] for f in os.listdir(os.path.join(ROOT, ".claude", "agents")) if f.endswith(".md")}
    cat = json_blocks.get("catalog")
    if cat is None:
        problems.append("no catalog JSON block")
    else:
        stages = cat.get("stages", [])
        dels = [d for s in stages for d in s.get("deliverables", [])]
        tdir = os.path.join(ROOT, "templates")
        templates = {(sd, f[:-3]) for sd in os.listdir(tdir) if os.path.isdir(os.path.join(tdir, sd)) for f in os.listdir(os.path.join(tdir, sd)) if f.endswith(".md")}
        have = {(s.get("slug"), d.get("id")) for s in stages for d in s.get("deliverables", [])}
        for label, got, want in (("stages", len(stages), 10), ("deliverables", len(dels), len(templates)),
                                 ("start steps", len(cat.get("start", [])), 6), ("roles", len(cat.get("roles", [])), len(agents))):
            if got != want:
                problems.append("catalog has %d %s, expected %d (run python3 scripts/board_catalog.py)" % (got, label, want))
        for sd, t in sorted(templates - have):
            problems.append("template %s/%s is not on the board (run python3 scripts/board_catalog.py)" % (sd, t))
        for slug in sorted(agents - {r.get("slug") for r in cat.get("roles", [])}):
            problems.append("agent %s is not on the board (run python3 scripts/board_catalog.py)" % slug)
        st1 = (cat.get("start") or [{}])[0]
        if not st1.get("options") or sum(1 for o in st1["options"] if o.get("recommended")) != 1:
            problems.append("Start step 1 needs its options, with exactly one recommended")
        for d in dels:
            for who in [d.get("owner")] + d.get("contributors", []):
                if who not in agents:
                    problems.append("deliverable %s names %s, which is not an agent" % (d.get("id"), who))
        for r in cat.get("roles", []):
            if r.get("slug") not in agents:
                problems.append("role %s is not an agent" % r.get("slug"))

    if json_blocks.get("board-state") != {}:
        problems.append("the board-state block must ship as {}")
    for p in problems:
        print(p)
    print("board: %d JSON blocks, %d script blocks, %s" % (len(json_blocks), js_blocks,
                                                            "%d problems" % len(problems) if problems else "all parse"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
