#!/usr/bin/env python3
"""Render the home-page banner: the map drawn as a transit diagram.

The title is the central interchange. Five lines radiate from it, one per
decision group in render-route-map.py; each station is a route, the number
inside is how many profiles it has, and the names beside it are the first two
projects listed for that route. The departure board shows the top three star
gains of the latest window in history.json. Only the short station names and
the geometry (STATIONS, LINES) live here, so rerunning it after a refresh is
all the upkeep it needs. Writes assets/banner-en.svg + assets/banner-zh.svg.

Trains move with SMIL and are hidden under prefers-reduced-motion. Pure stdlib;
same input gives the same bytes.

Usage:
    python3 scripts/render-banner.py            # both languages
    python3 scripts/render-banner.py --lang en
"""
import argparse
import importlib.util
import json
import math
import os
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ASSETS = os.path.join(ROOT, "assets")

W, H = 1280, 668
INK = "#0b0b0b"
INK_SOFT = "#4a4946"
SURFACE = "#fcfcfb"
BORDER = "rgba(11,11,11,0.10)"
ZONES = ["#f3f5f7", "#e9edf1"]
BOARD = "#16181d"
AMBER = "#ffc53d"
FONTS = "system-ui, -apple-system, 'Segoe UI', 'PingFang SC', 'Microsoft YaHei', 'Noto Sans CJK SC', sans-serif"

# Short station names, keyed by the route's English name in render-route-map.py.
STATIONS = {
    "Direct execution": ("Direct execution", "直接执行"),
    "Editor-centric AI workflow": ("Editor-centric", "编辑器中心"),
    "Review-first automation": ("Review-first", "评审优先"),
    "Workflow / orchestration layer": ("Orchestration", "工作流编排"),
    "Managed background path": ("Managed", "管理式后台"),
    "Agent harness framework": ("Harness", "Harness 框架"),
    "Self-hosted / local runtime": ("Self-hosted", "自托管"),
    "General-purpose autonomous agent": ("Autonomous", "通用自主"),
    "Build-your-own system": ("Frameworks", "自建框架"),
    "Runtime and tools": ("Runtime & tools", "运行时与工具"),
    "Observability and evals": ("Observability", "观测与评估"),
    "Browser agent": ("Browser", "浏览器"),
    "Frontier agentic model": ("Frontier models", "前沿模型"),
    "Open-weights agentic model": ("Open weights", "开放权重"),
    "Agentic skills framework": ("Skills", "Skills 框架"),
    "Consumer personal agent": ("Personal agents", "个人 agent"),
}

TEXT = {
    "en": {
        "tag": "Start here. Pick the one that fits.",
        "stats": "{p} profiles · {r} routes · {g} decisions",
        "key": "Number in a station = profiles",
        "board": "Top star gains this week",
        "date": "Updated {date}",
    },
    "zh": {
        "tag": "从这里出发，找到适合你的那个",
        "stats": "{p} 个项目 · {r} 条路线 · {g} 类决策",
        "key": "站内数字 = 收录项目数",
        "board": "本周涨星最快",
        "date": "更新于 {date}",
    },
}

LINE_W = 12
HUB_BOX = (456, 262, 368, 136)
BOARD_BOX = (972, 200, 268, 166)

# One entry per decision group, in GROUPS order. path: corner points from the
# hub outward. stops: (x, y, label side), nearest the hub first. name: where the
# decision is written (x, y, anchor).
LINES = [
    {"path": [(590, 330), (590, 244), (470, 124), (64, 124), (64, 336)],
     "stops": [(462, 124, "up"), (308, 124, "up"), (154, 124, "up"), (64, 226, "right"), (64, 336, "right")],
     "name": (462, 162, "end")},
    {"path": [(690, 330), (690, 244), (810, 124), (1126, 124)],
     "stops": [(818, 124, "up"), (972, 124, "up"), (1126, 124, "up")],
     "name": (818, 162, "start")},
    {"path": [(690, 330), (690, 416), (810, 536), (1216, 536), (1216, 430)],
     "stops": [(818, 536, "down"), (972, 536, "down"), (1126, 536, "down"), (1216, 430, "left")],
     "name": (818, 508, "start")},
    {"path": [(590, 330), (590, 416), (470, 536), (154, 536)],
     "stops": [(462, 536, "down"), (308, 536, "down"), (154, 536, "down")],
     "name": (462, 508, "end")},
    {"path": [(640, 330), (640, 536)],
     "stops": [(640, 536, "down")],
     "name": (640, 641, "middle")},
]


