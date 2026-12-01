#!/usr/bin/env python3
"""Generate the diagrams in docs/images/ (hero, lifecycle, how it works, loop, layers, capabilities,
user workflow, task steps, icon).

Usage:
    python3 scripts/gen_svgs.py [out-dir]   # default: docs/images
"""
import math, os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs", "images")
INK = "#0f1420"
PANEL = "#161c2b"
PANEL2 = "#1c2336"
LINE = "#2a3350"
PAPER = "#f4f6fa"
MUTED = "#a3abbf"
DIM = "#6f7892"
BLUE = "#4f6ff0"
VIOLET = "#9b7af0"
PINK = "#e27bc0"
TEAL = "#3cc6b0"
SANS = "Geist, Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'Geist Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def defs(extra=""):
    return f"""<defs>
  <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{BLUE}"/><stop offset="1" stop-color="{VIOLET}"/>
  </linearGradient>
  <linearGradient id="brandDiag" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{BLUE}"/><stop offset="1" stop-color="{VIOLET}"/>
  </linearGradient>
  <radialGradient id="glowBlue" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0" stop-color="{BLUE}" stop-opacity="0.45"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="glowViolet" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0" stop-color="{VIOLET}" stop-opacity="0.40"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/>
  </radialGradient>
  <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
    <path d="M40 0H0V40" fill="none" stroke="#ffffff" stroke-opacity="0.04" stroke-width="1"/>
  </pattern>
  {extra}
</defs>"""


