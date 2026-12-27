#!/usr/bin/env python3
"""Render the weekly heat-ranking bump chart as committed SVG assets.

Reads scripts/history.json (the `windows` list) and scripts/catalog.json
(display names) and writes assets/heat-trend-en.svg + assets/heat-trend-zh.svg.
Pure stdlib; the SVGs are self-contained (own light background) so they stay
readable on GitHub in both light and dark mode.

Usage:
    python3 scripts/render-trend.py          # both languages, last 12 windows
    python3 scripts/render-trend.py --all    # render every window
    python3 scripts/render-trend.py --lang en

Colors follow the entity, never the rank: the slug->color map below is fixed
so a re-render never repaints a project. Eight CVD-validated categorical hues
go to the headline projects; every other entrant is gray. There is no legend:
projects on the latest board are named at the right edge, and projects that
left are named at the last point they reached.
"""
import argparse
import json
import os
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
HISTORY = os.path.join(HERE, "history.json")
CATALOG = os.path.join(HERE, "catalog.json")
ASSETS = os.path.join(ROOT, "assets")

MAX_WINDOWS_DEFAULT = 12  # more columns than this shrink the text below reading size on GitHub

# Fixed entity colors (validated: scripts/validate_palette.js, light surface).
COLORS = {
    "mattpocock/skills": "#2a78d6",
    "addyosmani/agent-skills": "#1baf7a",
    "obra/superpowers": "#eda100",
    "nousresearch/hermes-agent": "#008300",
    "anthropics/skills": "#4a3aa7",
    # 2026-12-27: these three hues moved from CodeGraph, Pi and Codex, which had
    # left the board, to the projects now holding its top half.
    "stablyai/orca": "#e34948",
    "pingdotgg/t3code": "#e87ba4",
    "deepseek-ai/deepseek-harness": "#eb6834",
}
GRAYS = ["#898781", "#b8b6ae"]

INK = "#0b0b0b"
INK_SOFT = "#52514e"
GRID = "#e1e0d9"
SURFACE = "#fcfcfb"
BORDER = "rgba(11,11,11,0.10)"

TEXT = {
    "en": {
        "title": "Weekly heat top 10, last {n} windows — ranked by star gain",
        "subtitle": "Last updated {date} · window {start} → {end}",
        "subtitle_nowin": "Last updated {date}",
        "footnote": "Gray = other projects. A label on the chart marks where a project last held a seat; a gap means it was off the board.",
    },
    "zh": {
        "title": "每周热度 Top 10，最近 {n} 个窗口——按 star 增量排名",
        "subtitle": "最后更新 {date} · 窗口 {start} → {end}",
        "subtitle_nowin": "最后更新 {date}",
        "footnote": "灰色 = 其他项目。图中标注的名字是该项目最后一次在榜的位置；折线中断表示该期未上榜。",
    },
}

WIDTH = 920
MARGIN_LEFT = 44
MARGIN_RIGHT = 176
TOP = 62
ROW_H = 38
MIN_COL_STEP = 60
MAX_RANK = 10


def display_name(catalog, slug, lang):
    meta = catalog.get(slug, {})
    name = meta.get("display", slug)
    if lang == "zh":
        name = meta.get("display_zh", name)
    return name


def color_for(slug, gray_index):
    if slug in COLORS:
        return COLORS[slug], False
    return GRAYS[gray_index % len(GRAYS)], True


