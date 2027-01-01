#!/usr/bin/env python3
"""Full repository integrity check — the gate that must pass before any push.

Checks, in order:
  1. Internal markdown links resolve to a real file (relative links only;
     http(s)/anchors/mailto are skipped).
  2. Bilingual parity: every EN doc under agents/, comparisons/, use-cases/,
     rankings/ has a matching mirror under zh/<same path>, and vice versa.
  3. All dated files (four heat READMEs + six rankings docs) agree on one
     "Last updated" date.
  4. Ranked tables are well-formed: consecutive rank rows form a block, and
     every block must run #1..#N with no gaps or duplicates. The four heat
     READMEs must additionally open with an exactly-#1..#10 block.
  5b. Drift: the README heat table's gains match the fetch publish actually
     stamped (history.json's newest `raw` entry). Catches heat tables written
     from one fetch while the snapshot/rankings/SVGs were stamped from another.
  5. scripts/history.json cross-check: the latest window matches the README
     heat table row for row (slug, stars to 0.1k tolerance, gain), window
     dates strictly increase, ranks run 1..depth, every slug has a
     scripts/catalog.json entry, and both trend SVGs carry the latest date.
  5c. Every core (●) memory mark in capabilities/matrix.md links to a complete
     evidence record that agrees with it, in both languages.
  5d. Every profile that calls its project open source names the licence, in
     both languages.
  6. No leftover TODO/PLACEHOLDER/FIXME markers in tracked markdown
     (warning only).

Exit code 0 = clean, 1 = at least one failure. Run from the repo root.
"""
import datetime
import importlib.util
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIRRORED_DIRS = ["agents", "comparisons", "use-cases", "rankings"]
HEAT_FILES = ["README.md", "zh/README.md", "agents/README.md", "zh/agents/README.md"]
RANKINGS_FILES = [
    "rankings/README.md", "rankings/agent-verticals.md", "rankings/skill-verticals.md",
    "zh/rankings/README.md", "zh/rankings/agent-verticals.md", "zh/rankings/skill-verticals.md",
]
TREND_SVGS = [
    "assets/heat-trend-en.svg", "assets/heat-trend-zh.svg",
    "assets/heat-composition-en.svg", "assets/heat-composition-zh.svg",
]
HISTORY = os.path.join(ROOT, "scripts", "history.json")
CATALOG = os.path.join(ROOT, "scripts", "catalog.json")

errors = []
warnings = []


def md_files(base):
    for dirpath, _dirs, files in os.walk(base):
        if "/.git" in dirpath:
            continue
        for f in files:
            if f.endswith(".md"):
                yield os.path.join(dirpath, f)


LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def check_links():
    for path in md_files(ROOT):
        rel = os.path.relpath(path, ROOT)
        if rel.startswith(".git"):
            continue
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        for target in LINK_RE.findall(text):
            target = target.strip()
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            target = target.split("#", 1)[0].strip()
            if not target:
                continue
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            resolved = os.path.normpath(os.path.join(os.path.dirname(path), target))
            if not os.path.exists(resolved):
                errors.append(f"[link] {rel}: broken link -> {target}")


def check_parity():
    for d in MIRRORED_DIRS:
        en_dir = os.path.join(ROOT, d)
        zh_dir = os.path.join(ROOT, "zh", d)
        if not os.path.isdir(en_dir):
            continue
        en = {os.path.relpath(p, en_dir) for p in md_files(en_dir)}
        zh = {os.path.relpath(p, zh_dir) for p in md_files(zh_dir)} if os.path.isdir(zh_dir) else set()
        for missing in sorted(en - zh):
            errors.append(f"[parity] zh/{d}/{missing} missing (EN exists)")
        for extra in sorted(zh - en):
            errors.append(f"[parity] {d}/{extra} missing (zh exists)")


DATE_RE = re.compile(r"(?:Last updated|最后更新)[:：*]*\s*(\d{4}-\d{2}-\d{2})")
RANK_RE = re.compile(r"^\|\s*#(\d+)")


def rank_blocks(lines):
    """Group adjacent ranked table rows into blocks; any other line breaks a block."""
    block = []
    for ln in lines:
        m = RANK_RE.match(ln)
        if m:
            block.append(int(m.group(1)))
        elif block:
            yield block
            block = []
    if block:
        yield block


