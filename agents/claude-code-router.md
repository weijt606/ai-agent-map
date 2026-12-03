# Claude Code Router

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/claude-code-router.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](claude-code-router.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Claude Code Router (CCR) is a local model gateway with a desktop control panel. Your coding agents (Claude Code, Codex, OpenCode, Pi, Kimi CLI and others) point at one endpoint on `127.0.0.1:3456`, and CCR decides which provider, model and credential serves each request, with rules, retries and fallbacks, and logs what happened. It is an independent project by `musistudio`, not an Anthropic product, and despite the name it is no longer specific to Claude Code.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | `musistudio` (an individual GitHub account; docs at [ccrdesk.top](https://ccrdesk.top/)). LICENSE: "Copyright (c) 2025 musistudio". Not affiliated with Anthropic |
| Route | Runtime and tools: model gateway / control plane in front of coding agents |
| Repository | [`musistudio/claude-code-router`](https://github.com/musistudio/claude-code-router): MIT, TypeScript, 38,465 stars as of 2026-12-03 (repo created 2025-02-25) |
| Open source | Yes (MIT). `musistudio` has 789 commits; the next contributor has 22. The README carries a long sponsor block, mostly API resellers and model providers |
| Form factor | Electron desktop app for macOS, Windows and Linux; npm CLI `@musistudio/claude-code-router` (`ccr`, Node.js 22+) with a browser management UI; Docker image behind Nginx |
| Agents | Claude Code (CLI and app), Claude Design, Codex (CLI and app), Grok CLI, Kimi CLI, Kilo Code, OpenCode, Pi, ZCode, WorkBuddy, "and compatible API clients" |
| Providers | OpenAI Chat / Responses, Anthropic Messages, Gemini, OpenRouter, DeepSeek, SiliconFlow, Moonshot, Kimi Code, Mistral, Z.AI, Bailian and custom compatible endpoints. It can also import local agent sign-ins (Claude Code OAuth, Codex auth, Kimi CLI, OpenCode, ZCode) as providers |
| Models and billing | No model of its own. Requests are billed by whichever upstream provider, key or imported login they are routed to |
| Default safety posture | Gateway and CLI management UI bind to `127.0.0.1` (ports 3456 and 3458). The gateway requires a CCR client key and answers `403` when none exists; the CLI and Docker management UI use a separate token, randomly generated unless you set `CCR_WEB_AUTH_TOKEN`. Request logs are off by default (`requestLogs: false`); when on, they capture full request and response bodies by default. No CCR telemetry found in the source |
| Best for | A developer who runs several coding agents and wants to point them at non-default providers or models, pool credentials and fail over, from one place on their own machine |
| Main cost | It rewrites requests (see below), can take over agents' own config files, and offers opt-in features with a large blast radius: system-wide MITM proxy mode, Chrome cookie import, IM relay. Most commits come from one maintainer |
| Docs | [ccrdesk.top](https://ccrdesk.top/) (source in the repo under [`docs/`](https://github.com/musistudio/claude-code-router/tree/main/docs)) |

## What It Is

The README: "Claude Code Router (CCR) is a local model gateway and control plane for coding agents. It gives [the supported agents] **one stable local endpoint**, while you manage the providers, models, accounts, routing rules, and tools behind it from one place." The flow is agent → CCR on `:3456` → "Profiles · Routing · Credentials · Tools · Logs" → selected provider, model and account.

The v3 line (GitHub Releases start at v3.0.0 on 2026-06-25) is a different product from the config-file router that older blog posts describe. Configuration now lives in a SQLite database (`~/.claude-code-router/config.sqlite`), and a legacy `config.json` is "read only once as a migration source".

The main pieces:

- **Agent Config profiles**: one launch profile per agent and purpose, with a default model and, for Claude Code, per-tier overrides (Fable, Opus, Sonnet, Haiku). Scope is either "Only opened from CCR" or "System default", which edits the agent's own settings file (for Claude Code, `~/.claude/settings.json`). A **Restore original settings** action puts the backup back.
- **Routing**: built-in routes for Claude Code and Codex, plus ordered custom rules that match request headers or body fields and rewrite parameters, with retries and fallback models. Fallback is off by default.
- **Credentials**: single keys, credential pools with rotation, imported agent logins, and optional account-usage fetching.
- **Fusion and ToolHub**: Fusion combines "a base model with capability models or tools" for vision, web search or MCP tool calls. ToolHub collapses many MCP servers "into one compact entry point". Both are off until you configure them.
- **Observability**: request logs with resolved provider, model and credential, status, latency, tokens and agent traces. Regular logs are kept "for the current day".
- **AgentClaw**: relays an agent app opened through CCR to Slack, Discord, Telegram, LINE, Weixin, WeCom, Feishu or DingTalk, so you can follow output and "answer permission requests" from your phone. Off by default.

## When To Pick It

- **You want an agent on a model its vendor doesn't ship.** Claude Code on Kimi or DeepSeek, Codex on a non-GPT model: CCR translates protocols, and for Codex it bridges `apply_patch` into a function tool for non-GPT models, then rewrites the call back so "Codex still executes the resulting patch".
- **You run several agents and are tired of editing each one's config.** One provider list and one set of profiles feed all of them, and `/model` in Claude Code lists what CCR exposes.
- **You want subagents on cheaper or faster models.** If you write a **Description** for models, CCR injects them into Claude Code's `Agent` / `Task` tool descriptions so spawned agents can tag a model, and it routes each spawned request accordingly.
- **You hit rate limits or flaky providers.** Credential pools, key rotation, retries and ordered fallback models keep requests going.
- **You want to see what your agents actually send.** Per-request logs show the resolved route, tokens, latency and bodies.

## When Not To Pick It

- **You need requests to reach the provider unchanged.** CCR modifies traffic by design. It strips the first `x-anthropic-billing-header` system message that Claude Code injects, injects model lists into Claude Code's tool descriptions when descriptions are set, and rewrites tool shapes for Codex. If an upstream feature depends on exact requests, test it through CCR.
- **You're unsure whether your subscription allows third-party clients.** Importing a Claude Code or Codex login turns it into a CCR provider ("CCR creates OAuth provider plugins that convert requests to use the Claude Code login state"). CCR's docs don't discuss provider terms, so whether that use is allowed is between you and the provider.
- **You don't want a tool touching certificates or your browser.** Proxy mode installs a CCR CA and "uses MITM interception to identify and decrypt HTTPS requests", optionally as the system proxy. The Chrome extension imports cookies and localStorage for selected domains into CCR's browser. Both are opt-in, but they sit in the same app as your provider keys.
- **You need a team gateway with budgets, RBAC and HA.** CCR is built around one person's desktop. Client keys with expiry and local request, token and image limits exist, and Docker supports a server deployment, but for shared org-wide control see [LiteLLM](litellm.md).
- **You need durable audit logs.** Regular request logs are cleaned up when the local date changes.
- **You want governance spread across many maintainers.** 789 of the commits come from one account.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Model routing | Very strong | Built-in Claude Code and Codex routes, header/body rules, rewrites, retries, ordered fallbacks, subagent model tags |
| Agent coverage | Strong | Ten named agents with launch profiles, plus any compatible API client |
| Provider coverage | Strong | Major native protocols, many presets, custom endpoints, credential pools, imported agent logins |
| Tool augmentation | Medium | Fusion vision, web search and MCP tools, ToolHub, browser automation; all opt-in |
| Observability | Medium | Detailed per-request logs and agent traces, kept for the current day; off by default |
| Delivery surfaces | Medium | Desktop app on three OSes, CLI with web UI, Docker, tray, AgentClaw IM relay |
| Human approval | Weak | AgentClaw relays the agent's own permission prompts to IM; CCR adds no approval layer of its own |
| Team governance | Weak | Client keys with expiry and local limits; no org, RBAC or budget model |

## Operating Cost

Low to start: install the desktop app (or `npm install -g @musistudio/claude-code-router@latest && ccr ui`), add a provider, start the server, apply an agent profile, then check **Logs**. Ongoing cost is mostly care. Keep the gateway on `127.0.0.1` unless you mean to expose it; the docs say a `0.0.0.0` bind needs "CCR client API keys, firewall/private-network controls, and TLS at a reverse proxy". Treat the management URL as a password: it carries `ccr_web_token`, and the docs say to "treat the full URL as a password". Remember that "System default" profiles edit agent settings files outside CCR. With request logging on, prompts and responses are written to disk in full unless you set `requestLogBodyCapture` to `errors` or `none`. Releases are frequent (three in November 2026, v3.1.4 to v3.1.6).

## Relationship To The Rest Of This Map

CCR and [LiteLLM](litellm.md) both sit between agents and providers, but face different users. LiteLLM is a server-side gateway for teams, with virtual keys, budgets and observability exports, and doesn't know which agent is calling. CCR is a desktop control plane that knows the agents by name: it launches them with profiles, edits their configs, adapts their tool protocols and routes their subagents. Orchestrators such as [T3 Code](t3-code.md) and [Orca](orca.md) run many agents side by side but leave model access to each agent; CCR handles the layer underneath and can sit behind them. For approval and spend policy across harnesses, see [Omnigent](omnigent.md).

## Bottom Line

Claude Code Router is the local switchboard for people who want their coding agents on models and accounts of their own choosing, with fallbacks and one place to see what happened. It is well documented and secure by default on the network side (loopback, client keys, separate management token). It is also an active request rewriter run largely by one maintainer, and its most powerful extras (MITM proxy, browser cookie import, IM relay, reusing agent subscription logins) widen what a single desktop app can see. Turn those on deliberately.

## Sources

- [musistudio/claude-code-router README](https://github.com/musistudio/claude-code-router) · [LICENSE](https://github.com/musistudio/claude-code-router/blob/main/LICENSE) · [Releases (v3.1.6, 2026-11-21)](https://github.com/musistudio/claude-code-router/releases/tag/v3.1.6) · [ccrdesk.top](https://ccrdesk.top/)
- Docs (in the repo under `docs/src/content/docs/en/`, published at ccrdesk.top): [Server](https://ccrdesk.top/en/configuration/server/) · [API keys](https://ccrdesk.top/en/configuration/api-keys/) · [Config database](https://ccrdesk.top/en/configuration/configuration-file/) · [Routing](https://github.com/musistudio/claude-code-router/blob/main/docs/src/content/docs/en/configuration/routing.md) · [Providers](https://ccrdesk.top/en/configuration/providers/) · [Agent profiles](https://ccrdesk.top/en/configuration/profiles/) · [Claude Code profile](https://ccrdesk.top/en/configuration/agents/claude-code/) · [ToolHub](https://ccrdesk.top/en/configuration/toolhub/) · [Observability](https://ccrdesk.top/en/configuration/observability/) · [AgentClaw](https://ccrdesk.top/en/agentclaw/) · [CLI](https://ccrdesk.top/en/guides/cli/) · [Docker](https://ccrdesk.top/en/guides/docker/)
- Source defaults: [`default-config.ts`](https://github.com/musistudio/claude-code-router/blob/main/packages/core/src/config/default-config.ts) · [`api-key-authorizer.ts`](https://github.com/musistudio/claude-code-router/blob/main/packages/core/src/gateway/auth/api-key-authorizer.ts)
- Repository metadata (stars, license, creation date, contributors, release list): GitHub API, read 2026-12-03
