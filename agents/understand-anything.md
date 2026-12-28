# Understand Anything

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/understand-anything.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](understand-anything.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Understand Anything is a plugin and skill pack for the coding agent you already use. Running `/understand` has that agent build a knowledge graph of the project (files, functions, classes, imports, architectural layers, a guided tour) and save it as `.ua/knowledge-graph.json`. You then explore it in a local web dashboard, or let agents query it through skills or a stdio MCP server. It is aimed as much at the person learning a codebase as at the agent working in it.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Egonex (the repo moved from the GitHub org `Egonex-AI` to `KnowifyLab`, an org created Dec 15 2026 that calls itself the makers of Understand Anything; the old URL redirects; site [understand-anything.com](https://understand-anything.com)). The LICENSE names Yuxiang Lin and Infinite Universe, Inc. as copyright holders. The README also promotes the team's separate product, Ego |
| Route | Runtime and tools: code knowledge graph / agent context layer, with a human-facing dashboard |
| Repository | [`KnowifyLab/Understand-Anything`](https://github.com/KnowifyLab/Understand-Anything): MIT, TypeScript, 95,304 stars as of 2026-12-03 (repo created 2026-03-15) |
| Open source | Yes (MIT). One account (`Lum1104`) has 622 commits; the next contributor has 52 |
| Form factor | A Claude Code plugin (`/plugin install understand-anything`), plus an installer that symlinks the same skills into other agents; a dashboard served on `127.0.0.1`; a standalone viewer you run with `npx`; a stdio MCP server you build from the repo |
| Agents wired | Claude Code (native plugin), Cursor and VS Code + GitHub Copilot (auto-discovery), Copilot CLI, Devin (plugin or skills), and through `install.sh`: Codex, OpenCode, OpenClaw, Antigravity, Gemini CLI, Pi, Mistral Vibe CLI, Hermes, Cline, Kimi CLI, Trae, Nanobot and Kiro |
| How the graph is built | Tree-sitter extracts imports, definitions, call sites and inheritance deterministically; the host agent's LLM then writes summaries, tags, layer assignments, business-domain mapping and tours. `/understand` runs a five-agent pipeline, with file analysis in "up to **5 subagents concurrently**" |
| Models and billing | No model of its own. Analysis runs on whatever model and plan the host agent uses; the README suggests a "token plan / subscription" or a local model (for example through Ollama) for the first run |
| Default safety posture | SECURITY.md: "a **local-only** static-analysis tool" that "does not phone home". The dashboard binds to `127.0.0.1` and prints a tokenized URL; its file-content endpoint is limited to an allowlist derived from the graph. No telemetry found in the source. One network call to know about: it asks GitHub for a new release at most once a day. The README says this sends no project data, and `UA_NO_UPDATE_CHECK=1` turns it off. Source code still reaches whichever model provider the host agent is configured for |
| Best for | Onboarding onto a large or unfamiliar codebase, by a person or an agent, where a browsable map with plain-English summaries is the goal |
| Main cost | The first full run spends a lot of tokens on a large repo (the README warns about this); the graph is a snapshot you keep fresh; release cadence is uneven (v2.9.0 in July, v2.9.8 in November, then three releases in three days in December) |
| Docs | [README](https://github.com/KnowifyLab/Understand-Anything#readme) · [MCP server README](https://github.com/KnowifyLab/Understand-Anything/blob/main/understand-anything-plugin/packages/mcp/README.md) · [live demo](https://understand-anything.com/demo/) |

## What It Is

The README calls it "a Claude Code Plugin that analyzes your project with a multi-agent pipeline, builds a knowledge graph of every file, function, class, and dependency, then gives you an interactive dashboard to explore it all visually." The stated goal is a graph "that quietly teaches you how every piece fits together".

The pieces:

- **`/understand`**: scans the project and writes `.ua/knowledge-graph.json` (older projects keep `.understand-anything/`). The pipeline agents are `project-scanner`, `file-analyzer`, `architecture-analyzer`, `tour-builder` and `graph-reviewer`. Later runs are incremental: only changed files are re-analyzed, using structural fingerprints. `--exclude`, a `.understandignore` file and a subdirectory argument narrow the scope for big monorepos. `--language zh` (and ja, ko, ru, vi, zh-TW) writes summaries and the dashboard UI in that language.
- **The dashboard** (`/understand-dashboard`): a graph colour-coded by layer (API, Service, Data, UI, Utility), with guided tours, per-file "code lessons" (new in v2.9.8), a domain view of business flows, and a persona switch for junior developer, PM or power user.
- **Question skills**: `/understand-chat`, `/understand-explain`, `/understand-diff` (which components a change touches), `/understand-onboard`, `/understand-domain`. `/understand-knowledge` builds a graph from a Karpathy-style Markdown wiki, and `/understand-figma` builds design graphs.
- **An MCP server** (v2.9.8) with six read-only tools: `understand_status`, `understand_search`, `understand_explain`, `understand_diff`, `understand_onboard` and `understand_dashboard`. Each one reports graph freshness against git (`fresh`, `dirty`, `stale` or `unknown`). It serves graphs that already exist and does not build them.

## When To Pick It

- **A person needs to learn the codebase, not just the agent.** The dashboard, tours, per-file lessons and persona levels are the headline. Most context layers in this map have no UI at all.
- **You want to share the graph with the team.** "The graph is just JSON — **commit it once, and teammates skip the pipeline**." The README lists what to commit and suggests git-lfs above 10 MB. Teammates can open it "no Claude Code, no LLM, no API key" with the `npx` viewer, served read-only from local disk.
- **You want change impact before a commit.** `/understand-diff` and the MCP `understand_diff` tool map the working tree onto the graph and list affected components and layers.
- **Your team uses several agents.** One graph format, 18 listed platforms, and an MCP server for any other client.
- **You want summaries in Chinese, Japanese or Korean.** `--language` covers graph text and the dashboard, and the choice is saved in `.ua/config.json`.

## When Not To Pick It

- **Your repo is small, or you only want the agent to navigate faster.** The first build is an LLM pass over every file. A purely deterministic index such as [CodeGraph](codegraph.md) or [Graphify](graphify.md)'s code pass costs no tokens.
- **Your code cannot reach a model provider.** The structural pass is local, but the semantic pass reads "the parsed structure alongside the original source" on the host agent's model. To keep it in-house, point the host agent at a local model.
- **You need semantic search.** Search matches words in names, summaries and tags, and tolerates small typos. It does not match by meaning. The README used to advertise "Fuzzy & Semantic Search"; by December 2026 it says "Fuzzy Search".
- **You want the graph to stay current without thinking about it.** Auto-update is off until you run `/understand --auto-update`. It then works through agent hooks (a PostToolUse hook that catches `git commit`, `merge`, `cherry-pick` and `rebase` run by the agent, plus a stale check at session start), not a git hook, and only the plugin installs (Claude Code, Devin) register those hooks. Commits made in your own terminal are picked up only when the next session's stale check reminds the agent, or when you rerun `/understand`.
- **You want the MCP server ready to install.** It is not published as a package; you clone the repo, run `pnpm install && pnpm -r build` (Node.js 22+, pnpm 10+), and point the client at an absolute path.
- **You want vendor-neutral governance.** One maintainer carries most of the commits, and the README opens with a promotion for the team's commercial agent.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Code context (memory) | Medium | The graph, with summaries, layers, domains and tours, is saved as committable JSON and can be reused in later sessions. It is read only when a skill or the MCP server is called: no hook loads it at session start. It records the codebase, not conversations |
| Human surfaces | Very strong | Interactive dashboard, standalone `npx` viewer, guided tours, code lessons, persona levels, seven listed output languages |
| Cross-agent integration | Strong | Native Claude Code plugin, 17 other listed platforms, stdio MCP server |
| Freshness | Medium | Incremental re-runs and freshness reporting; auto-update is opt-in and only fires on commits the agent itself runs |
| Local-only operation | Medium | Parsing, dashboard and viewer are local; graph summaries need an LLM pass on the host agent's model |
| Search | Medium | Keyword search with fuzzy matching in the dashboard, the question skills and MCP; no search by meaning |
| Governance | Medium | MIT and open to PRs; most commits come from one maintainer |

## Operating Cost

Install is one plugin command in Claude Code, or `curl -fsSL .../install.sh | bash -s <platform>` elsewhere; the installer clones the repo to `~/.understand-anything/repo` and symlinks skills into the platform's folder. The real cost is the first `/understand`: the README warns it "can consume a significant number of tokens on large projects" and recommends a subscription or a local model for that first run. Later runs re-analyze only changed files. The graph and its working files stay in the project's `.ua/` directory. `intermediate/` and `diff-overlay.json` are local scratch; the rest is meant to be committed. The dashboard and viewer listen on `127.0.0.1` behind a per-session token.

## Relationship To The Rest Of This Map

It sits in the same "pre-indexed code knowledge graph" lane as [CodeGraph](codegraph.md), [Graphify](graphify.md) and [Graft](graft.md), and differs in where the effort goes. CodeGraph serves a deterministic SQLite index over MCP with no model involved. Graft writes linked Markdown the agent reads as files. Graphify writes one `graph.json` with provenance-tagged edges and reaches docs and media through an optional semantic pass. Understand Anything always runs the LLM pass over code, so every node carries a plain-English summary, a layer and a place in a tour, and it puts its effort into the dashboard a person reads. That makes it the most onboarding-shaped of the four and the most token-hungry to build. For the route-level view, see [memory approaches](../comparisons/memory-approaches.md).

## Bottom Line

Understand Anything is the pick when the point is understanding: a newcomer, a reviewer or a PM needs a map of a large codebase with plain-English summaries and an order to read it in, and the agent can use the same graph. Expect to spend real tokens on the first build, run `--auto-update` if you want the graph to follow your commits, and don't expect search by meaning. If you only want your agent to navigate with fewer tool calls, a deterministic index is cheaper.

## Sources

- [KnowifyLab/Understand-Anything README](https://github.com/KnowifyLab/Understand-Anything) · [LICENSE](https://github.com/KnowifyLab/Understand-Anything/blob/main/LICENSE) · [SECURITY.md](https://github.com/KnowifyLab/Understand-Anything/blob/main/SECURITY.md) · [Releases (v2.10.6, 2026-12-17)](https://github.com/KnowifyLab/Understand-Anything/releases/tag/v2.10.6) · [understand-anything.com](https://understand-anything.com)
- In-repo docs and source: [MCP server README](https://github.com/KnowifyLab/Understand-Anything/blob/main/understand-anything-plugin/packages/mcp/README.md) · [`/understand` skill](https://github.com/KnowifyLab/Understand-Anything/blob/main/understand-anything-plugin/skills/understand/SKILL.md) · [`/understand-dashboard` skill](https://github.com/KnowifyLab/Understand-Anything/blob/main/understand-anything-plugin/skills/understand-dashboard/SKILL.md) · [`hooks/hooks.json`](https://github.com/KnowifyLab/Understand-Anything/blob/main/understand-anything-plugin/hooks/hooks.json) · [dashboard `store.ts`](https://github.com/KnowifyLab/Understand-Anything/blob/main/understand-anything-plugin/packages/dashboard/src/store.ts) · [`install.sh`](https://github.com/KnowifyLab/Understand-Anything/blob/main/install.sh)
- Repository metadata (stars, license, creation date, contributors): GitHub API, read 2026-12-03