def check_heat():
    dates = {}
    for rel in HEAT_FILES + RANKINGS_FILES:
        path = os.path.join(ROOT, rel)
        if not os.path.exists(path):
            errors.append(f"[heat] missing file {rel}")
            continue
        with open(path, encoding="utf-8") as fh:
            lines = fh.readlines()
        m = DATE_RE.search("".join(lines))
        if not m:
            errors.append(f"[heat] {rel}: no 'Last updated' date found")
        else:
            dates[rel] = m.group(1)
        blocks = list(rank_blocks(lines))
        for i, b in enumerate(blocks, 1):
            if b != list(range(1, len(b) + 1)):
                errors.append(f"[rank] {rel}: table {i} is not consecutive #1..#N: {b}")
        if rel in HEAT_FILES and (not blocks or len(blocks[0]) != 10):
            got = len(blocks[0]) if blocks else 0
            errors.append(f"[heat] {rel}: first heat table must have exactly ranks #1..#10, got {got} rows")
    if len(set(dates.values())) > 1:
        errors.append(f"[heat] 'Last updated' dates disagree across files: {dates}")
    return next(iter(dates.values()), None)


SLUG_RE = re.compile(r"https://github\.com/([\w.-]+/[\w.-]+)")
STARS_K_RE = re.compile(r"^([\d.]+)k$")
GAIN_CELL_RE = re.compile(r"^~?\+([\d,]+)$")


def readme_top10():
    """Parse the first ranked block of README.md into (slug, stars, gain) rows."""
    rows = []
    with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as fh:
        in_block = False
        for line in fh:
            if not RANK_RE.match(line):
                if in_block:
                    break
                continue
            in_block = True
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 4:
                errors.append(f"[history] malformed README heat row: {line.strip()[:60]}")
                return []
            sm = SLUG_RE.search(cells[1])
            st = STARS_K_RE.match(cells[2])
            gm = GAIN_CELL_RE.match(cells[3].replace("&nbsp;", ""))
            if not (sm and st and gm):
                errors.append(f"[history] unparseable README heat row: {line.strip()[:60]}")
                return []
            rows.append((sm.group(1).lower(), int(round(float(st.group(1)) * 1000)),
                         int(gm.group(1).replace(",", ""))))
    return rows


def check_snapshot_drift(heat_date):
    """Catch heat tables written from a different fetch than the stamped one.

    `history.json`'s newest `raw` entry is the fetch that publish stamped into
    snapshot.json, so it is the authority. The README table is hand-written from
    the earlier `check` run. Those are normally the same fetch (publish reuses
    the cached one), but --refetch, a publish on a later day, or a deleted cache
    reintroduce two independent fetches — and then the tables, the rankings/
    boards and the SVGs silently disagree by a few stars.

    The existing history cross-check cannot see this: its window is copied from
    the README, so it agrees with the README by construction.
    """
    try:
        with open(HISTORY, encoding="utf-8") as fh:
            hist = json.load(fh)
    except (OSError, json.JSONDecodeError):
        return  # already reported by check_history
    raw = hist.get("raw") or []
    if not raw:
        return
    latest_raw = raw[-1]
    # Only meaningful once publish has stamped today's fetch; mid-edit the raw
    # entry is still last week's and check_history already flags that state.
    if not heat_date or latest_raw.get("date") != heat_date:
        return
    stars = latest_raw.get("stars") or {}
    for slug, readme_stars, readme_gain in readme_top10():
        entry = stars.get(slug)
        if not entry:
            errors.append(f"[drift] {slug}: in README heat table but not in the "
                          f"{heat_date} fetch recorded in history.json raw")
            continue
        if entry.get("gain") != readme_gain:
            errors.append(
                f"[drift] {slug}: README gain +{readme_gain:,} != stamped fetch "
                f"+{entry['gain']:,} — the heat tables were written from a "
                f"different fetch than the one publish stamped")
        got = entry.get("stars")
        if isinstance(got, int) and abs(got - readme_stars) > 100:
            errors.append(
                f"[drift] {slug}: README stars ~{readme_stars:,} vs stamped "
                f"{got:,} (beyond 0.1k tolerance)")


