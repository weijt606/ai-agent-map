# Weekly update playbook (every Wednesday)

This is the standing instruction set for the automated weekly refresh of
ai-agent-map. The scheduled agent (and any human doing the update by hand)
follows these steps in order. **The hard rule: nothing is pushed unless the full
validation check passes.**

## Scope of a weekly update

Three things change every week, not just the rank:

1. **Rank** — refresh the 7-day gain heat ranking in all four index files.
2. **热点 / hot topics** — update the narrative bullets and "Market events" to
   reflect what actually drove the window (breakouts, rebrands, cool-downs).
3. **新的收录 / new inclusions** — scan GitHub for newly-trending agent repos.
   Add a profile if a project clears the in-scope bar; otherwise add it to the
   watchlist bullet and note it for next week.

Plus one **conditional** pass: the selection surfaces (capability matrix,
benchmarks & billing, memory approaches) are refreshed only when the window's
changes actually touch them — see step 5.

## Steps

1. **Fetch the data.**
   ```
   export GITHUB_TOKEN=$(gh auth token)   # required in practice: 42+ tracked repos vs 60 req/hr unauthenticated
   scripts/weekly-update.sh check
   ```
   This prints each tracked repo with its current stars, the previous snapshot
   value, and the 7-day gain. The snapshot window is the previous `snapshot.json`
   `updated` date → today.

   It also records the fetch in `scripts/.fetch-cache.json` (gitignored), which
   `publish` reuses in step 6 instead of hitting the API again. That is what
   keeps the stamped snapshot identical to the numbers you are about to write
   into the heat tables — **do the editing between `check` and `publish` on the
   same day** and there is nothing to reconcile afterwards.

   **Check elapsed time, not just dates.** Compare this `check`'s `fetched_at` with the previous one (the previous publish commit is the upper bound). Two windows that both read "7 days" have run 7.45 and 6.24 days apart. If the two differ by more than about 5%, compare on gain ÷ elapsed days and say so in the notes.

2. **Refresh the rank** in all four heat tables. Keep them in lockstep:
   - `README.md` — "Recent Heat Ranking"
   - `zh/README.md` — "近期热度排名"
   - `agents/README.md` — "Recent Heat Snapshot"
   - `zh/agents/README.md` — "近期热门快照"

   Rules: top 10 by gain; rank-change arrows (↑/↓/new) vs last week; stars
   rounded to 0.1k; update the `Last updated` date and `Snapshot window` line in
   every table to the same date. Update the "continuing to grow" / off-table
   bullet and the OpenClaw line.

   The rankings/ boards, the history file, the trend charts, and the top-10
   composition charts are regenerated automatically by `publish` — do **not**
   hand-edit anything between `<!-- auto:... -->` markers in rankings/ files or
   the SVGs in assets/. Do give the editorial prose in rankings/ (the trend
   read-out, section intros) a quick look in case the story has moved on.

3. **Update hot topics.** Rewrite the narrative bullets under each table and add
   a dated "Market events" entry for anything structural (a breakout, a rebrand,
   an acquisition, a wave re-broadening/cooling). EN and zh must say the same
   thing.

