#!/bin/bash
# PMM OS static validation. Modeled on Product OS scripts/validate.sh.
# Run from anywhere: ./scripts/validate.sh   (exit 1 if any check fails)

set -u

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(dirname "$SCRIPT_DIR")"
cd "$ROOT"

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

CHECKS_PASSED=0
CHECKS_FAILED=0
WARNINGS=0

log_check() { echo -e "\n${YELLOW}[CHECK]${NC} $1"; }
log_pass() { echo -e "${GREEN}[PASS]${NC} $1"; CHECKS_PASSED=$((CHECKS_PASSED + 1)); }
log_fail() { echo -e "${RED}[FAIL]${NC} $1"; CHECKS_FAILED=$((CHECKS_FAILED + 1)); }
log_warn() { echo -e "${YELLOW}[WARN]${NC} $1"; WARNINGS=$((WARNINGS + 1)); }

# run "<label>" <command...>: pass if the command exits 0, show its output either way
run() {
    local label="$1"; shift
    local out
    if out="$("$@" 2>&1)"; then
        [[ -n "$out" ]] && echo "$out" | tail -5
        log_pass "$label"
    else
        echo "$out" | tail -40
        log_fail "$label"
    fi
}

echo "PMM OS Static Validation"
echo "========================"

# 1. Counts: 49 agents, 40 commands, 50 templates, 10 stage playbooks
log_check "Counts"
count() { find "$1" -maxdepth "$2" -name "$3" -type f | wc -l | tr -d ' '; }
AGENTS=$(count .claude/agents 1 '*.md')
COMMANDS=$(count .claude/commands 1 '*.md')
TEMPLATES=$(find templates -mindepth 2 -name '*.md' -type f | wc -l | tr -d ' ')
STAGES=$(count .claude/skills 1 'stage-*.md')
CURSOR=$(count .cursor/agents 1 '*.md')
echo "agents=$AGENTS commands=$COMMANDS templates=$TEMPLATES stage playbooks=$STAGES cursor agents=$CURSOR"
if [[ "$AGENTS" == 49 && "$COMMANDS" == 40 && "$TEMPLATES" == 50 && "$STAGES" == 10 && "$CURSOR" == 49 ]]; then
    log_pass "49 agents, 40 commands, 50 templates, 10 stages, 49 Cursor agents"
else
    log_fail "counts differ from 49 / 40 / 50 / 10 / 49"
fi

# 2. No wrong counts anywhere (39, 24 or 35 roles, skills, templates ...)
log_check "No wrong counts"
FAKE=$(grep -rniE '\b(39|24|35)\+?[[:space:]]+(ai[[:space:]]+|pmm[[:space:]]+|agent[[:space:]]+|specialist[[:space:]]+|deliverable[[:space:]]+|reusable[[:space:]]+)?(agents?|roles?|skills?|templates?|deliverables?|specialists?|commands?|playbooks?)\b' \
    --include='*.md' --include='*.mdc' --include='*.html' --include='*.svg' --include='*.json' --include='*.yaml' \
    --exclude-dir=.git --exclude-dir=.pmm-spec --exclude-dir=node_modules --exclude-dir=initiatives . || true)
if [[ -z "$FAKE" ]]; then
    log_pass "no 39 / 24 / 35 used as a role, skill or template count"
else
    echo "$FAKE" | head -20
    log_fail "wrong counts found"
fi

# 3. Template owners
log_check "Template owners"
run "each template has exactly one owner agent" python3 scripts/check_owners.py

# 4. Paths and links
log_check "Paths and links"
run "every repo path and relative link resolves (incl. marketplace/pmm-os and chatgpt/pack)" python3 scripts/check_paths.py

# 5. No references to examples/ (not shipped: no fake example content)
log_check "No examples/ references"
EX=$(grep -rn 'examples/' --include='*.md' --include='*.mdc' --include='*.html' --include='*.py' --include='*.json' \
    --exclude-dir=.git --exclude-dir=.pmm-spec --exclude-dir=node_modules --exclude-dir=initiatives . || true)
if [[ -z "$EX" && ! -e examples ]]; then
    log_pass "no examples/ folder and nothing points at one"
else
    echo "$EX" | head -10
    log_fail "examples/ is referenced or exists"
fi