def load_groups():
    spec = importlib.util.spec_from_file_location("route_map", os.path.join(HERE, "render-route-map.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.GROUPS


def load_heat():
    with open(os.path.join(HERE, "history.json"), encoding="utf-8") as fh:
        latest = json.load(fh)["windows"][-1]
    with open(os.path.join(HERE, "catalog.json"), encoding="utf-8") as fh:
        catalog = json.load(fh)
    missing = [e["slug"] for e in latest["entries"] if e["slug"] not in catalog]
    if missing:
        raise SystemExit(f"missing from catalog.json: {', '.join(missing)}")
    return latest["date"], [(catalog[e["slug"]]["display"], e["gain"]) for e in latest["entries"][:3]]


def text(x, y, s, size, fill=INK, weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}"{extra}>{escape(s)}</text>')


def darker(color, f=0.74):
    """Line color stepped down so it reads as text on the light surface."""
    return "#" + "".join(f"{int(int(color[k:k + 2], 16) * f):02x}" for k in (1, 3, 5))


def line_path(points, r=18):
    """Polyline through the corner points with each corner rounded."""
    d = f"M{points[0][0]} {points[0][1]}"
    for (ax, ay), (bx, by), (cx, cy) in zip(points, points[1:], points[2:]):
        la, lc = math.hypot(ax - bx, ay - by), math.hypot(cx - bx, cy - by)
        d += (f"L{bx + (ax - bx) * r / la:.1f} {by + (ay - by) * r / la:.1f}"
              f"Q{bx} {by} {bx + (cx - bx) * r / lc:.1f} {by + (cy - by) * r / lc:.1f}")
    return d + f"L{points[-1][0]} {points[-1][1]}"


def station(x, y, side, n, name, projects):
    """Station roundel, its name and up to two sample projects."""
    lines = [(name, 17, INK, 700)] + [(q, 15, INK_SOFT, 400) for q in projects]
    lead = 19
    if side == "up":
        tx, ty, anchor = x, y - 30 - lead * (len(lines) - 1), "middle"
    elif side == "down":
        tx, ty, anchor = x, y + 42, "middle"
    else:
        tx, anchor = (x + 30, "start") if side == "right" else (x - 30, "end")
        ty = y + 6 - lead * (len(lines) - 1) / 2
    out = [f'<circle cx="{x}" cy="{y}" r="17" fill="#fff" stroke="{INK}" stroke-width="4"/>',
           text(x, y + 6, str(n), 16, weight=700, anchor="middle")]
    for k, (s, size, fill, weight) in enumerate(lines):
        out.append(text(tx, f"{ty + lead * k:g}", s, size, fill, weight, anchor))
    return out


def render(lang):
    t = TEXT[lang]
    li = 0 if lang == "en" else 1
    groups = load_groups()
    if len(groups) != len(LINES):
        raise SystemExit(f"{len(groups)} decision groups but {len(LINES)} lines: update LINES")
    date, top = load_heat()
    total_p = sum(r[3] for g in groups for r in g[3])
    total_r = sum(len(g[3]) for g in groups)

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        f'role="img" font-family="{FONTS}">',
        "<title>AI Agent Map</title>",
        "<style>@media (prefers-reduced-motion:reduce){.train{display:none}}</style>",
        f'<rect width="{W}" height="{H}" rx="14" fill="{SURFACE}"/>',
    ]
    for k, fill in enumerate(ZONES):        # fare zones around the interchange
        dx, dy = (200, 90) if k == 0 else (350, 170)
        parts.append(f'<rect x="{dx}" y="{dy}" width="{W - 2 * dx}" height="{H - 2 * dy}" rx="90" fill="{fill}"/>')
    parts.append(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="{BORDER}"/>')

    tracks, trains, stops = [], [], []
    for i, ((label_en, label_zh, color, routes), spec) in enumerate(zip(groups, LINES)):
        if len(routes) != len(spec["stops"]):
            raise SystemExit(f"{label_en!r} has {len(routes)} routes but {len(spec['stops'])} stops: update LINES")
        d = line_path(spec["path"])
        tracks.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{LINE_W}" stroke-linecap="round"/>')
        dur = 8 + 3 * len(routes)
        trains.append(
            f'<g class="train"><rect x="-15" y="-5" width="30" height="10" rx="4" fill="#fff" stroke="{INK}" '
            f'stroke-width="2"/><animateMotion dur="{dur}s" begin="-{3 + 1.7 * i:.1f}s" repeatCount="indefinite" '
            f'rotate="auto" calcMode="linear" keyPoints="0;1;1;0;0" keyTimes="0;0.46;0.5;0.96;1" path="{d}"/></g>')
        nx, ny, anchor = spec["name"]
        stops.append(text(nx, ny, label_zh if li else label_en, 18, darker(color), 700, anchor))
        for (name_en, _zh, shown, n), (x, y, side) in zip(routes, spec["stops"]):
            if name_en not in STATIONS:
                raise SystemExit(f"route {name_en!r} has no short name in STATIONS")
            stops += station(x, y, side, n, STATIONS[name_en][li], shown[:2])
    parts += tracks + trains + stops

    # central interchange
    hx, hy, hw, hh = HUB_BOX
    parts.append(f'<rect x="{hx}" y="{hy}" width="{hw}" height="{hh}" rx="26" fill="{INK}" stroke="#fff" stroke-width="6"/>')
    parts.append(text(W // 2, hy + 72, "AI Agent Map", 54, "#ffffff", 800, "middle", ' letter-spacing="-1.5"'))
    parts.append(text(W // 2, hy + 107, t["tag"], 18, "#d5d7dc", 500, "middle"))

    parts.append(text(46, 418, t["stats"].format(p=total_p, r=total_r, g=len(groups)), 18, weight=700))
    parts.append(text(46, 444, t["key"], 15, INK_SOFT))
    parts.append(text(46, 467, t["date"].format(date=date), 15, INK_SOFT))

    # departure board
    bx, by, bw, bh = BOARD_BOX
    parts.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="10" fill="{BOARD}"/>')
    parts.append(text(bx + 18, by + 30, t["board"], 16, "#c9ccd3", 600))
    for k, (name, gain) in enumerate(top):
        ry = by + 67 + 36 * k
        size = min(16, round(158 / (0.56 * len(name)), 1))   # shrink long names clear of the gain
        parts.append(f'<line x1="{bx + 18}" x2="{bx + bw - 18}" y1="{ry - 24}" y2="{ry - 24}" stroke="#343841"/>')
        parts.append(text(bx + 18, ry, name, size, "#ffffff", 600))
        parts.append(text(bx + bw - 18, ry, f"+{gain:,}", 16, AMBER, 700, "end"))
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", choices=["en", "zh"], help="render one language only")
    args = ap.parse_args()
    os.makedirs(ASSETS, exist_ok=True)
    for lang in ([args.lang] if args.lang else ["en", "zh"]):
        out = os.path.join(ASSETS, f"banner-{lang}.svg")
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(render(lang))
        print(f"wrote {os.path.relpath(out, ROOT)}")


if __name__ == "__main__":
    main()