4. **Scan for new inclusions.** Search for recently-created trending repos, e.g.:
   ```
   curl -s "https://api.github.com/search/repositories?q=coding+agent+cli+created:>YYYY-MM-DD&sort=stars&order=desc&per_page=8"
   ```
   (also try `ai+agent+terminal`, `claude+skills`). For any genuinely new
   in-scope agent surface, write a bilingual profile (`agents/<name>.md` +
   `zh/agents/<name>.md`), add its slug to `scripts/tracked-repos.txt`, and wire
   it into the route/coverage tables per the file checklist in project memory.
   If nothing clears the bar, add the best candidates to the watchlist bullet and
   record them for next week.

   **Pending pickups:** a profile may already exist in `catalog.json` with
   `"tracked": false` (profiled, but not yet polled for stars). Flip it to
   tracked by removing that field and adding its slug to `tracked-repos.txt` —
   `publish` then stamps it into the snapshot, so `render-rankings.py` picks it
   up in the same run. Slugs added here after the step-1 `check` are simply
   absent from the fetch cache, so `publish` fetches those individually and
   reuses the rest; no full re-fetch is triggered.
   Note that `tracked: false` alone does **not** mean pending — most entries
   carrying it (`oh-my-codex`, `oh-my-claudecode`, `ai-edge-gallery`,
   `mercury-agent`, `ml-intern`, and two out-of-scope ones) are permanent
   history-only records that are deliberately never polled. A pending pickup is
   only ever a profile written during the *previous* refresh, so carry it
   forward by naming it here when you write it. **Rewrite this line every
   refresh** — it went stale for two months once (it named `vercel/eve`, long
   since flipped). **As of 2027-01-01: one pending pickup**, `rocketride-org/rocketride-server`; `openai/openai-agents-python`, `google/adk-python`, `mastra-ai/mastra` and `yetone/alma` joined on this fetch and post their first gain next window (alma was fetched about 11 hours after the rest). `letta-ai/letta` is still tracked although its last push was 2026-10-18 and work has moved to `letta-ai/letta-code`; switching would break the star trend. `FlowiseAI/Flowise` is archived but still tracked. No tracked repo moved this week; the last move, on 2026-12-16, was `Egonex-AI/Understand-Anything` → `KnowifyLab/Understand-Anything` (key migrated in tracked-repos.txt, catalog.json, snapshot.json, history.json raw and the fetch cache; found by comparing `full_name` in `.fetch-cache.json` and `snapshot.json`). **Elapsed time:** take both fetch times in UTC. The 2026-12-03 edition mixed Beijing and Central European local times and wrote 7.71 days for an 8.00-day window. When a repo does move,
   migrate tracked-repos.txt, catalog.json, snapshot.json and history.json raw
   together so the gain history stays continuous.

   **Every slug added to `tracked-repos.txt` needs a matching entry in
   `scripts/catalog.json`** (display name, category agent/infra/skill, vertical,
   infra group, profile path, scope) — `render-rankings.py` fails hard on a
   tracked repo with no metadata.