# 6. Doc hygiene (current state only). The files that state the rule quote the patterns
# they forbid, so they are not linted. Built copies are checked through their sources.
log_check "Doc hygiene"
HYGIENE_FILES=$(find .claude .cursor templates docs claude-ai artifact initiatives chatgpt/README.md chatgpt/project-instructions.md \
    README.md CLAUDE.md NOTICE.md \( -name '*.md' -o -name '*.mdc' \) -type f 2>/dev/null \
    | grep -vE '(^|/)\.claude/skills/(clear-output|doc-hygiene)\.md$|(^|/)\.claude/commands/cleanup\.md$|(^|/)\.claude/agents/governance-check\.md$|(^|/)\.cursor/(agents/governance-check\.md|rules/.*hygiene.*)$' \
    | sort)
# shellcheck disable=SC2086
run "no version banners, history blocks or change narratives" python3 scripts/doc-hygiene-check.py lint $HYGIENE_FILES

# 7. Board page: JSON blocks and the script
log_check "PMM OS Board"
if command -v node >/dev/null 2>&1; then
    run "board JSON blocks parse, script passes node --check, catalog matches the agents" python3 scripts/check_board.py
else
    log_fail "node is not installed; cannot check the board script"
fi

# 8. JSON files
log_check "JSON files"
run "plugin and marketplace manifests parse" python3 -c '
import json, sys
for f in sys.argv[1:]:
    json.load(open(f, encoding="utf-8"))
print("%d JSON files parse" % (len(sys.argv) - 1))
' .claude-plugin/marketplace.json marketplace/pmm-os/.claude-plugin/plugin.json

# 9. SVGs well-formed
log_check "SVG images"
run "every SVG in docs/images is well-formed XML" python3 -c '
import glob, xml.etree.ElementTree as ET
files = sorted(glob.glob("docs/images/*.svg"))
for f in files:
    ET.parse(f)
print("%d SVG files well-formed" % len(files))
'

# 10. Built outputs are current
log_check "Built outputs"
run "plugin marketplace/pmm-os/ is up to date" python3 scripts/build-plugin.py --check
run "ChatGPT pack chatgpt/pack/ is up to date" python3 scripts/build-chatgpt-pack.py --check
run "ChatGPT plugin chatgpt/plugin/ and its zips are up to date" python3 scripts/build-chatgpt-plugin.py --check

# 11. Generators reproduce what is on disk
log_check "Generators reproduce the content"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
mkdir -p "$TMP/repo"
tar --exclude=.git --exclude=node_modules --exclude=.pmm-spec --exclude=initiatives -cf - . | tar -xf - -C "$TMP/repo"
GEN_OK=1
(cd "$TMP/repo" \
    && python3 scripts/templates/gen.py >/dev/null \
    && python3 scripts/regen_cursor.py >/dev/null \
    && python3 scripts/board_catalog.py >/dev/null \
    && python3 scripts/gen_svgs.py >/dev/null) || GEN_OK=0
find "$TMP/repo" -name __pycache__ -type d -prune -exec rm -rf {} +
DIFF=$(diff -r -x __pycache__ -x .git -x node_modules -x .pmm-spec -x initiatives . "$TMP/repo" 2>&1 || true)
if [[ "$GEN_OK" == 1 && -z "$DIFF" ]]; then
    log_pass "templates, stage playbooks, Cursor agents, board catalog and SVGs regenerate byte-identical"
else
    echo "$DIFF" | head -20
    log_fail "a generator does not reproduce the files on disk (run it, or update its data)"
fi

# 12. Claude Code plugin validation, when the CLI is installed
log_check "Claude Code plugin validation"
if command -v claude >/dev/null 2>&1; then
    run "claude plugin validate --strict marketplace/pmm-os" claude plugin validate --strict marketplace/pmm-os
    run "claude plugin validate --strict . (marketplace)" claude plugin validate --strict .
else
    log_warn "claude CLI not installed; skipped (the build checks every plugin path itself)"
fi

echo ""
echo "========================"
echo -e "Passed: ${GREEN}${CHECKS_PASSED}${NC}  Failed: ${RED}${CHECKS_FAILED}${NC}  Warnings: ${YELLOW}${WARNINGS}${NC}"
[[ "$CHECKS_FAILED" -eq 0 ]]
