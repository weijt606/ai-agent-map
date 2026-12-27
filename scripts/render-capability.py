#!/usr/bin/env python3
"""Render the capability matrix as a heatmap of core strengths per group.

Parses capabilities/matrix.md (the EN page is the source for both languages) and
counts, for each group and dimension, how many projects are marked ● (core
strength). Cells print the count itself, because a share of a one-project group
means little. Writes assets/capability-heatmap-en.svg + -zh.svg. Pure stdlib.

A new "## " group with a scored table needs a label in GROUPS below; the script
stops if one is missing.

Usage:
    python3 scripts/render-capability.py            # both languages
    python3 scripts/render-capability.py --lang en
"""
import argparse
import os
import re
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ASSETS = os.path.join(ROOT, "assets")
MATRIX = os.path.join(ROOT, "capabilities", "matrix.md")

INK = "#0b0b0b"
INK_SOFT = "#52514e"
SURFACE = "#fcfcfb"
BORDER = "rgba(11,11,11,0.10)"
ZERO = "#f1f0ec"
RAMP = ["#cce3fd", "#9dc8f7", "#6aabf1", "#2370cd", "#1757ac"]  # one hue, light -> dark

GROUPS = {
    "Direct-Execution Agents (Terminal & Desktop)": ("Direct execution", "直接执行"),
    "Own-The-Loop Harness Frameworks": ("Harness frameworks", "Harness 框架"),
    "Editor-Centric & Review-First": ("Editor & review-first", "编辑器 & 评审优先"),
    "Managed & Cloud Delegation": ("Managed & cloud", "托管 & 云端"),
    "Orchestration Layers On Top": ("Orchestration layers", "编排层"),
    "Build-Your-Own Frameworks": ("Build-your-own", "自建框架"),
    "Runtime, Gateways & Context Infrastructure": ("Runtime & context", "运行时 & 上下文"),
    "Self-Hosted, Multi-Channel & Autonomous": ("Self-hosted & autonomous", "自托管 & 自主"),
    "Browser Agents": ("Browser", "浏览器"),
}
DIMS = {
    "Tool": ("Tool use", "工具调用"), "Exec": ("Code exec", "代码执行"), "Mem": ("Memory", "记忆"),
    "Orch": ("Orchestr.", "编排"), "Multi": ("Multi-agent", "多 agent"), "Appr": ("Approval", "人工审批"),
    "Sched": ("Scheduling", "调度"), "Surf": ("Surfaces", "交互面"), "Deploy": ("Deploy ctrl", "部署控制"),
}
TEXT = {
    "en": {"title": "Where each kind of agent is strong",
           "subtitle": "Number = projects scored ● (core strength) · darker = larger share of the group · {n} projects scored",
           "size": "projects", "all": "All scored",
           "legend": "share of group", },
    "zh": {"title": "每一类 agent 强在哪里",
           "subtitle": "数字 = 该项打 ●（核心强项）的项目数 · 颜色越深 = 占该组比例越高 · 共 {n} 个打分项目",
           "size": "项目数", "all": "全部打分项目",
           "legend": "占该组比例"},
}