def check_history(heat_date):
    try:
        with open(HISTORY, encoding="utf-8") as fh:
            hist = json.load(fh)
        with open(CATALOG, encoding="utf-8") as fh:
            catalog = json.load(fh)
    except (OSError, json.JSONDecodeError) as e:
        errors.append(f"[history] cannot read history/catalog: {e}")
        return

    windows = hist.get("windows", [])
    if not windows:
        errors.append("[history] history.json has no windows")
        return

    prev = None
    for w in windows:
        if prev is not None and w["date"] <= prev:
            errors.append(f"[history] window dates not strictly increasing at {w['date']}")
        prev = w["date"]
        ranks = [e["rank"] for e in w["entries"]]
        if ranks != list(range(1, w.get("depth", len(ranks)) + 1)):
            errors.append(f"[history] window {w['date']}: ranks are not 1..depth: {ranks}")
        for e in w["entries"]:
            if e["slug"] not in catalog:
                errors.append(f"[history] window {w['date']}: slug {e['slug']} missing from catalog.json")

    latest = windows[-1]
    if heat_date and latest["date"] != heat_date:
        errors.append(f"[history] latest window date {latest['date']} != heat 'Last updated' {heat_date}")

    rows = readme_top10()
    if rows:
        if len(rows) != len(latest["entries"]):
            errors.append(f"[history] README has {len(rows)} heat rows but latest window has {len(latest['entries'])}")
        for (slug, stars, gain), entry in zip(rows, latest["entries"]):
            if slug != entry["slug"]:
                errors.append(f"[history] rank #{entry['rank']}: README slug {slug} != history {entry['slug']}")
                continue
            if abs(entry["stars"] - stars) >= 100:
                errors.append(f"[history] {slug}: README stars ~{stars} vs history {entry['stars']} (beyond 0.1k tolerance)")
            if entry["gain"] != gain:
                errors.append(f"[history] {slug}: README gain {gain} != history {entry['gain']}")

    for rel in TREND_SVGS:
        path = os.path.join(ROOT, rel)
        if not os.path.exists(path):
            errors.append(f"[svg] missing {rel}")
            continue
        with open(path, encoding="utf-8") as fh:
            if latest["date"] not in fh.read():
                errors.append(f"[svg] {rel} is stale: does not mention latest window date {latest['date']} — rerun render-trend.py")


# (script, asset stem): rendered output is deterministic, so compare it whole
RENDERED = [
    ("render-trend.py", "heat-trend"), ("render-composition.py", "heat-composition"),
    ("render-gain.py", "heat-gain"), ("render-capability.py", "capability-heatmap"),
    ("render-route-map.py", "route-map"), ("render-banner.py", "banner"),
    ("render-decision.py", "decision"),
]


def check_rendered():
    for script, stem in RENDERED:
        path = os.path.join(ROOT, "scripts", script)
        spec = importlib.util.spec_from_file_location(stem.replace("-", "_"), path)
        mod = importlib.util.module_from_spec(spec)
        try:
            spec.loader.exec_module(mod)
            for lang in ("en", "zh"):
                rel = f"assets/{stem}-{lang}.svg"
                with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
                    if fh.read() != mod.render(lang, *(mod.load() if hasattr(mod, "load") else ())):
                        errors.append(f"[svg] {rel} is stale: rerun scripts/{script}")
            if stem == "capability-heatmap":
                check_approval_sentence(mod.parse())
            if stem == "route-map":
                check_route_counts(mod.GROUPS)
        except (Exception, SystemExit) as e:
            errors.append(f"[svg] {script} failed: {e}")


def check_approval_sentence(groups):
    """Both home pages say memory is the scarcest core strength and human approval the next, with counts."""
    rows = [r for _, _, group_rows in groups for r in group_rows]
    counts = {c: sum(r[k] == "●" for r in rows) for k, c in enumerate(groups[0][1])}
    n, appr, total = counts["Mem"], counts["Appr"], len(rows)
    if appr <= n or any(v <= appr for c, v in counts.items() if c not in ("Appr", "Mem")):
        errors.append(f"[capability] memory and human approval are no longer the two scarcest core strengths, in that order: {counts}")
    for rel, want in [("README.md", f"{n} of {total} scored projects, with **human approval** next at {appr}"),
                      ("zh/README.md", f"{total} 个打分项目里只有 {n} 个；其次是**人工审批**，{appr} 个")]:
        with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
            if not re.search(r"(?<!\d)" + re.escape(want), fh.read()):
                errors.append(f"[capability] {rel} should say '{want}' above the heatmap")


