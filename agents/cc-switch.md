# CC Switch

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/cc-switch.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](cc-switch.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: CC Switch is an open-source desktop app that manages the config files of the coding agents you already have installed. It switches which model provider each one talks to, can route their requests through a local proxy with format conversion and failover, and keeps MCP servers, skills and prompt files in one place. It is not an agent. It never runs a task; it changes where your agents send their requests.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Jason Young (GitHub `farion1231`; the LICENSE reads "MIT © Jason Young"); site [ccswitch.io](https://ccswitch.io), which the repo calls its "Only official website" |
| Route | Runtime and tools: a local config manager and provider router for coding CLIs, nearest to a single-user gateway |
| Repository | [`farion1231/cc-switch`](https://github.com/farion1231/cc-switch): MIT, Rust (Tauri 2) with a React front end, 158,975 stars as of 2026-12-03 (repo created 2025-08-04) |
| Open source | Yes (MIT). Contributions: "Before developing a new feature, please open an issue to discuss the approach first" |
| Form factor | Desktop app for Windows 10+, macOS 12+ and Linux (x86_64 or ARM64, glibc 2.35+, WebKitGTK 4.1), with a system-tray switcher. The README says there is no official CLI or headless build and points to a community-maintained CC Switch CLI |
| Tools it manages | Twenty, in both the README and the source's `AppType` list (`v4.0.65`, Dec 2026): Claude Code, Claude Desktop, Codex, Gemini CLI, Grok Build, OpenCode, OpenClaw, Hermes Agent, Pi, MiniMax Code, Kimi Code, DeepSeek Harness, Antigravity, Oh My Pi, GitHub Copilot CLI, WorkBuddy, CodeBuddy CLI, ZCode, Qoder CLI and Step Code |
| Models and billing | No service of its own. You bring your own keys, relay accounts or official subscriptions, from 90+ provider presets or a custom endpoint. Local OpenAI-compatible servers work through Routing |
| Default safety posture | Out of the box it is in **Direct** mode: it rewrites only the endpoint, key and model fields of each tool's config and backs up each file before the first rewrite. The local router is off until you start it, and it listens on `127.0.0.1:15721` by default; SECURITY.md notes the address "may be bound to a non-loopback interface" if you change it. The privacy filter that masks secrets and personal data before a routed request leaves the machine is off by default |
| Best for | A developer who moves between several coding CLIs and several providers or relays, and is tired of hand-editing JSON, TOML, YAML and `.env` files |
| Main cost | It rewrites your agents' config files, and in Routing mode their traffic depends on the app running; the README carries a long sponsor block of API relay services with referral links, and many provider presets are flagged as commercial partners in the source |
| Docs | [User manual](https://github.com/farion1231/cc-switch/blob/main/docs/user-manual/en/README.md) · [Changelog](https://github.com/farion1231/cc-switch/blob/main/CHANGELOG.md) (in the repo) |

## What It Is

The README states the problem it solves: "AI coding tools like Claude Code, Codex, and Gemini CLI each have their own configuration format. Switching API providers means hand-editing JSON, TOML, YAML, or `.env` files, and MCP, Skills, and prompts have to be maintained separately in every tool." Its answer: "pick a preset, enter your key, and switch in one click."

It has three connection modes:

- **Direct** writes the provider's endpoint, key and model into the tool's own config, so the tool talks to the provider directly. Claude Code, Claude Desktop, Codex, Gemini CLI, Grok Build and Antigravity hold one active provider at a time. OpenCode, OpenClaw, Hermes, Pi and the others are **coexist** tools: several providers are written in together and you pick one inside the tool.
- **Routing** (Claude Code, Claude Desktop, Codex, Gemini CLI, Grok Build and Antigravity) points the tool at the local proxy, with the placeholder key `PROXY_MANAGED`. The proxy converts between Anthropic Messages, OpenAI Chat Completions, OpenAI Responses and Gemini Native, which is how "you can use GPT in Claude Code and Claude in Codex". Each tool except Claude Desktop can have a failover queue backed by a circuit breaker.
- **Aggregation** (Claude Code, Claude Desktop, Codex and Antigravity) puts models from several providers into one model list in the client. Each request goes to the provider of the model you pick. The README notes that aggregation "doesn't provide failover".

Around that sit an MCP panel that syncs servers to each tool, a skills installer (search skills.sh, GitHub repos or ZIP files), a per-tool prompt library that writes `CLAUDE.md`, `AGENTS.md` or `GEMINI.md`, saved **projects** that switch provider, MCP, skills and prompts together, a session reader across tools, usage and quota tracking read from local session logs, and an **Apps** page that installs and upgrades the CLIs. Since v4.0.47, cloud sync over WebDAV or S3 can encrypt data on the device before upload.

## When To Pick It

- You use two or more of [Claude Code](claude-code.md), [Codex](codex.md), [Gemini CLI](gemini-cli.md), [Grok Build](grok-build.md), [OpenCode](opencode.md), [Pi](pi.md), [Kimi Code](kimi-code.md), [DeepSeek Harness](deepseek-harness.md) and the rest, and switch providers often.
- You want one CLI to use another vendor's models, for example a Chat Completions endpoint or a local model server behind Claude Code. That needs Routing.
- You want automatic failover across several providers or relays on one machine without running a server.
- You want MCP servers and skills defined once and pushed to every tool, and a clear view of how much quota is left on each subscription.

## When Not To Pick It

- You want an agent. CC Switch configures agents; it does not plan, edit or run anything.
- You need a shared gateway for a team, with virtual keys, per-team budgets and central logs. That is [LiteLLM](litellm.md)'s job; CC Switch is a single-user desktop app with no project-operated backend.
- You work on headless servers or over SSH only. There is no official CLI; the README points to a community CC Switch CLI whose database version "sometimes lags behind the desktop app".
- You want to use one vendor's subscription inside another vendor's client. The **Accounts (Beta)** feature does this, and the README itself warns: "Using a subscription outside the official client may violate the vendor's terms of service; assess the risk yourself."
- You want your config files left alone. Switching rewrites them, and a model you pick inside a tool with `/model` "stays in effect until the next switch" and is then replaced by the provider's saved model.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Provider switching | Very strong | 90+ presets, one-click and tray switching, projects that switch a whole setup |
| Protocol conversion and failover | Strong | Four API formats; per-tool failover queue with a circuit breaker (except Claude Desktop); Routing covers six of the twenty tools |
| Tool coverage | Very strong | Twenty tools in the README and in the source |
| MCP, skills and prompts | Strong | Define once, sync per tool; prompt files written per tool with the old content saved first |
| Usage visibility | Strong | Tokens, cache hits and quotas read from local session logs, even without Routing |
| Agent capability | Not the goal | It runs no tasks |
| Headless and team use | Weak | Desktop only; no multi-user model |

## Operating Cost

Low to start: `brew install --cask cc-switch` on macOS (signed and notarized), an MSI or portable ZIP on Windows, or a `.deb`, `.rpm` or AppImage on Linux. On first launch it imports the existing Claude Code, Codex, Gemini CLI, Grok Build and Antigravity configs as a provider named `default`, so you can switch back. Everything it keeps lives in `~/.cc-switch/`: a SQLite database with providers, MCP, prompts, skills and usage records, OAuth credential files for signed-in accounts, daily backups (the last 10 kept), and the original config files under `backups/live-first-write/`. Cloud sync uploads that database as plaintext unless you set an encryption key. The ongoing cost comes with Routing: the tool's config then points at `127.0.0.1`, so the app has to stay running (on quit it writes the direct provider back first), Codex, Gemini CLI and Grok Build may need a restart when the model changes, and WSL2 needs mirrored networking to reach the proxy. Neither the README nor SECURITY.md describes telemetry; SECURITY.md says there is "no project-operated cloud backend" and that the app fetches model pricing data and provider avatars. Releases are frequent: v4.0.45 to v4.0.47 shipped between 2026-11-29 and 2026-12-02.

## Relationship To The Rest Of This Map

CC Switch sits next to [LiteLLM](litellm.md) in the runtime layer, but at the other end of it. LiteLLM is a server you run for a team in front of many applications. CC Switch is a desktop app for one developer, and its main job is to rewrite each CLI's own config, with the proxy as an option. It does not compete with control planes such as [T3 Code](t3-code.md), [Orca](orca.md) or [Paseo](paseo.md), which run agents in threads and worktrees. CC Switch only decides which provider those agents reach, and the two can be used together. Its MCP and skills sync overlaps with how skills frameworks such as [Superpowers](superpowers.md) or [gstack](gstack.md) are distributed, but it installs them and does not change how they behave. For approval and spend policies in front of every harness, see [Omnigent](omnigent.md).

## Bottom Line

CC Switch is the practical answer if you run several coding CLIs against several providers on your own machine. It switches providers in one click, converts formats so one CLI can use another vendor's models, fails over between relays, and keeps MCP, skills and prompts in step. It is not an agent and not a team gateway. Keep in mind that it rewrites your agents' config files, that Routing makes the app part of the request path, and that the provider list and README are shaped partly by commercial relay sponsors. Choose providers on your own judgment.

## Sources

- [farion1231/cc-switch README](https://github.com/farion1231/cc-switch) · [Chinese README](https://github.com/farion1231/cc-switch/blob/main/README_ZH.md) · [LICENSE (MIT)](https://github.com/farion1231/cc-switch/blob/main/LICENSE) · [SECURITY.md](https://github.com/farion1231/cc-switch/blob/main/SECURITY.md) · [Releases (v4.0.65, 2026-12-29)](https://github.com/farion1231/cc-switch/releases) · [v4.0.47 release notes](https://github.com/farion1231/cc-switch/blob/main/docs/release-notes/v4.0.47-en.md) · [CHANGELOG](https://github.com/farion1231/cc-switch/blob/main/CHANGELOG.md) · [ccswitch.io](https://ccswitch.io)
- Source: [`app_config.rs`](https://github.com/farion1231/cc-switch/blob/main/src-tauri/src/app_config.rs) (`AppType` list) · [`database/schema.rs`](https://github.com/farion1231/cc-switch/blob/main/src-tauri/src/database/schema.rs) (proxy defaults: `proxy_enabled` 0, `listen_address` `127.0.0.1`, `listen_port` 15721) · [`proxy/privacy_filter/mod.rs`](https://github.com/farion1231/cc-switch/blob/main/src-tauri/src/proxy/privacy_filter/mod.rs) · [`claudeProviderPresets.ts`](https://github.com/farion1231/cc-switch/blob/main/src/config/claudeProviderPresets.ts) (`isPartner` flag)
- Docs: [User manual](https://github.com/farion1231/cc-switch/blob/main/docs/user-manual/en/README.md) · [Using GPT in Claude Code](https://github.com/farion1231/cc-switch/blob/main/docs/guides/claude-codex-routing-guide-en.md) · [DeepSeek Harness integration (Chinese)](https://github.com/farion1231/cc-switch/blob/main/docs/deepseek-harness-integration-zh.md)
- GitHub API (`gh api repos/farion1231/cc-switch`), read 2026-12-03: stars, license, created date, not archived, default branch `main`