def build_svg(windows, catalog, lang):
    t = TEXT[lang]
    n = len(windows)
    step = max(MIN_COL_STEP, (WIDTH - MARGIN_LEFT - MARGIN_RIGHT) / max(1, n - 1))
    plot_w = (n - 1) * step if n > 1 else step
    width = round(MARGIN_LEFT + plot_w + MARGIN_RIGHT)
    plot_h = MAX_RANK * ROW_H

    def x(i):
        return round(MARGIN_LEFT + i * step, 1)

    def y(rank):
        return TOP + (rank - 0.5) * ROW_H

    # Presence map: slug -> {window index: rank}
    presence = {}
    for i, w in enumerate(windows):
        for e in w["entries"]:
            presence.setdefault(e["slug"], {})[i] = e["rank"]

    # Stable order: first appearance, then slug — keeps gray alternation and
    # legend order identical across re-renders.
    order = sorted(presence, key=lambda s: (min(presence[s]), s))
    gray_slugs = [s for s in order if s not in COLORS]
    gray_idx = {s: i for i, s in enumerate(gray_slugs)}

    parts = []
    parts.append(f'<text x="{MARGIN_LEFT}" y="26" font-size="16" font-weight="700" fill="{INK}">{escape(t["title"].format(n=n))}</text>')
    last = windows[-1]
    if last.get("window_start") and last.get("window_end"):
        subtitle = t["subtitle"].format(date=last["date"], start=last["window_start"], end=last["window_end"])
    else:
        subtitle = t["subtitle_nowin"].format(date=last["date"])
    parts.append(f'<text x="{MARGIN_LEFT}" y="45" font-size="13" fill="{INK_SOFT}">{escape(subtitle)}</text>')

    # Grid: one recessive horizontal line per rank + rank labels.
    for r in range(1, MAX_RANK + 1):
        yy = y(r)
        parts.append(f'<line x1="{MARGIN_LEFT}" y1="{yy:.1f}" x2="{MARGIN_LEFT + plot_w}" y2="{yy:.1f}" stroke="{GRID}" stroke-width="1"/>')
        parts.append(f'<text x="{MARGIN_LEFT - 12}" y="{yy + 4.5:.1f}" font-size="13" fill="{INK_SOFT}" text-anchor="end">#{r}</text>')

    axis_y = TOP + plot_h + 22
    for i, w in enumerate(windows):
        parts.append(f'<text x="{x(i)}" y="{axis_y}" font-size="13" fill="{INK_SOFT}" text-anchor="middle">{w["date"][5:]}</text>')

    # Series: split each project's on-board windows into consecutive runs.
    # Gray first, so the headline lines sit on top.
    departed = []
    for slug in sorted(order, key=lambda s: s in COLORS):
        pts = presence[slug]
        color, _is_gray = color_for(slug, gray_idx.get(slug, 0))
        runs, run = [], []
        for i in range(n):
            if i in pts:
                run.append(i)
            elif run:
                runs.append(run)
                run = []
        if run:
            runs.append(run)
        for run in runs:
            if len(run) > 1:
                coords = " ".join(f"{x(i)},{y(pts[i]):.1f}" for i in run)
                parts.append(f'<polyline points="{coords}" fill="none" stroke="{color}" stroke-width="{2 if _is_gray else 3}" stroke-linecap="round" stroke-linejoin="round"/>')
            for i in run:
                parts.append(f'<circle cx="{x(i)}" cy="{y(pts[i]):.1f}" r="5.5" fill="{color}" stroke="{SURFACE}" stroke-width="2"/>')

        if max(pts) != n - 1:
            departed.append((slug, max(pts), pts[max(pts)]))

    placed = []                             # (left, right, y) of labels already drawn
    for slug, i, rank in sorted(departed, key=lambda d: d[1:]):
        name = display_name(catalog, slug, lang)
        half = len(name) * 3.1 + 4
        cx = max(x(i), MARGIN_LEFT - 6 + half)
        for ty in (y(rank) - 10, y(rank) + 19):     # above the point, or below if taken
            if not any(cx - half < b and cx + half > a and abs(ty - py) < 12 for a, b, py in placed):
                break
        placed.append((cx - half, cx + half, ty))
        parts.append(f'<text x="{cx:.1f}" y="{ty:.1f}" font-size="11.5" fill="{INK_SOFT}" stroke="{SURFACE}" '
                     f'stroke-width="3.5" stroke-linejoin="round" paint-order="stroke" text-anchor="middle">'
                     f'{escape(name)}</text>')

    # Right edge: direct labels for everything on the latest board.
    for e in last["entries"]:
        color, _ = color_for(e["slug"], gray_idx.get(e["slug"], 0))
        name = display_name(catalog, e["slug"], lang)
        parts.append(f'<text x="{MARGIN_LEFT + plot_w + 14:.1f}" y="{y(e["rank"]) + 4.5:.1f}" font-size="13.5" font-weight="600" fill="{INK}">{escape(name)}</text>')

    footnote_y = axis_y + 32
    parts.append(f'<text x="{MARGIN_LEFT}" y="{footnote_y}" font-size="12" fill="{INK_SOFT}">{escape(t["footnote"])}</text>')

    height = footnote_y + 18
    head = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" font-family="system-ui, -apple-system, sans-serif">'
        f'<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" fill="{SURFACE}" stroke="{BORDER}" rx="6"/>'
    )
    return head + "".join(parts) + "</svg>"


def render(lang):
    """The committed default: the last MAX_WINDOWS_DEFAULT windows."""
    with open(HISTORY, encoding="utf-8") as fh:
        windows = json.load(fh)["windows"]
    with open(CATALOG, encoding="utf-8") as fh:
        catalog = json.load(fh)
    return build_svg(windows[-MAX_WINDOWS_DEFAULT:], catalog, lang) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", choices=["en", "zh"], help="render one language only")
    ap.add_argument("--all", action="store_true", help="render every window, not just the last %d" % MAX_WINDOWS_DEFAULT)
    args = ap.parse_args()

    with open(HISTORY, encoding="utf-8") as fh:
        windows = json.load(fh)["windows"]
    with open(CATALOG, encoding="utf-8") as fh:
        catalog = json.load(fh)
    if not windows:
        raise SystemExit("history.json has no windows")
    if not args.all:
        windows = windows[-MAX_WINDOWS_DEFAULT:]

    for lang in [args.lang] if args.lang else ["en", "zh"]:
        out = os.path.join(ASSETS, f"heat-trend-{lang}.svg")
        svg = build_svg(windows, catalog, lang)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(svg + "\n")
        print(f"wrote {os.path.relpath(out, ROOT)} ({len(windows)} windows)")


if __name__ == "__main__":
    main()