def check_route_counts(groups):
    """Route map and banner counts must equal the profiles linked in the home-page route tables."""
    for rel, name_at in [("README.md", 0), ("zh/README.md", None)]:
        with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
            table = re.search(r"route-map-\w+\.svg.*?\n(\|.*?)\n\n", fh.read(), re.S)
        rows = [r.split("|") for r in table.group(1).split("\n")[2:]] if table else []
        linked = {r[1].strip(): r[2].count("](agents/") for r in rows}
        want = {r[0]: r[3] for g in groups for r in g[3]}
        # zh route names are worded differently from the chart, so compare its counts as a set
        same = linked == want if name_at == 0 else sorted(linked.values()) == sorted(want.values())
        if not same:
            errors.append(f"[routes] {rel} route table does not match GROUPS in render-route-map.py: "
                          f"{sorted(linked.items())} vs {sorted(want.items())}")


def check_matrix_parity():
    """EN and zh capability matrices must carry the same marks, row for row."""
    def marks(rel):
        with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
            rows = [ln.strip().strip("|").split("|") for ln in fh if ln.startswith("| [")]
        return [(re.search(r"([\w.-]+\.md)", r[0]).group(1), "".join(re.findall("[●◐○—]", "".join(r[1:])))) for r in rows]
    en, zh = marks("capabilities/matrix.md"), marks("zh/capabilities/matrix.md")
    if en != zh:
        diff = [a[0] for a, b in zip(en, zh) if a != b] or ["row count"]
        errors.append(f"[capability] EN and zh matrices differ: {', '.join(diff[:5])}")


RECORD_FIELDS = [
    "claim", "score", "scope", "source", "version", "review_date", "evidence_type", "recheck_condition",
    "what_may_be_stored", "what_may_enter_active_context", "how_a_record_is_selected", "can_be_superseded_or_removed",
]
EVIDENCE_TYPES = {"documentation", "source", "demo", "benchmark"}


def heading_anchor(title):
    """The anchor GitHub gives a heading: lower case, punctuation dropped, spaces to hyphens."""
    title = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", title).strip().lower()
    return re.sub(r"[^\w\- ]", "", title).replace(" ", "-")


def check_memory_records():
    """Every core (●) memory mark links to a complete record, and every linked record agrees with its mark."""
    seen = {}
    for lang in ("", "zh/"):
        base = os.path.join(ROOT, lang, "capabilities")
        with open(os.path.join(base, "matrix.md"), encoding="utf-8") as fh:
            rows = [[c.strip() for c in ln.strip().strip("|").split("|")] for ln in fh if ln.startswith("| [")]
        linked = {}
        for row in rows:
            who = f"{lang}{re.search(r'([^/]+)[.]md', row[0]).group(1)}"
            mark = re.search("[●◐○—]", row[3]).group(0)
            link = re.search(r"\]\(([\w-]+\.md)#([^)]+)\)", row[3])
            if not link:
                if mark == "●":
                    errors.append(f"[record] {who}: memory is ● but the mark links to no evidence record")
                continue
            linked[link.group(1), link.group(2)] = who
            path = os.path.join(base, link.group(1))
            if not os.path.exists(path):
                continue  # check_links reports it
            with open(path, encoding="utf-8") as fh:
                sections = re.split(r"^## ", fh.read(), flags=re.M)[1:]
            body = next((s for s in sections if heading_anchor(s.split("\n", 1)[0]) == link.group(2)), None)
            if body is None:
                errors.append(f"[record] {who}: no heading for #{link.group(2)} in {link.group(1)}")
                continue
            rec = dict(re.findall(r"^\| `(\w+)` \| *(.*?) *\|$", body, re.M))
            for field in RECORD_FIELDS:
                if not rec.get(field):
                    errors.append(f"[record] {who}: `{field}` is missing or empty")
            kind = re.search(r"`(\w+)`", rec.get("evidence_type", ""))
            kind = kind.group(1) if kind else ""
            date = rec.get("review_date", "")
            if rec.get("score", " ")[:1] != mark:
                errors.append(f"[record] {who}: the record says {rec.get('score', '')[:1]!r}, the matrix {mark!r}")
            if kind not in EVIDENCE_TYPES:
                errors.append(f"[record] {who}: `evidence_type` must be one of {', '.join(sorted(EVIDENCE_TYPES))}")
            try:
                ok = len(date) == 10 and datetime.date.fromisoformat(date) <= datetime.date.today() + datetime.timedelta(days=1)
            except ValueError:
                ok = False
            if not ok:  # one day of slack, because CI runs on UTC
                errors.append(f"[record] {who}: `review_date` is not a past date: {date!r}")
            urls = re.findall(r"\((https?://[^)\s]+)\)", rec.get("source", ""))
            if not urls:
                errors.append(f"[record] {who}: `source` has no link")
            seen.setdefault(who.replace("zh/", ""), []).append((mark, kind, date, urls))
        records = os.path.join(base, "memory-records.md")
        if os.path.exists(records):
            with open(records, encoding="utf-8") as fh:
                text = fh.read()
                marks = dict(re.findall(r"^\| \[[^\]]+\]\(#([^)]+)\) \| ([●◐○—]) \|", text, re.M))
                scores = {heading_anchor(b.split("\n", 1)[0]): m.group(1) for b in re.split(r"^## ", text, flags=re.M)[1:]
                          for m in [re.search(r"^\| `score` \| ([●◐○—])", b, re.M)] if m}
                if marks != scores:
                    diff = sorted(k for k in marks.keys() | scores.keys() if marks.get(k) != scores.get(k))
                    errors.append(f"[record] {lang}capabilities/memory-records.md: overview table and records differ: {', '.join(diff)}")
                for body in re.split(r"^## ", text, flags=re.M)[1:]:
                    anchor = heading_anchor(body.split("\n", 1)[0])
                    if "| `claim` |" in body and ("memory-records.md", anchor) not in linked:
                        errors.append(f"[record] {lang}capabilities/memory-records.md: no matrix mark links to #{anchor}")
    for slug, both in seen.items():
        if len(both) != 2 or both[0] != both[1]:
            errors.append(f"[record] {slug}: EN and zh records differ in mark, evidence type, date or sources")


