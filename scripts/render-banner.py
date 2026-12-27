#!/usr/bin/env python3
"""Render the home-page banner: the map drawn as a transit diagram.

You board at "you are here"; each of the five lines is one decision group from
render-route-map.py, each station is a route, and the number inside a station is
how many profiles that route has. The departure board shows the top three star
gains of the latest window in history.json. Nothing on the banner is typed in by
hand except the short station names in STATIONS, so rerunning it after a refresh
is all the upkeep it needs. Writes assets/banner-en.svg + assets/banner-zh.svg.

Trains move with SMIL and are hidden under prefers-reduced-motion. Pure stdlib;
same input gives the same bytes.

Usage:
    python3 scripts/render-banner.py            # both languages
    python3 scripts/render-banner.py --lang en
"""
import argparse
import importlib.util
import json
import os
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ASSETS = os.path.join(ROOT, "assets")

W, H = 1280, 568
INK = "#0b0b0b"
INK_SOFT = "#52514e"
SURFACE = "#fcfcfb"
BORDER = "rgba(11,11,11,0.10)"
WATER = "#e3eef8"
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
        "tag": ["Find the AI agent that fits,", "not just the one that trends."],
        "stats": "{p} profiles · {r} routes · {g} decisions",
        "key": "Number in a station = profiles",
        "here": "You are here",
        "board": "Top star gains this week",
        "date": "Updated {date}",
    },
    "zh": {
        "tag": ["找到适合你的 AI agent，", "而不只是最热的那个。"],
        "stats": "{p} 个项目 · {r} 条路线 · {g} 类决策",
        "key": "站内数字 = 收录项目数",
        "here": "你在这里",
        "board": "本周涨星最快",
        "date": "更新于 {date}",
    },
}

HUB = (452, 284)
LINE_Y = [72, 178, 284, 390, 496]
FIRST_X, STEP = 610, 145
LINE_W = 12
BOARD_BOX = (996, 372, 252, 164)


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
    return latest["date"], [(catalog[e["slug"]]["display"], e["gain"]) for e in latest["entries"][:3]]


def text(x, y, s, size, fill=INK, weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}"{extra}>{escape(s)}</text>')


def line_path(i, end_x):
    """Hub -> 45 degree run -> horizontal, with rounded corners."""
    hx, hy = HUB
    y = LINE_Y[i]
    if y == hy:
        return f"M{hx} {hy}H{end_x}"
    s = 1 if y > hy else -1
    rise = abs(y - hy)
    # outer lines leave the hub vertically first so the 45 degree runs stay parallel
    lead = max(0, rise - 80)
    run = rise - lead
    x2 = hx + run
    r = 16
    p = f"M{hx} {hy}"
    if lead:
        p += f"V{hy + s * (lead - r)}Q{hx} {hy + s * lead} {hx + 0.7 * r:.1f} {hy + s * (lead + 0.7 * r):.1f}"
    p += f"L{x2 - 0.7 * r:.1f} {y - s * 0.7 * r:.1f}Q{x2} {y} {x2 + r} {y}H{end_x}"
    return p


def render(lang):
    t = TEXT[lang]
    li = 0 if lang == "en" else 1
    groups = load_groups()
    if len(groups) != len(LINE_Y):
        raise SystemExit(f"{len(groups)} decision groups but {len(LINE_Y)} lines: update LINE_Y")
    date, top = load_heat()
    total_p = sum(r[3] for g in groups for r in g[3])
    total_r = sum(len(g[3]) for g in groups)

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        f'role="img" font-family="{FONTS}">',
        "<title>AI Agent Map</title>",
        "<style>@media (prefers-reduced-motion:reduce){.train{display:none}}</style>",
        f'<clipPath id="c"><rect width="{W}" height="{H}" rx="14"/></clipPath>',
        f'<rect width="{W}" height="{H}" rx="14" fill="{SURFACE}"/>',
        # the river every transit diagram has
        f'<path clip-path="url(#c)" d="M-20 528H330L560 340H880L1010 236H1300" fill="none" stroke="{WATER}" '
        f'stroke-width="46" stroke-linejoin="round"/>',
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="{BORDER}"/>',
    ]

    # masthead
    parts.append(text(44, 116, "AI Agent", 74, weight=800, extra=' letter-spacing="-2.5"'))
    parts.append(text(44, 190, "Map", 74, weight=800, extra=' letter-spacing="-2.5"'))
    for k, s in enumerate(t["tag"]):
        parts.append(text(46, 234 + 28 * k, s, 21, INK_SOFT))
    parts.append(text(46, 366, t["stats"].format(p=total_p, r=total_r, g=len(groups)), 18, weight=700))
    parts.append(text(46, 394, t["key"], 16, INK_SOFT))
    parts.append(text(46, 534, t["date"].format(date=date), 16, INK_SOFT))

    # lines first, then trains, then stations on top
    tracks, trains, stops = [], [], []
    for i, (label_en, label_zh, color, routes) in enumerate(groups):
        y = LINE_Y[i]
        end = FIRST_X + STEP * (len(routes) - 1)
        d = line_path(i, end)
        tracks.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{LINE_W}" stroke-linecap="round"/>')
        dur = 7 + 2.5 * len(routes)
        trains.append(
            f'<g class="train"><rect x="-15" y="-5" width="30" height="10" rx="4" fill="#fff" stroke="{INK}" '
            f'stroke-width="2"/><animateMotion dur="{dur}s" begin="{-1.7 * i:.1f}s" repeatCount="indefinite" '
            f'rotate="auto" calcMode="linear" keyPoints="0;1;1;0;0" keyTimes="0;0.46;0.5;0.96;1" path="{d}"/></g>')
        stops.append(text(FIRST_X - 20, y + 40, label_en if li == 0 else label_zh, 17, INK_SOFT, 600))
        for k, (name_en, _zh, _shown, n) in enumerate(routes):
            if name_en not in STATIONS:
                raise SystemExit(f"route {name_en!r} has no short name in STATIONS")
            x = FIRST_X + STEP * k
            stops.append(f'<circle cx="{x}" cy="{y}" r="17" fill="#fff" stroke="{INK}" stroke-width="4"/>')
            stops.append(text(x, y + 6, str(n), 16, weight=700, anchor="middle"))
            stops.append(text(x, y - 26, STATIONS[name_en][li], 17, weight=700, anchor="middle"))
    parts += tracks + trains + stops

    hx, hy = HUB
    parts.append(f'<circle cx="{hx}" cy="{hy}" r="22" fill="{INK}"/><circle cx="{hx}" cy="{hy}" r="9" fill="#fff"/>')
    parts.append(text(hx - 34, hy + 6, t["here"], 17, weight=700, anchor="end"))

    # departure board
    bx, by, bw, bh = BOARD_BOX
    parts.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="10" fill="{BOARD}"/>')
    parts.append(text(bx + 18, by + 30, t["board"], 16, "#c9ccd3", 600))
    for k, (name, gain) in enumerate(top):
        ry = by + 66 + 36 * k
        parts.append(f'<line x1="{bx + 18}" x2="{bx + bw - 18}" y1="{ry - 24}" y2="{ry - 24}" stroke="#343841"/>')
        parts.append(text(bx + 18, ry, name, 17, "#ffffff", 600))
        parts.append(text(bx + bw - 18, ry, f"+{gain:,}", 17, AMBER, 700, "end"))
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
