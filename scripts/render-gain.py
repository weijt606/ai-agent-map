#!/usr/bin/env python3
"""Render this week's top-10 star gains as horizontal bars.

Reads the latest window in scripts/history.json and the category of each repo in
scripts/catalog.json, and writes assets/heat-gain-en.svg + assets/heat-gain-zh.svg.
The heat table gives the reasons; this shows the size of the gaps, which a
column of numbers hides. Same constants as render-composition.py. Pure stdlib,
idempotent for the same history file.

Usage:
    python3 scripts/render-gain.py            # both languages
    python3 scripts/render-gain.py --lang en
"""
import argparse
import json
import os
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ASSETS = os.path.join(ROOT, "assets")

INK = "#0b0b0b"
INK_SOFT = "#52514e"
GRID = "#e1e0d9"
SURFACE = "#fcfcfb"
BORDER = "rgba(11,11,11,0.10)"
CAT_COLORS = {"agent": "#2a78d6", "infra": "#898781", "skill": "#eda100"}

TEXT = {
    "en": {"title": "Stars gained this week — top 10",
           "subtitle": "Window {start} → {end} · bar = stars gained · right column = total stars",
           "total": "total"},
    "zh": {"title": "本周涨了多少 star——Top 10",
           "subtitle": "窗口 {start} → {end} · 条长 = 本周新增 star · 右列 = star 总量",
           "total": "总量"},
}

WIDTH, TOP, ROW, BAR = 920, 66, 29, 16
X0, X1, X_TOTAL = 206, 790, 894


def render(lang):
    t = TEXT[lang]
    with open(os.path.join(HERE, "history.json"), encoding="utf-8") as fh:
        latest = json.load(fh)["windows"][-1]
    with open(os.path.join(HERE, "catalog.json"), encoding="utf-8") as fh:
        catalog = json.load(fh)
    rows = latest["entries"]
    missing = [e["slug"] for e in rows if e["slug"] not in catalog]
    if missing:
        raise SystemExit(f"missing from catalog.json: {', '.join(missing)}")
    height = TOP + ROW * len(rows) + 18
    scale = (X1 - X0 - 60) / max(e["gain"] for e in rows)
    p = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" '
        f'viewBox="0 0 {WIDTH} {height}" font-family="system-ui, -apple-system, sans-serif">',
        f'<rect width="{WIDTH}" height="{height}" rx="10" fill="{SURFACE}" stroke="{BORDER}"/>',
        f'<text x="26" y="28" font-size="16" font-weight="700" fill="{INK}">{escape(t["title"])}</text>',
        f'<text x="26" y="47" font-size="12" fill="{INK_SOFT}">'
        f'{escape(t["subtitle"].format(start=latest["window_start"], end=latest["window_end"]))}</text>',
        f'<text x="{X_TOTAL}" y="60" font-size="12" fill="{INK_SOFT}" text-anchor="end">{t["total"]}</text>',
    ]
    lx = 700
    for cat, color in CAT_COLORS.items():
        p.append(f'<rect x="{lx}" y="18" width="12" height="12" rx="2" fill="{color}"/>'
                 f'<text x="{lx + 17}" y="28.5" font-size="12.5" fill="{INK}">{cat}</text>')
        lx += 66
    p.append(f'<line x1="{X0}" y1="{TOP}" x2="{X0}" y2="{TOP + ROW * len(rows)}" stroke="{GRID}"/>')
    for i, e in enumerate(rows):
        meta = catalog[e["slug"]]
        y = TOP + ROW * i + (ROW - BAR) / 2
        w = max(4, e["gain"] * scale)
        base = y + BAR / 2 + 4.5
        color = CAT_COLORS.get(meta.get("category"), CAT_COLORS["agent"])
        name = meta["display"] if lang == "en" else meta.get("display_zh", meta["display"])
        p.append(f'<text x="26" y="{base}" font-size="12.5" fill="{INK_SOFT}">{e["rank"]}</text>')
        size = min(13, round(150 / (0.57 * len(name)), 1))   # shrink long names clear of the rank
        p.append(f'<text x="{X0 - 10}" y="{base}" font-size="{size}" font-weight="600" fill="{INK}" '
                 f'text-anchor="end">{escape(name)}</text>')
        p.append(f'<path d="M{X0} {y}h{w - 4:.1f}q4 0 4 4v{BAR - 8}q0 4 -4 4h-{w - 4:.1f}z" fill="{color}"/>')
        p.append(f'<text x="{X0 + w + 8:.1f}" y="{base}" font-size="13" font-weight="600" fill="{INK}">'
                 f'+{e["gain"]:,}</text>')
        p.append(f'<text x="{X_TOTAL}" y="{base}" font-size="12.5" fill="{INK_SOFT}" text-anchor="end">'
                 f'{e["stars"] / 1000:.1f}k</text>')
    p.append("</svg>")
    return "\n".join(p) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", choices=["en", "zh"], help="render one language only")
    args = ap.parse_args()
    for lang in ([args.lang] if args.lang else ["en", "zh"]):
        out = os.path.join(ASSETS, f"heat-gain-{lang}.svg")
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(render(lang))
        print(f"wrote {os.path.relpath(out, ROOT)}")


if __name__ == "__main__":
    main()