PLACEHOLDER_RE = re.compile(r"\b(TODO|FIXME|PLACEHOLDER|XXX|TBD)\b")


OPEN_ROW_RE = re.compile(r"^\|\s*(?:Open source|是否开源|开源)\s*\|\s*(.+?)\s*\|\s*$", re.M)
LICENCE_ROW_RE = re.compile(r"^\|[ \t]*(?:Licen[cs]e|许可证?)[ \t]*\|[ \t]*[^|\s]", re.M)
# Chinese text may touch the name, so \b does not work here. The second branch is for
# named licences such as "Sustainable Use License".
LICENCE_NAME_RE = re.compile(
    r"(?<![A-Za-z])(?:MIT|Apache|BSD|[AL]?GPL(?:v?\d)?|MPL|Mozilla Public|ISC|Polyform|Elastic|BUSL|EUPL|CC[- ]BY|CC0|Unlicense)(?![A-Za-z])"
    r"|[A-Z][\w.-]* (?:Source |Use |Community |Public )*Licen[cs]e\b")


def check_licence_named():
    """A bare "Yes" does not tell a reader what they may do with the code."""
    for base in ("agents", "zh/agents"):
        for path in md_files(os.path.join(ROOT, base)):
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
            row = OPEN_ROW_RE.search(text)
            if not row or LICENCE_NAME_RE.search(row.group(1)) or LICENCE_ROW_RE.search(text):
                continue
            # A plain "No" needs no licence; "No, except for ..." does.
            if re.match(r"(?:\*\*)?(?:No\b(?!,? (?:except|but))|否(?!，(?:但|除)))", row.group(1)):
                continue
            errors.append(f"[licence] {os.path.relpath(path, ROOT)}: says open source but names no licence")


def check_placeholders():
    for path in md_files(ROOT):
        rel = os.path.relpath(path, ROOT)
        with open(path, encoding="utf-8") as fh:
            for i, line in enumerate(fh, 1):
                if PLACEHOLDER_RE.search(line):
                    warnings.append(f"[placeholder] {rel}:{i}: {line.strip()[:80]}")


def main():
    check_links()
    check_parity()
    heat_date = check_heat()
    check_history(heat_date)
    check_snapshot_drift(heat_date)
    check_rendered()
    check_matrix_parity()
    check_memory_records()
    check_licence_named()
    check_placeholders()

    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"FAIL  {e}")

    if errors:
        print(f"\n✗ validation failed: {len(errors)} error(s), {len(warnings)} warning(s)")
        return 1
    print(f"\n✓ validation passed ({len(warnings)} warning(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