def parse():
    """[(group heading, [column], [[mark]])] in page order."""
    out, heading, cols, rows = [], None, None, []

    def flush():
        if cols and rows:
            out.append((heading, cols, rows))

    with open(MATRIX, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("## "):
                flush()
                heading, cols, rows = line[3:].strip(), None, []
            elif line.startswith("| Project | Tool"):
                cols = [c.strip() for c in line.strip().strip("|").split("|")][1:]
            elif cols and line.startswith("| ["):
                cells = [c.strip() for c in line.strip().strip("|").split("|")][1:]
                marks = [re.search("[●◐○—]", c) for c in cells]
                if len(cells) != len(cols) or not all(marks):
                    raise SystemExit(f"cannot read matrix row: {line[:80]}")
                rows.append([m.group(0) for m in marks])
    flush()
    return out


def render(lang):
    t, li = TEXT[lang], 0 if lang == "en" else 1
    groups = parse()
    if not groups:
        raise SystemExit("no scored tables found in capabilities/matrix.md: did the header row change?")
    cols = groups[0][1]
    data = []
    for heading, c, rows in groups:
        if heading not in GROUPS or c != cols:
            raise SystemExit(f"matrix group {heading!r}: add a label to GROUPS, or fix its columns")
        data.append((GROUPS[heading][li], len(rows), [sum(r[k] == "●" for r in rows) for k in range(len(cols))]))
    total = sum(n for _, n, _ in data)
    data.append((t["all"], total, [sum(d[2][k] for d in data) for k in range(len(cols))]))

    width, x0, top, cw, ch, gap = 920, 252, 92, 71, 32, 2
    height = top + (ch + gap) * len(data) + 10 + 44
    p = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" font-family="system-ui, -apple-system, sans-serif">',
        f'<rect width="{width}" height="{height}" rx="10" fill="{SURFACE}" stroke="{BORDER}"/>',
        f'<text x="26" y="28" font-size="16" font-weight="700" fill="{INK}">{escape(t["title"])}</text>',
        f'<text x="26" y="47" font-size="12" fill="{INK_SOFT}">{escape(t["subtitle"].format(n=total))}</text>',
        f'<text x="{x0 - 14}" y="{top - 9}" font-size="12" fill="{INK_SOFT}" text-anchor="end">{t["size"]}</text>',
    ]
    for k, c in enumerate(cols):
        p.append(f'<text x="{x0 + k * cw + (cw - gap) / 2}" y="{top - 9}" font-size="12" font-weight="600" '
                 f'fill="{INK}" text-anchor="middle">{escape(DIMS[c][li])}</text>')
    for i, (name, n, counts) in enumerate(data):
        last = i == len(data) - 1
        y = top + i * (ch + gap) + (10 if last else 0)
        p.append(f'<text x="26" y="{y + 21}" font-size="13" font-weight="{700 if last else 600}" fill="{INK}">'
                 f'{escape(name)}</text>')
        p.append(f'<text x="{x0 - 14}" y="{y + 21}" font-size="13" fill="{INK_SOFT}" text-anchor="end">{n}</text>')
        for k, v in enumerate(counts):
            # buckets: 1-20%, 21-40%, ... 81-100%; integer math keeps the edges exact
            b = -(-v * 5 // n) - 1
            fill, ink = (RAMP[b], "#ffffff" if b >= 3 else INK) if v else (ZERO, INK_SOFT)
            p.append(f'<rect x="{x0 + k * cw}" y="{y}" width="{cw - gap}" height="{ch}" rx="3" fill="{fill}"/>'
                     f'<text x="{x0 + k * cw + (cw - gap) / 2}" y="{y + 21}" font-size="13" font-weight="600" '
                     f'fill="{ink}" text-anchor="middle">{v}</text>')
    ly = height - 28
    p.append(f'<text x="{x0}" y="{ly + 11}" font-size="12" fill="{INK_SOFT}">{t["legend"]}</text>')
    lx = x0 + 100
    for color, lab in zip([ZERO] + RAMP, ["0", "1–20%", "21–40%", "41–60%", "61–80%", "81–100%"]):
        p.append(f'<rect x="{lx}" y="{ly}" width="14" height="14" rx="2" fill="{color}"/>'
                 f'<text x="{lx + 19}" y="{ly + 11}" font-size="12" fill="{INK_SOFT}">{lab}</text>')
        lx += 48 if lab == "0" else 84
    p.append("</svg>")
    return "\n".join(p) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", choices=["en", "zh"], help="render one language only")
    args = ap.parse_args()
    for lang in ([args.lang] if args.lang else ["en", "zh"]):
        out = os.path.join(ASSETS, f"capability-heatmap-{lang}.svg")
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(render(lang))
        print(f"wrote {os.path.relpath(out, ROOT)}")


if __name__ == "__main__":
    main()
