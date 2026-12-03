# gstack

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/gstack.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](gstack.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: gstack is a set of slash-command skills plus hooks that you install into Claude Code or Codex CLI to add review, QA, a destructive-command guard and a PR that records what was checked. It has no agent loop of its own. What sets it apart is that it publishes evals of its own skills against the same model running without them, and removes the skills that lose.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Garry Tan (the README: "President & CEO of Y Combinator, who uses it every day"); the LICENSE names Garry Tan as copyright holder |
| Route | Agentic skills framework: a skills and hooks layer that runs inside a host agent, aimed at the review → QA → ship end of the loop |
| Repository | [`garrytan/gstack`](https://github.com/garrytan/gstack): MIT, TypeScript, 143,358 stars as of 2026-12-03 (repo created 2026-03-11) |
| Open source | Yes (MIT). The README: "it is free and MIT-licensed" |
| Hosts | Two at the **full** tier, Claude Code (default) and OpenAI Codex CLI. **Experimental** tier: OpenCode, Cursor, Factory Droid, Kiro, GitHub Copilot CLI, Antigravity CLI, Gemini CLI, OpenClaw, Hermes. Slate and GBrain are instruction-only. It can also register with harnesses such as dots and QM. Muse Code and Grok Build read the Claude install |
| Default install | `./setup` links **Core-10** (`/office-hours`, `/autoplan`, `/plan-ceo-review`, `/plan-eng-review`, `/review`, `/qa`, `/gstack-ship`, `/careful`, `/freeze`, `/unfreeze`) plus `/gstack-upgrade`. The skills doc puts the other 52 in opt-in packs (`design`, `ios`, `browser`, `release`, `ops`, `dev-tools`, `gbrain`) |
| Models and billing | No account and no service of its own. Skills run on the host agent's model under your own subscription or keys, and the second-model review runs under "your own Codex or Claude Code login" |
| Default safety posture | Setup writes three hooks into `~/.claude/settings.json` without asking: the destructive-command guard (`PreToolUse` on Bash/PowerShell), skill contracts (`Stop`), and timeline cleanup (`Stop`). The guard blocks in Claude Code, and in Codex once you trust gstack's hooks. On the other hosts it is "advisory, not blocked". In headless runs its confirmation prompts become warnings, so only hard blocks still stop the agent |
| Data leaving the machine | Telemetry is opt-in and off by default; gstack asks once on first run. The update check is on by default. Outside reviews are also on by default: they send "the relevant code, diff or plan" to the other vendor (Codex under Claude Code, Claude Code under Codex) |
| Best for | Claude Code or Codex users who want a stronger review-and-ship step, with published evals behind the main skills, rather than a whole methodology |
| Main cost | It changes your global agent config, ships releases several times a week (four-part versions; v1.105.4.0, v1.106.1.0 and v1.106.5.0 landed between 2026-11-30 and 2026-12-02), and is fully supported only on macOS and Linux with Claude or OpenAI models |
| Docs | [Skills](https://github.com/garrytan/gstack/blob/main/docs/skills.md) · [Other agents](https://github.com/garrytan/gstack/blob/main/docs/hosts.md) · [all docs](https://github.com/garrytan/gstack/blob/main/docs/README.md) (in the repo) |

## What It Is

The README opens with: *"gstack: ship agent-written code you can trust."* It describes the skills as a small team inside the agent: "a partner (`/office-hours`) who pushes back on your idea before you write a line, a reviewer who reads your diff for production bugs, a QA lead who opens a real browser, and a release engineer who ships the PR." You call them as slash commands, or as `$` mentions in Codex CLI.

The four skills it tells you to start with:

- **`/review`** reads the current diff "for bugs that pass CI and break production", fixes the obvious ones and asks about the rest. Under Claude Code it can call Codex as a second reviewer, and the reverse under Codex.
- **`/gstack-ship`** runs tests, a multi-reviewer panel and a docs check, then opens a PR "whose body shows what was checked". An opt-in footer adds a commit-bound check line to the PR.
- **`/qa`** tests a site, API, CLI, job or webhook, reproduces bugs, fixes the cause and adds a regression test where it can. Browser work goes through `/browse` (opt-in `browser` pack), which drives your Aside browser first and otherwise gstack's own Chromium.
- **`/office-hours`** challenges the framing of a new idea and writes a design doc that later skills read. `/autoplan` then runs the plan reviews and brings "the taste and scope calls to you in one approval."

Hooks back up the prompts. The README says hooks "enforce checks when models skip written instructions": in the Nov 4 `/review` eval, "42 of 66 sessions ran the specialist reviewers only after the contract hook intervened". `/careful` (on by default in Claude Code) warns before destructive commands, and `/freeze` and `/unfreeze` limit where the agent may edit.

The evals are the unusual part. The README reports, with its own caveats, that the `/gstack-ship` review panel caught 71 of 90 planted bugs (78.9%) on Claude Opus 5.5 against 38 of 90 (42.2%) for one plain review prompt, and that the guard caught 930 of 948 destructive commands in a replay of 254,322 Bash commands. It also says the preregistered primary test did not show the panel beating two plain reads plus the second-model reviewer, that the plan reviews "have not shown a measured gain yet", and that all of these were measured before the Dec 2 Core-10 default. Two skills were removed after evals: `/investigate` (no measurable gain) and `/cso` (a plain security-audit request did better). Every eval plan and result is published in [gstack-evals](https://github.com/garrytan/gstack-evals).

## When To Pick It

- You use [Claude Code](claude-code.md) or [Codex](codex.md) and the weak point is review and shipping, not planning. Start with `/review` on a diff you already have. The README's advice: "Stop there. You'll know if this is for you."
- You want a second model from another vendor to review the first one's work, using logins you already have.
- You want a guard against destructive shell commands enforced by a hook, not left to the prompt.
- You want to see how the skills were measured before you adopt them, including the results that went against them.
- You run parallel Claude Code or Codex workers. `crew/bin/gstack-crew` runs them in local git worktrees, and `/captain` coordinates crews on [Capy](https://capy.ai).

## When Not To Pick It

- You want a standalone agent. gstack is skills and hooks for a host agent; without Claude Code, Codex or another supported host there is nothing for it to run in.
- You rely on a host other than Claude Code or Codex. Everywhere else the safety skills are "advisory, not blocked", and the experimental tier means the host "has no certification run yet".
- You are on Windows or use Gemini as the host model. Both are minimal support; the support-tiers doc says this means "gstack is not totally broken, and nothing more."
- Your code must not reach a second vendor. Outside reviews are on until you run `gstack-config set codex_reviews disabled`.
- You want a full development methodology with TDD built in. [Superpowers](superpowers.md) is closer to that, and [ECC](ecc.md) adds memory and a config scanner.
- You need stable interfaces. Releases ship several times a week. The Core-10 default and lean preamble changed on Dec 2, and the README says the new defaults "have not been re-measured yet."

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Review and QA | Very strong | `/review`, the `/gstack-ship` panel, `/qa` with a real browser; published evals with caveats |
| Enforcement via hooks | Strong | Destructive-command guard and skill-contract `Stop` hook, on by default in Claude Code; enforced in Codex once its hooks are trusted |
| Cross-vendor review | Strong | Codex reviews Claude Code's work and the reverse, under your own logins |
| Cross-harness parity | Uneven | Full on Claude Code and Codex CLI; experimental and advisory-only elsewhere |
| Memory | Weak to medium | Opt-in `/learn`, `/context-save` and `/context-restore`, plus GBrain sync; not in the default install |
| Standalone runtime | Not the goal | Runs inside a host agent |

## Operating Cost

Low to try, medium to live with. The install is one `git clone` into `~/.claude/skills/gstack` and `./setup`. It needs Git and Bun (v1.4.2+ recommended; setup refuses anything older than 1.3.3), plus Node.js on Windows. A Claude Code plugin route is also available. Setup writes hooks into your global `~/.claude/settings.json` without asking; `--no-destructive-guard`, `--no-skill-contracts` and `--no-timeline-stop-hook` turn them off, and `--team` adds a `SessionStart` auto-update hook. Core-10 puts about 2,185 tokens of skill frontmatter into every session, which the README says is 74% less than installing all skills. The `/gstack-ship` panel and second-model reviews make several model calls per run, so they draw more from your subscription or keys than a single plain review. Every off-machine send writes a hash-chained receipt to `~/.gstack/security/egress.jsonl`, and `gstack-egress list` shows them. When telemetry is on it sends skill name, outcome, duration, host and model family, and the privacy doc says it never sends "code, file paths, repo names, branch names, prompts".

## Relationship To The Rest Of This Map

gstack sits in the same lane as [Superpowers](superpowers.md) and [ECC](ecc.md): it installs into a host agent rather than running a loop of its own. The difference is scope. Superpowers imposes a whole cycle from brainstorming to finishing the branch. ECC adds subagents, a memory vault and a config scanner. gstack concentrates on review, QA and shipping, and backs those skills with published A/B evals and a list of cut skills. Its destructive-command guard is the same idea as ECC's GateGuard. For review as a standalone CI tool rather than a skill inside your agent, see [Open Code Review](open-code-review.md). For running many agents in parallel worktrees from one interface, see [T3 Code](t3-code.md) or [Orca](orca.md). The [agent skills](../comparisons/agent-skills.md) comparison covers the wider skills wave.

## Bottom Line

gstack suits a Claude Code or Codex user who wants agent-written changes reviewed by a second model, tested in a real browser and shipped with a record of what was checked. It also publishes how well that worked, including where it did not. It is not an agent, and outside those two hosts it is an experimental set of advisory skills. Before you install it, know that it edits your global Claude settings, sends diffs to the other vendor by default for outside reviews, and ships changes several times a week.

## Sources

- [garrytan/gstack README](https://github.com/garrytan/gstack) · [LICENSE (MIT)](https://github.com/garrytan/gstack/blob/main/LICENSE) · [Releases (v1.106.5.0, 2026-12-02)](https://github.com/garrytan/gstack/releases) · [gstack-evals](https://github.com/garrytan/gstack-evals)
- Docs: [Skills](https://github.com/garrytan/gstack/blob/main/docs/skills.md) · [Other agents (host tiers)](https://github.com/garrytan/gstack/blob/main/docs/hosts.md) · [Privacy & telemetry](https://github.com/garrytan/gstack/blob/main/docs/privacy.md) · [Support tiers](https://github.com/garrytan/gstack/blob/main/docs/support-tiers.md) · [Model policy](https://github.com/garrytan/gstack/blob/main/docs/model-policy.md) · [Cut list](https://github.com/garrytan/gstack/blob/main/docs/cut-skills.md) · [Context bill](https://github.com/garrytan/gstack/blob/main/docs/context-bill.md) · [Install](https://github.com/garrytan/gstack/blob/main/docs/install.md)
- GitHub API (`gh api repos/garrytan/gstack`), read 2026-12-03: stars, license, created date, not archived, default branch `main`