5. **Sync the selection surfaces (conditional — skip when nothing applies).**
   These pages are hand-maintained; they only change when the window produced a
   matching event:
   - **New in-scope profile** → add a scored row to `capabilities/matrix.md` ×2
     in its route group (●/◐/○/— per the legend), and mention it in the group's
     "Standouts" line if it changes the story.
   - **New profile with memory as a headline feature** → wire it into the right
     section of `comparisons/memory-approaches.md` ×2.
   - **Model-layer event** (new model/tier, new benchmark number recorded in
     market-events) → refresh the affected rows in
     `comparisons/benchmarks-and-billing.md` ×2.
   - **Every refresh: `scripts/skills.json`** → update `stars` and `updated` (date
     of the last commit on the default branch, not `pushed_at`, which also counts
     other branches), recheck the licence, and set `checked`. Reread a README when
     a project changed hands, went quiet or was renamed. Check the vendor pages
     behind `use-cases/marketing-and-growth.md` ×2 at least once a month and then
     change its "checked on" date.
   - **Route or profile-count change** (new profile, new/renamed route) → update
     the data block in `scripts/render-route-map.py` (names, "+N" counts — they
     must keep summing to the home page's profile total). `publish` regenerates
     the route map and the banner from it; a new route also needs a short station
     name in `STATIONS` and a stop in `LINES` in `scripts/render-banner.py`.
   - **A pick in the coding guide's Quick Start changed** → update `PICKS` in
     `scripts/render-decision.py` and rerun it. `publish` does not redraw it.
   - **Matrix marks changed** → `publish` redraws the capability heatmap. If
     the human-approval count changes, update the "N of N scored projects" sentence above it in
     both home pages; validation fails until it matches.
   - Keep the rule from the profiles: only numbers already established
     elsewhere in the map (vendor profiles, market-events) go into
     benchmarks-and-billing — never invent a figure during a routine refresh.
   - **This map does not list or compare prices.** No price figures, price
     columns or cost rankings on any page, including market events and the
     changelog. Billing mode (open source, subscription, metered) is fine.

6. **Publish (gated).**
   ```
   scripts/weekly-update.sh publish "Refresh weekly heat ranking (YYYY-MM-DD): <headline>"
   ```
   This stamps the snapshot (+ appends the full fetch to `history.json` raw),
   records the README heat table as the week's history window, regenerates the
   rankings/ tables and both trend SVGs, then runs `scripts/validate.py`. If
   validation fails, nothing is committed or pushed — the regenerated files stay
   in the working tree; fix the errors and re-run. Every generation step is
   idempotent for the same date.

   The stamp **reuses the step-1 `check` fetch** rather than calling the API
   again, so the snapshot, the rankings/ boards and your heat tables all carry
   the same numbers. Watch the one status line it prints on stderr:
   - `reusing the check fetch from …` — expected; nothing to reconcile.
   - `WARNING: no same-day check cache found` — you are on a different day from
     your `check` run (or the cache was deleted). It fetches fresh, which means
     the stamped values can drift from your hand-written tables. Either re-run
     `check` and redo the tables, or reconcile the four heat tables against
     `snapshot.json` afterwards and re-run the generators.

   Add `--refetch` as a third argument to deliberately force a fresh fetch:
   ```
   scripts/weekly-update.sh publish "<msg>" --refetch
   ```

## Sources, quotations and licences (every time)

Applies to news, market events, profiles, comparisons and guides, and to
projects suggested through an issue. Check each point before publishing.

- **Source.** Every claim links to its source, the official one where it exists.
  Name the original author; if the link is a repost, name that platform too. No rumours.
- **Own words.** Summarize. Do not republish or translate whole articles without
  written permission, and do not follow the original sentence by sentence.
- **Quotations.** Only when the exact words matter: short, in the original
  language, in quotation marks, with the source. Mark a translation as ours. If
  the project publishes its own version in that language, use that text instead,
  and say so if it is abridged. When a report relays what someone said
  elsewhere, say that it is relayed and do not put our translation in quotation marks.
- **Outlet terms.** Read a publication's own reprint rules before citing it for
  the first time. If a site refuses automated access, do not work around it:
  open it by hand or use another source.
- **Licence.** Read the LICENSE file itself. In new and edited profiles, name the
  licence in the "Open source" row (the "Licence" row on model pages), link to
  it, and say which parts are not open.
- **Third-party material.** No vendor logos, screenshots or media images unless
  their licence or written permission clearly allows it. Copied code or text
  keeps its copyright and licence notice, with the source named.
- **Objections.** If a rights claim looks valid, take the content down first,
  then check. Otherwise check, then correct or remove what is justified. Date
  the correction and do not repeat personal data in it. Leave legal letters and
  requests to publish a reply to the maintainer.

## What validation checks (`scripts/validate.py`)

- Internal markdown links resolve to real files.
- Bilingual parity: every EN doc under agents/ comparisons/ use-cases/ rankings/
  has a zh mirror and vice versa.
- All dated files (four heat tables + six rankings docs) share one
  `Last updated` date.
- Every ranked table block is consecutive #1..#N; the four heat tables must
  open with exactly #1..#10.
- `history.json` cross-check: the latest window matches the README heat table
  row for row (slug / stars / gain), window dates strictly increase, every slug
  has a catalog.json entry, and both trend SVGs carry the latest window date.
- All seven chart families in assets/ match what their scripts would render now.
- Route counts in `render-route-map.py` equal the profiles linked in the home
  pages' route tables; EN and zh capability matrices carry the same marks.
- Every profile that calls its project open source names the licence, in both
  languages.
- No leftover TODO/FIXME/PLACEHOLDER markers (warning only).

## Commit message convention

`Refresh weekly heat ranking (YYYY-MM-DD): <one-line headline>` — matching the
existing git history. Do **not** add a Claude co-author trailer.
