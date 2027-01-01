#!/usr/bin/env python3
"""Render the coding-agent decision chart as committed SVG assets.

The three-step path in use-cases/coding-automation.md, read left to right: each
answer spans the rows it leaves open, and the last column names where to start.
ROWS is the single source; the picks repeat that page's Quick Start table, so
change both together. Every pick must have a profile in agents/ and zh/agents/
and be linked from Quick Start, or the script stops. Pure stdlib.

Usage:
    python3 scripts/render-decision.py            # both languages
    python3 scripts/render-decision.py --lang en
"""
import argparse
import os
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ASSETS = os.path.join(ROOT, "assets")

INK = "#0b0b0b"
INK_SOFT = "#52514e"
SURFACE = "#fcfcfb"
BORDER = "rgba(11,11,11,0.10)"
# decision-group colors from render-route-map.py, with a pale tint of each
BLUE, ORANGE, GREEN = ("#2a78d6", "#e9f1fb"), ("#eb6834", "#fdeee8"), ("#1baf7a", "#e6f6ef")

TEXT = {
    "en": {"title": "Which coding agent should I start with?",
           "subtitle": "Three questions, left to right. Each answer narrows the rows that remain.",
           "heads": ["1  Use or build?", "2  Where does it run?", "3  How do you work?", "Start with"]},
    "zh": {"title": "我该从哪个编码 agent 开始？",
           "subtitle": "从左到右三个问题，每个答案都会缩小右边剩下的范围。",
           "heads": ["1  直接用还是自己搭？", "2  在哪里运行？", "3  你想怎么工作？", "先看这些"]},
}

# Cells: (first column, columns spanned, first row, rows spanned, color, en, zh)
CELLS = [
    (0, 1, 0, 6, BLUE, "Use an agent", "直接用 agent"),
    (0, 1, 6, 2, GREEN, "Build my own", "自己搭系统"),
    (1, 1, 0, 3, BLUE, "On my machine,|working with me", "在我的电脑上，|和我一起做"),
    (1, 1, 3, 2, BLUE, "In the vendor's|cloud", "在厂商的云端"),
    (1, 2, 5, 1, ORANGE, "In an open-source environment I host", "在我自己托管的开源环境里"),
    (1, 1, 6, 2, GREEN, "In my own stack", "在我自己的技术栈里"),
    (2, 1, 0, 1, BLUE, "In the terminal", "在终端里"),
    (2, 1, 1, 1, BLUE, "In the editor", "在编辑器里"),
    (2, 1, 2, 1, BLUE, "I approve before it lands", "我批准了才落地"),
    (2, 1, 3, 1, BLUE, "Hand off, check later", "交出去，回头验收"),
    (2, 1, 4, 1, BLUE, "Scheduled, in background", "定时、后台运行"),
    (2, 1, 6, 1, GREEN, "Get one working fast", "先快速搭起来"),
    (2, 1, 7, 1, GREEN, "Long-running, stateful", "长期运行、有状态"),
]
# one per row: (display name, or "en|zh" where it differs, profile file)
PICKS = [
    [("Claude Code", "claude-code"), ("OpenCode", "opencode")],
    [("Grok Build (ex-Cursor)|Grok Build (原 Cursor)", "cursor"), ("Devin Desktop", "windsurf")],
    [("Cline", "cline"), ("CoStrict (teams)|CoStrict（团队）", "costrict")],
    [("Codex", "codex"), ("Devin", "devin")],
    [("Claude Managed Agents", "claude-managed-agents")],
    [("OpenHands", "openhands"), ("Hermes Agent", "hermes-agent")],
    [("LangChain", "langchain")],
    [("LangGraph", "langgraph")],
]

WIDTH = 920
COL_X = [26, 180, 372, 584]
COL_END = 894
GAP = 4
TOP = 92
ROW = 46


def check_picks():
    for pre in ("", "zh/"):
        with open(os.path.join(ROOT, pre, "use-cases", "coding-automation.md"), encoding="utf-8") as fh:
            # the home pages promise every pick is linked in this section
            head = "先看结论" if pre else "Quick Start"
            guide = next((x for x in fh.read().split("\n## ") if x.startswith(head + "\n")), "")
        for _name, slug in (p for row in PICKS for p in row):
            if not os.path.exists(os.path.join(ROOT, pre, "agents", slug + ".md")):
                raise SystemExit(f"decision chart pick has no profile: {pre}agents/{slug}.md")
            if f"agents/{slug}.md" not in guide:
                raise SystemExit(f"decision chart pick {slug} is not in the Quick Start table of {pre}use-cases/coding-automation.md")


def render(lang):
    check_picks()
    t = TEXT[lang]
    edges = COL_X + [COL_END + GAP]
    height = TOP + ROW * len(PICKS) + 20
    p = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" '
        f'viewBox="0 0 {WIDTH} {height}" font-family="system-ui, -apple-system, sans-serif">',
        f'<rect width="{WIDTH}" height="{height}" rx="10" fill="{SURFACE}" stroke="{BORDER}"/>',
        f'<text x="26" y="28" font-size="17" font-weight="700" fill="{INK}">{escape(t["title"])}</text>',
        f'<text x="26" y="48" font-size="13" fill="{INK_SOFT}">{escape(t["subtitle"])}</text>',
    ]
    for x, head in zip(COL_X, t["heads"]):
        p.append(f'<text x="{x}" y="{TOP - 11}" font-size="13" font-weight="700" fill="{INK_SOFT}" '
                 f'xml:space="preserve">{escape(head)}</text>')
    for col, cspan, row, rspan, (line, tint), en, zh in CELLS:
        x, y = COL_X[col], TOP + row * ROW
        w, h = edges[col + cspan] - x - GAP, rspan * ROW - GAP
        lines = (en if lang == "en" else zh).split("|")
        p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{tint}"/>'
                 f'<rect x="{x}" y="{y}" width="4" height="{h}" rx="2" fill="{line}"/>')
        ty = y + h / 2 + 5 - 9.5 * (len(lines) - 1)
        for k, s in enumerate(lines):
            p.append(f'<text x="{x + 16}" y="{ty + 19 * k:g}" font-size="14.5" fill="{INK}">{escape(s)}</text>')
    for row, picks in enumerate(PICKS):
        x, y = COL_X[3], TOP + row * ROW
        p.append(f'<rect x="{x + .5}" y="{y + .5}" width="{COL_END - x - 1}" height="{ROW - GAP - 1}" rx="4" '
                 f'fill="#ffffff" stroke="rgba(11,11,11,0.22)"/>')
        p.append(f'<text x="{x + 16}" y="{y + (ROW - GAP) / 2 + 5:g}" font-size="15" font-weight="700" '
                 f'fill="{INK}">{escape("  ·  ".join(n.split("|")[0 if lang == "en" else -1] for n, _ in picks))}</text>')
    p.append("</svg>")
    return "\n".join(p) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", choices=["en", "zh"], help="render one language only")
    args = ap.parse_args()
    for lang in ([args.lang] if args.lang else ["en", "zh"]):
        out = os.path.join(ASSETS, f"decision-{lang}.svg")
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(render(lang))
        print(f"wrote {os.path.relpath(out, ROOT)}")


if __name__ == "__main__":
    main()
