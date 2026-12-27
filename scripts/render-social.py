#!/usr/bin/env python3
"""Render the social preview card (assets/social-preview.svg, 1280x640).

GitHub has one preview slot per repo, so one card carries both languages. It
shows only things that do not go stale (no counts, dates or project names); the
decision names and colors come from render-route-map.py. The weekly refresh does
not touch it. GitHub needs a PNG, uploaded by hand under Settings > General >
Social preview. To rebuild the PNG after a change:

    python3 scripts/render-social.py
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless \\
        --hide-scrollbars --window-size=1280,640 \\
        --screenshot=assets/social-preview.png "file://$PWD/assets/social-preview.svg"
"""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "assets", "social-preview.svg")

W, H = 1280, 640
# per decision group: corner points, station stops, label (x, y, anchor)
LINES = [
    ([(560, 320), (560, 240), (440, 120), (-20, 120)], [(400, 120), (240, 120), (80, 120)], (56, 176, "start")),
    ([(720, 320), (720, 240), (840, 120), (1300, 120)], [(880, 120), (1040, 120), (1200, 120)], (1224, 176, "end")),
    ([(720, 320), (720, 400), (840, 520), (1300, 520)], [(880, 520), (1040, 520), (1200, 520)], (1224, 448, "end")),
    ([(560, 320), (560, 400), (440, 520), (-20, 520)], [(400, 520), (240, 520), (80, 520)], (56, 448, "start")),
    ([(640, 320), (640, 660)], [(640, 500)], (670, 575, "start")),
]


def load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def render():
    banner = load("render-banner")
    text, ink = banner.text, banner.INK
    groups = banner.load_groups()
    if len(groups) != len(LINES):
        raise SystemExit("decision groups changed: update LINES")
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
         f'font-family="{banner.FONTS}">', f'<rect width="{W}" height="{H}" fill="{banner.SURFACE}"/>']
    for (_en, _zh, color, _r), (pts, _s, _l) in zip(groups, LINES):
        p.append(f'<path d="{banner.line_path(pts, 24)}" fill="none" stroke="{color}" stroke-width="20"/>')
    for (en, zh, color, _r), (_p, stops, (lx, ly, anchor)) in zip(groups, LINES):
        for x, y in stops:
            p.append(f'<circle cx="{x}" cy="{y}" r="20" fill="#fff" stroke="{ink}" stroke-width="6"/>')
        p.append(text(lx, ly, en, 27, banner.darker(color), 700, anchor))
        p.append(text(lx, ly + 32, zh, 23, banner.INK_SOFT, 500, anchor))
    p.append(f'<rect x="336" y="216" width="608" height="208" rx="36" fill="{ink}" stroke="#fff" stroke-width="10"/>')
    p.append(text(W // 2, 316, "AI Agent Map", 88, "#ffffff", 800, "middle", ' letter-spacing="-2.5"'))
    p.append(text(W // 2, 362, "Pick the AI agent that fits", 29, "#e4e6ea", 500, "middle"))
    p.append(text(W // 2, 398, "找到适合你的 AI agent", 25, "#c3c7ce", 500, "middle"))
    p.append("</svg>")
    return "\n".join(p) + "\n"


if __name__ == "__main__":
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(render())
    print("wrote assets/social-preview.svg")