def frame(w, h, body, title, desc, extra_defs=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
<title id="t">{esc(title)}</title>
<desc id="d">{esc(desc)}</desc>
{defs(extra_defs)}
<rect width="{w}" height="{h}" rx="20" fill="{INK}"/>
<rect width="{w}" height="{h}" rx="20" fill="url(#grid)"/>
{body}
<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="19.5" fill="none" stroke="{LINE}"/>
</svg>
"""


def write(name, svg):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(svg)


# ---------------- hero ----------------
def hero():
    W, H = 1280, 520
    b = []
    b.append(f'<ellipse cx="1060" cy="90" rx="420" ry="300" fill="url(#glowViolet)"/>')
    b.append(f'<ellipse cx="180" cy="500" rx="460" ry="280" fill="url(#glowBlue)"/>')
    # eyebrow
    b.append(f'<rect x="64" y="64" width="232" height="30" rx="15" fill="{PANEL2}" stroke="{LINE}"/>')
    b.append(f'<circle cx="84" cy="79" r="5" fill="url(#brand)"/>')
    b.append(f'<text x="98" y="84" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{MUTED}">INTRODUCING PMM OS</text>')
    # headline
    b.append(f'<text x="62" y="178" font-family="{SANS}" font-size="64" font-weight="700" letter-spacing="-2" fill="{PAPER}">Product Marketing.</text>')
    b.append(f'<text x="62" y="252" font-family="{SANS}" font-size="64" font-weight="700" letter-spacing="-2" fill="url(#brand)">Reimagined with AI.</text>')
    b.append(f'<text x="64" y="304" font-family="{SANS}" font-size="22" fill="{MUTED}">Less time building documents. More time driving market impact.</text>')
    # stats
    stats = [("49", "AI agents"), ("50", "deliverable templates"), ("10", "connected stages")]
    x = 64
    for n, label in stats:
        w = 64 + len(label) * 9.2 + 16
        b.append(f'<rect x="{x}" y="344" width="{w:.0f}" height="64" rx="14" fill="{PANEL}" stroke="{LINE}"/>')
        b.append(f'<text x="{x+18}" y="388" font-family="{SANS}" font-size="30" font-weight="700" fill="url(#brand)">{n}</text>')
        b.append(f'<text x="{x+62}" y="383" font-family="{SANS}" font-size="15" fill="{PAPER}">{label}</text>')
        x += w + 14
    b.append(f'<text x="64" y="452" font-family="{MONO}" font-size="13" letter-spacing="1.5" fill="{DIM}">AI ACCELERATES THE WORK · PRODUCT MARKETERS OWN THE STRATEGY</text>')
    # OS panel
    px, py, pw, ph = 820, 64, 396, 392
    b.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="18" fill="{PANEL}" stroke="{LINE}"/>')
    b.append(f'<rect x="{px}" y="{py}" width="{pw}" height="4" rx="2" fill="url(#brand)"/>')
    b.append(f'<text x="{px+24}" y="{py+42}" font-family="{SANS}" font-size="18" font-weight="700" fill="{PAPER}">PMM OS</text>')
    b.append(f'<rect x="{px+pw-84}" y="{py+24}" width="60" height="24" rx="12" fill="#13261f" stroke="#245a45"/>')
    b.append(f'<circle cx="{px+pw-70}" cy="{py+36}" r="4" fill="{TEAL}"/>')
    b.append(f'<text x="{px+pw-60}" y="{py+41}" font-family="{MONO}" font-size="12" fill="{TEAL}">live</text>')
    layers = [
        ("01", "Intelligence", "Stages 01–03", BLUE),
        ("02", "Strategy", "Stages 04–06", VIOLET),
        ("03", "Activation", "Stages 07–08", PINK),
        ("04", "Optimization", "Stages 09–10", TEAL),
    ]
    y = py + 72
    for num, name, stages, col in layers:
        b.append(f'<rect x="{px+20}" y="{y}" width="{pw-40}" height="62" rx="12" fill="{PANEL2}" stroke="{LINE}"/>')
        b.append(f'<rect x="{px+20}" y="{y}" width="5" height="62" rx="2.5" fill="{col}"/>')
        b.append(f'<text x="{px+42}" y="{y+26}" font-family="{MONO}" font-size="11" letter-spacing="1.5" fill="{col}">LAYER {num}</text>')
        b.append(f'<text x="{px+42}" y="{y+48}" font-family="{SANS}" font-size="18" font-weight="600" fill="{PAPER}">{name}</text>')
        b.append(f'<text x="{px+pw-40}" y="{y+40}" text-anchor="end" font-family="{MONO}" font-size="12" fill="{MUTED}">{stages}</text>')
        y += 74
    b.append(f'<text x="{px+pw/2}" y="{py+ph-16}" text-anchor="middle" font-family="{MONO}" font-size="11" letter-spacing="1.2" fill="{DIM}">EVERY OUTPUT INFORMS THE NEXT DECISION</text>')
    write("pmm-os-hero.svg", frame(W, H, "\n".join(b),
        "PMM OS: Product Marketing. Reimagined with AI.",
        "PMM OS banner. Less time building documents, more time driving market impact. 49 AI agents, 50 deliverable templates, 10 connected stages in four layers: Intelligence, Strategy, Activation, Optimization."))


# ---------------- lifecycle ----------------
def lifecycle():
    W, H = 1400, 400
    b = []
    b.append(f'<ellipse cx="700" cy="420" rx="700" ry="200" fill="url(#glowBlue)" opacity="0.6"/>')
    b.append(f'<text x="48" y="58" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{MUTED}">THE PMM LIFECYCLE</text>')
    b.append(f'<text x="48" y="92" font-family="{SANS}" font-size="28" font-weight="700" fill="{PAPER}">One operating system. <tspan fill="url(#brand)">Ten connected stages.</tspan></text>')
    stages = [
        ("01", ["Intake &", "Alignment"]), ("02", ["Market", "Intelligence"]), ("03", ["Audience", "& ICP"]),
        ("04", ["Positioning", "& Messaging"]), ("05", ["Pricing &", "Packaging"]), ("06", ["GTM", "Strategy"]),
        ("07", ["Sales", "Enablement"]), ("08", ["Launch &", "Activation"]),
        ("09", ["Measure &", "Optimize"]), ("10", ["Learn &", "Refresh"]),
    ]
    layers = [("01 · INTELLIGENCE", 0, 3, BLUE), ("02 · STRATEGY", 3, 6, VIOLET),
              ("03 · ACTIVATION", 6, 8, PINK), ("04 · OPTIMIZATION", 8, 10, TEAL)]
    x0 = 48
    startw = 96
    gap = 10
    lgap = 16  # extra gap between layers
    cw = (W - 2 * x0 - startw - 24 - 9 * gap - 3 * lgap) / 10
    xs = []
    x = x0 + startw + 24
    for i in range(10):
        xs.append(x)
        x += cw + gap
        if i in (2, 5, 7):
            x += lgap
    cy, ch = 178, 150
    # Start chip
    b.append(f'<rect x="{x0}" y="{cy}" width="{startw}" height="{ch}" rx="14" fill="{PANEL2}" stroke="{LINE}" stroke-dasharray="4 4"/>')
    b.append(f'<text x="{x0+startw/2}" y="{cy+62}" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="1.5" fill="{MUTED}">START</text>')
    b.append(f'<text x="{x0+startw/2}" y="{cy+88}" text-anchor="middle" font-family="{SANS}" font-size="14" fill="{PAPER}">6 steps</text>')
    b.append(f'<text x="{x0+startw/2}" y="{cy+108}" text-anchor="middle" font-family="{SANS}" font-size="12" fill="{PAPER}">incl. playback</text>')
    # flow line
    b.append(f'<line x1="{x0+startw}" y1="{cy+ch/2}" x2="{xs[0]}" y2="{cy+ch/2}" stroke="{DIM}" stroke-width="2"/>')
    b.append(f'<path d="M{xs[0]-8} {cy+ch/2-5} L{xs[0]} {cy+ch/2} L{xs[0]-8} {cy+ch/2+5}" fill="none" stroke="{DIM}" stroke-width="2"/>')
    for name, a, z, col in layers:
        lx1 = xs[a]
        lx2 = xs[z - 1] + cw
        b.append(f'<rect x="{lx1}" y="{cy-44}" width="{lx2-lx1:.1f}" height="28" rx="8" fill="{col}" fill-opacity="0.14" stroke="{col}" stroke-opacity="0.55"/>')
        b.append(f'<text x="{(lx1+lx2)/2:.1f}" y="{cy-25}" text-anchor="middle" font-family="{MONO}" font-size="12" font-weight="600" letter-spacing="1.5" fill="{col}">{name}</text>')
        for i in range(a, z):
            num, lines = stages[i]
            sx = xs[i]
            b.append(f'<rect x="{sx:.1f}" y="{cy}" width="{cw:.1f}" height="{ch}" rx="14" fill="{PANEL}" stroke="{LINE}"/>')
            b.append(f'<rect x="{sx:.1f}" y="{cy}" width="{cw:.1f}" height="4" rx="2" fill="{col}"/>')
            b.append(f'<text x="{sx+14:.1f}" y="{cy+48}" font-family="{SANS}" font-size="30" font-weight="700" fill="{col}">{num}</text>')
            for k, ln in enumerate(lines):
                b.append(f'<text x="{sx+14:.1f}" y="{cy+92+k*20}" font-family="{SANS}" font-size="13.5" font-weight="600" fill="{PAPER}">{esc(ln)}</text>')
    b.append(f'<text x="48" y="{H-30}" font-family="{SANS}" font-size="14" fill="{MUTED}">49 agents (29 stage · 5 PMM work · 15 system) · 50 deliverable templates · every output informs the next stage</text>')
    write("lifecycle.svg", frame(W, H, "\n".join(b),
        "The PMM OS lifecycle: Start plus 10 stages in four layers",
        "Start, then 10 stages. Intelligence: 01 Intake and Alignment, 02 Market Intelligence, 03 Audience and ICP. Strategy: 04 Positioning and Messaging, 05 Pricing and Packaging, 06 GTM Strategy. Activation: 07 Sales Enablement, 08 Launch and Activation. Optimization: 09 Measure and Optimize, 10 Learn and Refresh."))


# ---------------- how it works ----------------
def how():
    W, H = 1280, 470
    b = []
    b.append(f'<ellipse cx="1180" cy="40" rx="380" ry="220" fill="url(#glowViolet)"/>')
    b.append(f'<text x="48" y="58" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{MUTED}">HOW PMM OS WORKS</text>')
    b.append(f'<text x="48" y="92" font-family="{SANS}" font-size="28" font-weight="700" fill="{PAPER}">From context to execution. <tspan fill="url(#brand)">Without starting from zero.</tspan></text>')
    steps = [
        ("1", "Bring your context", ["Product description", "Target audience", "Competitive landscape", "Business objectives"], BLUE),
        ("2", "Activate AI agents", ["What is missing", "What to prioritize", "Which deliverables", "Which agents"], VIOLET),
        ("3", "Review, approve, execute", ["Refine the outputs", "Approve key decisions", "Governance Check", "Publish after your yes"], PINK),
    ]
    cw, ch, gap = 360, 270, 52
    x = 48
    y = 128
    for i, (n, title, items, col) in enumerate(steps):
        b.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="18" fill="{PANEL}" stroke="{LINE}"/>')
        b.append(f'<circle cx="{x+44}" cy="{y+48}" r="22" fill="{col}" fill-opacity="0.16" stroke="{col}"/>')
        b.append(f'<text x="{x+44}" y="{y+56}" text-anchor="middle" font-family="{SANS}" font-size="20" font-weight="700" fill="{col}">{n}</text>')
        b.append(f'<text x="{x+80}" y="{y+55}" font-family="{SANS}" font-size="21" font-weight="700" fill="{PAPER}">{title}</text>')
        b.append(f'<line x1="{x+24}" y1="{y+88}" x2="{x+cw-24}" y2="{y+88}" stroke="{LINE}"/>')
        for k, it in enumerate(items):
            iy = y + 124 + k * 36
            b.append(f'<rect x="{x+26}" y="{iy-11}" width="12" height="12" rx="3" fill="none" stroke="{col}" stroke-width="1.6"/>')
            b.append(f'<path d="M{x+29} {iy-5} l3 3 l5 -6" fill="none" stroke="{col}" stroke-width="1.6"/>')
            b.append(f'<text x="{x+50}" y="{iy}" font-family="{SANS}" font-size="16" fill="{PAPER}">{esc(it)}</text>')
        if i < 2:
            ax = x + cw + 8
            ay = y + ch / 2
            b.append(f'<line x1="{ax}" y1="{ay}" x2="{ax+gap-18}" y2="{ay}" stroke="{VIOLET}" stroke-opacity="0.8" stroke-width="2.5"/>')
            b.append(f'<path d="M{ax+gap-26} {ay-7} L{ax+gap-16} {ay} L{ax+gap-26} {ay+7}" fill="none" stroke="{VIOLET}" stroke-width="2.5" stroke-linejoin="round"/>')
        x += cw + gap
    b.append(f'<text x="{W/2}" y="{H-28}" text-anchor="middle" font-family="{SANS}" font-size="17" font-weight="600" fill="{PAPER}">AI accelerates the work. <tspan fill="url(#brand)">Product marketers own the strategy.</tspan></text>')
    write("how-it-works.svg", frame(W, H, "\n".join(b),
        "How PMM OS works in three steps",
        "1. Bring your context: product description, target audience, competitive landscape, business objectives. 2. Activate AI agents: what is missing, what to prioritize, which deliverables and agents. 3. Review, approve, execute: refine outputs, approve key decisions, Governance Check, publish after your yes."))


# ---------------- loop ----------------
def loop():
    W, H = 1000, 680
    cx, cy, r = 500, 350, 226
    b = []
    b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="300" ry="300" fill="url(#glowBlue)" opacity="0.7"/>')
    b.append(f'<text x="48" y="58" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{MUTED}">THE LEARNING LOOP</text>')
    nodes = [("Context", BLUE), ("Intelligence", "#6a72f1"), ("Strategy", VIOLET),
             ("Execution", PINK), ("Measurement", "#8aa0c8"), ("Learning", TEAL)]
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="url(#brandDiag)" stroke-width="2" stroke-opacity="0.55" stroke-dasharray="2 8" stroke-linecap="round"/>')
    # arrows: arc segments between nodes
    for k in range(6):
        a1 = math.radians(-90 + 60 * k + 21)
        a2 = math.radians(-90 + 60 * k + 39)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        x2, y2 = cx + r * math.cos(a2), cy + r * math.sin(a2)
        b.append(f'<path d="M{x1:.1f} {y1:.1f} A{r} {r} 0 0 1 {x2:.1f} {y2:.1f}" fill="none" stroke="{PAPER}" stroke-opacity="0.75" stroke-width="2.5" marker-end="url(#arrow)"/>')
    for k, (name, col) in enumerate(nodes):
        a = math.radians(-90 + 60 * k)
        nx, ny = cx + r * math.cos(a), cy + r * math.sin(a)
        w, h = 176, 50
        b.append(f'<rect x="{nx-w/2:.1f}" y="{ny-h/2:.1f}" width="{w}" height="{h}" rx="25" fill="{PANEL}" stroke="{col}" stroke-width="1.8"/>')
        b.append(f'<circle cx="{nx-w/2+24:.1f}" cy="{ny:.1f}" r="6" fill="{col}"/>')
        b.append(f'<text x="{nx+10:.1f}" y="{ny+6:.1f}" text-anchor="middle" font-family="{SANS}" font-size="18" font-weight="600" fill="{PAPER}">{name}</text>')
    b.append(f'<text x="{cx}" y="{cy-22}" text-anchor="middle" font-family="{SANS}" font-size="26" font-weight="700" fill="url(#brand)">PMM OS</text>')
    b.append(f'<text x="{cx}" y="{cy+10}" text-anchor="middle" font-family="{SANS}" font-size="16" fill="{PAPER}">Learning feeds the next</text>')
    b.append(f'<text x="{cx}" y="{cy+32}" text-anchor="middle" font-family="{SANS}" font-size="16" fill="{PAPER}">cycle of context.</text>')
    b.append(f'<text x="{cx}" y="{H-24}" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="1.5" fill="{DIM}">EVERY INSIGHT STRENGTHENS THE SYSTEM</text>')
    marker = f'<marker id="arrow" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{PAPER}" fill-opacity="0.85"/></marker>'
    write("loop.svg", frame(W, H, "\n".join(b),
        "The PMM OS learning loop",
        "Context, then Intelligence, Strategy, Execution, Measurement and Learning. Learning feeds the next cycle of context.", marker))


def icon():
    # The plugin icon: square, brand gradient, rendered to .claude-plugin/icon.png (see scripts/build-plugin.py).
    W = 1024
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{W}" viewBox="0 0 {W} {W}" role="img" aria-labelledby="t">
<title id="t">PMM OS</title>
<defs>
  <linearGradient id="brandDiag" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{BLUE}"/><stop offset="1" stop-color="{VIOLET}"/>
  </linearGradient>
</defs>
<rect width="{W}" height="{W}" fill="url(#brandDiag)"/>
<rect x="112" y="112" width="800" height="800" rx="160" fill="{INK}" fill-opacity="0.18" stroke="{PAPER}" stroke-opacity="0.35" stroke-width="8"/>
<text x="512" y="540" text-anchor="middle" font-family="Helvetica Neue, Helvetica, Arial, sans-serif" font-size="300" font-weight="700" letter-spacing="-8" fill="{PAPER}">PMM</text>
<text x="512" y="760" text-anchor="middle" font-family="Helvetica Neue, Helvetica, Arial, sans-serif" font-size="200" font-weight="700" letter-spacing="24" fill="{PAPER}" fill-opacity="0.92">OS</text>
</svg>
"""
    write("pmm-os-icon.svg", svg)


def wrap(text, n):
    out, line = [], ""
    for w in text.split():
        if len(line) + len(w) + 1 > n and line:
            out.append(line); line = w
        else:
            line = (line + " " + w).strip()
    if line:
        out.append(line)
    return out


def cards(name, eyebrow, head, tail, items, cols, title, desc, footer):
    W = 1280
    rows = (len(items) + cols - 1) // cols
    gap, x0 = 20, 48
    cw = (W - 2 * x0 - (cols - 1) * gap) / cols
    ch = 190
    H = 128 + rows * (ch + gap) + 60
    b = [f'<ellipse cx="1120" cy="40" rx="380" ry="220" fill="url(#glowViolet)"/>',
         f'<text x="48" y="58" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{MUTED}">{esc(eyebrow)}</text>',
         f'<text x="48" y="92" font-family="{SANS}" font-size="28" font-weight="700" fill="{PAPER}">{esc(head)} <tspan fill="url(#brand)">{esc(tail)}</tspan></text>']
    for i, (tag, t, d, col) in enumerate(items):
        x = x0 + (i % cols) * (cw + gap)
        y = 128 + (i // cols) * (ch + gap)
        b.append(f'<rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{ch}" rx="16" fill="{PANEL}" stroke="{LINE}"/>')
        b.append(f'<rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="4" rx="2" fill="{col}"/>')
        b.append(f'<text x="{x+22:.1f}" y="{y+36}" font-family="{MONO}" font-size="11" letter-spacing="1.5" fill="{col}">{esc(tag)}</text>')
        for k, ln in enumerate(wrap(t, int(cw / 11))):
            b.append(f'<text x="{x+22:.1f}" y="{y+64+k*24}" font-family="{SANS}" font-size="19" font-weight="700" fill="{PAPER}">{esc(ln)}</text>')
        tl = len(wrap(t, int(cw / 11)))
        for k, ln in enumerate(wrap(d, int(cw / 7.6))[:5]):
            b.append(f'<text x="{x+22:.1f}" y="{y+68+tl*24+k*19}" font-family="{SANS}" font-size="14" fill="{MUTED}">{esc(ln)}</text>')
    b.append(f'<text x="{W/2}" y="{H-26}" text-anchor="middle" font-family="{SANS}" font-size="16" font-weight="600" fill="{PAPER}">{esc(footer)}</text>')
    write(name, frame(W, H, "\n".join(b), title, desc))


def layers():
    items = [
        ("LAYER 01 · STAGES 01–03", "Intelligence", "Market research, customer insights, competitors, audience segmentation, and buyer intelligence.", BLUE),
        ("LAYER 02 · STAGES 04–06", "Strategy", "Positioning, messaging, value propositions, differentiation, pricing, packaging, and GTM strategy.", VIOLET),
        ("LAYER 03 · STAGES 07–08", "Activation", "Campaign planning, launch execution, sales enablement, stakeholder alignment, and commercial assets.", PINK),
        ("LAYER 04 · STAGES 09–10", "Optimization", "Performance measurement, competitive feedback, experiment results, adoption insights, and continuous improvement.", TEAL),
    ]
    cards("layers.svg", "THE SOLUTION", "One intelligent system.", "The entire PMM lifecycle.", items, 4,
          "The four layers of PMM OS",
          "Intelligence: " + items[0][2] + " Strategy: " + items[1][2] + " Activation: " + items[2][2] + " Optimization: " + items[3][2],
          "Every output informs the next decision. Every insight strengthens the system.")


def capabilities():
    items = [
        ("CAPABILITY", "Market & Competitive Intelligence", "Transform market signals and competitive research into structured insights, differentiated positioning, and strategic recommendations.", BLUE),
        ("CAPABILITY", "Positioning & Messaging Architecture", "Build consistent value propositions, messaging frameworks, narratives, and differentiated product stories.", VIOLET),
        ("CAPABILITY", "GTM Planning & Orchestration", "Coordinate audience strategy, launch plans, channel activities, stakeholders, and success criteria.", PINK),
        ("CAPABILITY", "Sales Enablement Intelligence", "Develop battlecards, sales narratives, pitch materials, objection handling, and customer-facing content.", BLUE),
        ("CAPABILITY", "AI-Powered Workflow Automation", "Accelerate structured drafting, reviews, gap assessments, and repeatable PMM activities through AI agents.", VIOLET),
        ("CAPABILITY", "Performance & Optimization", "Connect GTM objectives to measurable outcomes, analyze results, and translate feedback into strategic improvements.", TEAL),
    ]
    cards("capabilities.svg", "CAPABILITIES", "Built for the work", "Product Marketers actually do.", items, 3,
          "PMM OS capabilities",
          " ".join(t + ": " + d for _, t, d, _ in items),
          "AI accelerates the work. Product marketers own the strategy.")


AMBER = "#f0b45a"
ARROW = f'<marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{MUTED}"/></marker>' \
        f'<marker id="arrowV" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{VIOLET}"/></marker>' \
        f'<marker id="arrowA" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{AMBER}"/></marker>'


def step_box(b, x, y, w, h, tag, title, sub, col, n=None, chars=None):
    b.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="14" fill="{PANEL}" stroke="{LINE}"/>')
    b.append(f'<rect x="{x:.1f}" y="{y}" width="4" height="{h}" rx="2" fill="{col}"/>')
    tx = x + 20
    if n is not None:
        b.append(f'<circle cx="{x+34:.1f}" cy="{y+32}" r="15" fill="{col}" fill-opacity="0.16" stroke="{col}"/>')
        b.append(f'<text x="{x+34:.1f}" y="{y+37}" text-anchor="middle" font-family="{SANS}" font-size="14" font-weight="700" fill="{col}">{n}</text>')
        tx = x + 58
    b.append(f'<text x="{tx:.1f}" y="{y+28}" font-family="{MONO}" font-size="10.5" letter-spacing="1.4" fill="{col}">{esc(tag)}</text>')
    b.append(f'<text x="{tx:.1f}" y="{y+48}" font-family="{SANS}" font-size="16.5" font-weight="700" fill="{PAPER}">{esc(title)}</text>')
    for k, ln in enumerate(wrap(sub, chars or int(w / 7.4))[:4]):
        b.append(f'<text x="{x+20:.1f}" y="{y+74+k*18}" font-family="{SANS}" font-size="13" fill="{MUTED}">{esc(ln)}</text>')


def arrow(b, x1, y1, x2, y2, col=None, dash=False, marker="arrow"):
    c = col or MUTED
    d = ' stroke-dasharray="5 5"' if dash else ""
    b.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="2"{d} marker-end="url(#{marker})"/>')


def chip(b, x, y, text, col, dash=True):
    w = len(text) * 6.9 + 26
    d = ' stroke-dasharray="4 4"' if dash else ""
    b.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="28" rx="14" fill="{col}" fill-opacity="0.10" stroke="{col}" stroke-opacity="0.7"{d}/>')
    b.append(f'<text x="{x+13:.1f}" y="{y+18.5}" font-family="{SANS}" font-size="12.5" fill="{PAPER}">{esc(text)}</text>')
    return w


# ---------------- user workflow ----------------
def user_workflow():
    W, H = 1440, 1010
    b = [f'<ellipse cx="1300" cy="40" rx="420" ry="240" fill="url(#glowViolet)"/>',
         f'<ellipse cx="120" cy="980" rx="460" ry="240" fill="url(#glowBlue)"/>',
         f'<text x="48" y="58" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{MUTED}">YOUR WORKFLOW IN PMM OS</text>',
         f'<text x="48" y="92" font-family="{SANS}" font-size="28" font-weight="700" fill="{PAPER}">You say one line. <tspan fill="url(#brand)">Claude runs the rest, one task at a time.</tspan></text>']
    # Row A: start
    top = [("YOU SAY", '"Start PMM OS"', "In the Claude chat, or /pmm-os:guide in Claude Code.", BLUE),
           ("CLAUDE OPENS", "The board", "Beside the chat. Task 0 · Start · Question 1 of 6.", BLUE),
           ("TASK 0 · START", "Six questions", "Scenario, what it is, sources, approvers, destination, playback.", VIOLET),
           ("YOU DECIDE", "Accept the playback", "Stage path, deliverables, workstreams. Nothing is written before your yes.", VIOLET),
           ("CLAUDE NUMBERS", "Your tasks", "One task per deliverable on your path, in path order: T1, T2 ...", PINK)]
    x0, gap, y = 48, 32, 128
    w = (W - 2 * x0 - 4 * gap) / 5
    for i, (tag, t, sub, col) in enumerate(top):
        x = x0 + i * (w + gap)
        step_box(b, x, y, w, 132, tag, t, sub, col, chars=34)
        if i < 4:
            arrow(b, x + w + 4, y + 66, x + w + gap - 4, y + 66)
    # Row B: the task loop
    cx, cy, cw, chh = 48, 318, W - 96, 460
    b.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{chh}" rx="20" fill="{PANEL2}" fill-opacity="0.55" stroke="url(#brandDiag)" stroke-opacity="0.7" stroke-dasharray="6 6"/>')
    b.append(f'<text x="{cx+24}" y="{cy+32}" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{VIOLET}">FOR EACH TASK, IN ORDER · THE SAME STEPS EVERY TIME</text>')
    arrow(b, x0 + 4 * (w + gap) + w / 2, y + 136, x0 + 4 * (w + gap) + w / 2, cy - 4, VIOLET, marker="arrowV")
    ix, iw, ig = cx + 24, (cw - 48 - 3 * 40) / 4, 40
    r1 = [("1 · YOUR ANSWERS", "The agent asks", "The owner agent asks up to 5 questions, one at a time, with choices.", BLUE),
          ("2 · DRAFT", "Claude drafts", "From your sources and approved deliverables. Every claim sourced or an assumption.", BLUE),
          ("FRESH EYES", "Independent Reviewer", "Reads the draft cold against what it builds on and the quality bar.", VIOLET),
          ("3 · YOUR REVIEW", "You review", "Approve it, or ask for changes. Changes go back to the draft.", VIOLET)]
    r2 = [("THEN", "The board updates", "Status, link and where it is published. Then the next task.", TEAL),
          ("AFTER YOUR YES", "Publisher publishes", "After your yes on the exact plan, to the destination you chose.", TEAL),
          ("5 · APPROVED", "You approve", "You, or the approver you named. The task gets its check mark.", PINK),
          ("4 · GOVERNANCE CHECK", "Governance Check", "Claims, sources, approvals and brand rules. The final gate.", PINK)]
    y1, y2, bh = cy + 76, cy + 266, 120
    for i, (tag, t, sub, col) in enumerate(r1):
        x = ix + i * (iw + ig)
        step_box(b, x, y1, iw, bh, tag, t, sub, col, chars=40)
        if i < 3:
            arrow(b, x + iw + 4, y1 + 60, x + iw + ig - 4, y1 + 60)
    for i, (tag, t, sub, col) in enumerate(r2):
        x = ix + i * (iw + ig)
        step_box(b, x, y2, iw, bh, tag, t, sub, col, chars=40)
        if i < 3:
            arrow(b, x + iw + ig - 4, y2 + 60, x + iw + 4, y2 + 60)
    # down on the right, then up on the left (next task)
    rx = ix + 3 * (iw + ig) + iw / 2
    arrow(b, rx, y1 + bh + 4, rx, y2 - 4)
    lx = ix + iw / 2
    arrow(b, lx, y2 - 4, lx, y1 + bh + 4, VIOLET, marker="arrowV")
    b.append(f'<text x="{lx-12:.1f}" y="{(y1+bh+y2)/2+5:.1f}" text-anchor="end" font-family="{SANS}" font-size="13" font-weight="600" fill="{VIOLET}">Next task</text>')
    # changes needed: review back to draft, above row 1
    xr = ix + 3 * (iw + ig) + iw / 2
    xd = ix + 1 * (iw + ig) + iw / 2
    b.append(f'<path d="M{xr:.1f} {y1-2} C{xr:.1f} {y1-30} {xd:.1f} {y1-30} {xd:.1f} {y1-4}" fill="none" stroke="{AMBER}" stroke-width="1.8" stroke-dasharray="5 5" marker-end="url(#arrowA)"/>')
    b.append(f'<text x="{(xr+xd)/2:.1f}" y="{y1-30}" text-anchor="middle" font-family="{SANS}" font-size="12.5" fill="{AMBER}">Changes needed: back to the draft</text>')
    # later chip under step 1, rejoin chip to the right
    chip(b, lx + 18, y1 + bh + 21, 'Reply "later": it becomes an open item', AMBER)
    # destinations under publisher
    px = ix + 1 * (iw + ig)
    dx = px
    for d in ("Claude docs", "Google Docs", "Notion", "Confluence"):
        dx += chip(b, dx, y2 + bh + 14, d, TEAL, dash=False) + 8
    # Row C: branches, joined to the tasks box by a dashed line on the right margin
    yc = cy + chh + 40
    bot = [("MORE THAN ONE CHAT OR PERSON", "Workstreams", "Each owns its stages. The handover lives on the board; a new chat starts from its link and one prompt.", BLUE),
           ("BEFORE 08 LAUNCH", "Decide each open item", "Resolve it now, or carry it forward as an accepted risk, with who accepted it.", AMBER),
           ("AFTER 10 LEARN & REFRESH", "The next cycle", "What you learned feeds Stage 01 of the next initiative.", TEAL)]
    bw = (W - 96 - 2 * 32) / 3
    for i, (tag, t, sub, col) in enumerate(bot):
        step_box(b, 48 + i * (bw + 32), yc, bw, 128, tag, t, sub, col, chars=52)
    mx = W - 22
    tx5 = x0 + 4 * (w + gap) + w
    ly = yc - 20
    ax = 48 + bw / 2
    b.append(f'<path d="M{tx5+2:.1f} {y+100} H{mx} V{ly} H{ax:.1f} V{yc-4}" fill="none" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="5 5" stroke-opacity="0.8"/>')
    b.append(f'<path d="M{ax-6:.1f} {yc-12} L{ax:.1f} {yc-2} L{ax+6:.1f} {yc-12}" fill="none" stroke="{BLUE}" stroke-width="1.8"/>')
    b.append(f'<text x="{ax+12:.1f}" y="{ly-6}" font-family="{SANS}" font-size="12.5" fill="{BLUE}">Several chats or people? Split into workstreams</text>')
    b.append(f'<text x="{W/2}" y="{H-24}" text-anchor="middle" font-family="{SANS}" font-size="15" font-weight="600" fill="{PAPER}">You answer and approve in the chat. <tspan fill="url(#brand)">Nothing is published without your yes.</tspan></text>')
    write("user-workflow.svg", frame(W, H, "\n".join(b),
        "The PMM OS user workflow",
        "You say Start PMM OS. Claude opens the board beside the chat and asks the six Start questions. You accept the playback, and Claude numbers your tasks, one per deliverable on your path. "
        "For each task: the agent asks, Claude drafts, the Independent Reviewer critiques, you review, Governance Check runs, you approve, the Publisher publishes after your yes "
        "(Claude docs, Google Docs, Notion or Confluence), the board updates, then the next task. Reply later to make an open item. "
        "Branches: workstreams across chats or people with the handover on the board; before Launch each open item is resolved or accepted as a risk; Learn and Refresh feeds the next cycle.", ARROW))


# ---------------- task steps ----------------
def task_steps():
    W, H = 1440, 470
    b = [f'<ellipse cx="1300" cy="30" rx="380" ry="200" fill="url(#glowViolet)"/>',
         f'<text x="48" y="58" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{MUTED}">EVERY TASK RUNS THESE STEPS</text>',
         f'<text x="48" y="92" font-family="{SANS}" font-size="28" font-weight="700" fill="{PAPER}">From your answers <tspan fill="url(#brand)">to a published deliverable.</tspan></text>']
    steps = [("●", "in_progress · step 1", "Your answers", "Its owner agent asks up to 5 questions, one at a time, with the recommended answer marked. Reply later to make an open item.", BLUE),
             ("●", "in_progress · step 2", "Draft", "Claude writes from your sources and approved deliverables. Every claim sourced or labeled an assumption; gaps are named TBDs.", BLUE),
             ("◐", "in_review · step 3", "Your review", "The Independent Reviewer reads it cold first. You approve it, or ask for changes and it goes back to the draft.", VIOLET),
             ("◐", "in_review · step 4", "Governance Check", "Checks claims, sources, approvals and brand rules before approval. Pass, or changes needed.", PINK),
             ("✓", "approved", "Approved", "You, or the approver you named, say yes. The board marks the task done.", TEAL),
             ("✓", "published", "Published", "The Publisher sends it to your destination after your yes on the exact plan. The link lands on the board.", TEAL)]
    x0, gap = 48, 18
    w = (W - 2 * x0 - 5 * gap) / 6
    y, h = 132, 270
    for i, (mark, status, t, sub, col) in enumerate(steps):
        x = x0 + i * (w + gap)
        b.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="16" fill="{PANEL}" stroke="{LINE}"/>')
        b.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="4" rx="2" fill="{col}"/>')
        b.append(f'<circle cx="{x+36:.1f}" cy="{y+44}" r="20" fill="{col}" fill-opacity="0.16" stroke="{col}"/>')
        b.append(f'<text x="{x+36:.1f}" y="{y+50}" text-anchor="middle" font-family="{SANS}" font-size="17" font-weight="700" fill="{col}">{i+1}</text>')
        b.append(f'<text x="{x+w-18:.1f}" y="{y+50}" text-anchor="end" font-family="{SANS}" font-size="18" fill="{col}">{mark}</text>')
        b.append(f'<text x="{x+20:.1f}" y="{y+94}" font-family="{SANS}" font-size="18" font-weight="700" fill="{PAPER}">{esc(t)}</text>')
        b.append(f'<text x="{x+20:.1f}" y="{y+116}" font-family="{MONO}" font-size="11" letter-spacing="0.6" fill="{col}">{esc(status)}</text>')
        for k, ln in enumerate(wrap(sub, 25)[:7]):
            b.append(f'<text x="{x+20:.1f}" y="{y+146+k*19}" font-family="{SANS}" font-size="13" fill="{MUTED}">{esc(ln)}</text>')
        if i < 5:
            b.append(f'<path d="M{x+w+3:.1f} {y+h/2-6} L{x+w+gap-3:.1f} {y+h/2} L{x+w+3:.1f} {y+h/2+6}" fill="none" stroke="{VIOLET}" stroke-width="2" stroke-linejoin="round"/>')
    b.append(f'<text x="48" y="{H-28}" font-family="{SANS}" font-size="14" fill="{MUTED}">Off the main line: <tspan fill="{AMBER}">– deferred</tspan> (waiting on missing information, an open item) and <tspan fill="{AMBER}">– skipped</tspan> (not on your path, with the reason). Board marks: ○ not started · ● in progress · ◐ in review · ✓ approved or published.</text>')
    write("task-steps.svg", frame(W, H, "\n".join(b),
        "The steps every PMM OS task runs",
        "1. Your answers: the owner agent asks up to 5 questions. 2. Draft: Claude writes from your sources; every claim sourced or an assumption. 3. Your review, after the Independent Reviewer. "
        "4. Governance Check: claims, sources, approvals, brand rules. 5. Approved by you or a named approver. 6. Published by the Publisher after your yes. Deferred and skipped sit off the main line."))


def video_flow():
    W, H = 1440, 520
    b = [f'<ellipse cx="1300" cy="30" rx="380" ry="200" fill="url(#glowViolet)"/>',
         f'<text x="48" y="58" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{MUTED}">VIDEO CAMPAIGN AGENT · STAGE 06</text>',
         f'<text x="48" y="92" font-family="{SANS}" font-size="28" font-weight="700" fill="{PAPER}">From the messaging house <tspan fill="url(#brand)">to scripts and cut-downs.</tspan></text>']
    steps = [("Video Campaign Brief", "The goal, the audience, the one message from the messaging house, the offer, the CTA, where each video runs, KPIs. Budget TBD until you give it.", BLUE),
             ("Video Reel Concept", "Two or three concept routes, each with its hook, big idea, visual style and tone, and why it fits the positioning. You pick one.", VIOLET),
             ("Video Reel Script", "A timed script: the hook in the first 3 seconds, the beats, voice-over, on-screen text, shots, music notes, the end card. 15, 30 and 60 second versions.", PINK),
             ("Storyboard & Cut-Down Plan", "Scene by scene, then every cut-down: 16:9 and 9:16, lengths, captions and safe zones for each channel.", TEAL)]
    x0, gap = 48, 22
    w = (W - 2 * x0 - 3 * gap) / 4
    y, h = 132, 250
    for i, (t, sub, col) in enumerate(steps):
        x = x0 + i * (w + gap)
        b.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="16" fill="{PANEL}" stroke="{LINE}"/>')
        b.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="4" rx="2" fill="{col}"/>')
        b.append(f'<circle cx="{x+36:.1f}" cy="{y+44}" r="20" fill="{col}" fill-opacity="0.16" stroke="{col}"/>')
        b.append(f'<text x="{x+36:.1f}" y="{y+50}" text-anchor="middle" font-family="{SANS}" font-size="17" font-weight="700" fill="{col}">{i+1}</text>')
        b.append(f'<text x="{x+20:.1f}" y="{y+96}" font-family="{SANS}" font-size="19" font-weight="700" fill="{PAPER}">{esc(t)}</text>')
        for k, ln in enumerate(wrap(sub, 36)[:5]):
            b.append(f'<text x="{x+20:.1f}" y="{y+128+k*20}" font-family="{SANS}" font-size="13.5" fill="{MUTED}">{esc(ln)}</text>')
        if i < 3:
            b.append(f'<path d="M{x+w+4:.1f} {y+h/2-6} L{x+w+gap-4:.1f} {y+h/2} L{x+w+4:.1f} {y+h/2+6}" fill="none" stroke="{VIOLET}" stroke-width="2" stroke-linejoin="round"/>')
    cy = y + h + 34
    chip(b, 48, cy, "Each one: your answers, draft, your review, Governance Check, approved", BLUE, dash=False)
    chip(b, 48, cy + 46, "Optional: a video tool connector (Adobe, Canva, YouTube, Vimeo) if you have one. Without it you get the documents", AMBER)
    chip(b, 900, cy, "Results tracked by the Campaign Tracker, from real data only", TEAL, dash=False)
    write("video-campaign-flow.svg", frame(W, H, "\n".join(b),
        "The Video Campaign Agent's four deliverables",
        "1. Video Campaign Brief. 2. Video Reel Concept: two or three routes, the PMM picks one. 3. Video Reel Script: timed, in 15, 30 and 60 second versions. "
        "4. Storyboard and Cut-Down Plan: scenes and every platform version. Each runs the five task steps. A video tool connector is optional; the Campaign Tracker tracks results from real data."))


hero(); lifecycle(); how(); loop(); layers(); capabilities(); user_workflow(); task_steps(); video_flow(); icon()
print("ok")
