# Rakazo

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/rakazo.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](rakazo.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Rakazo is a self-hosted team of AI "bots", each with its own memory, routines, connected apps and a Linux computer with a browser, that you reach from web, desktop, phone apps or chat apps. It calls itself an open-source alternative to [Grok Bot](grok-bot.md), and the difference is that you pick the model and where the computers run.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Started by Elie Steinbock (GitHub `elie222`, also behind Inbox Zero); site [rakazo.com](https://rakazo.com). The LICENSE reads "Copyright 2026 Rakazo contributors" |
| Route | Self-hosted / local runtime, with a hosted instance at `app.rakazo.com` |
| Repository | [`elie222/rakazo`](https://github.com/elie222/rakazo): Apache-2.0, TypeScript, 10,914 stars as of 2026-12-03 (repo created 2026-08-13) |
| Open source | Yes (Apache-2.0). "Contributions are welcome"; CONTRIBUTING lists the checks to run before a PR |
| Form factor | A server (API, worker, PostgreSQL) installed with Docker Compose, Kubernetes, Railway or Render; clients on the web, Electron desktop (macOS, Windows, Linux), iPhone/iPad and Android. On Apple silicon with macOS 26 the desktop app can run the server without Docker |
| Agent runtime | [Pi](pi.md) runs in the API/worker process; the computer runtime is separate ("Pi runs in the API/worker process. It is not installed in, or executed by, E2B") |
| Models and billing | "Any model, with your own keys": API keys for OpenAI, Anthropic, Google, OpenRouter and others, ChatGPT sign-in for a Codex allowance, or an OpenAI-compatible server such as Ollama or vLLM. On rakazo.com you can use Rakazo credits instead |
| Default model | Each person picks a **Main model** in Settings, with optional fallbacks. Anyone who has not connected one gets the deployment model: `PI_DEFAULT_PROVIDER` defaults to `openrouter` with `anthropic/claude-haiku-5.5` (`anthropic` → `claude-sonnet-5`, `deepseek` → `deepseek-flash`) |
| Default safety posture | Approvals have three modes (Ask, Auto, Never ask). "A space starts in Auto, which asks like Ask until an approval model is available." Payments, instruction changes and the first use of your own computer always ask in Ask and Auto |
| Best for | A person or small team who wants several standing agents with their own computers, schedules and group chats, on their own server and model |
| Main cost | You run a multi-service stack (Postgres, API, worker, Docker or cloud computers). Bots on one Team Computer share its files and browser host, and the default Docker egress setting can reach cloud metadata on a VM |
| Docs | [In-repo docs](https://github.com/elie222/rakazo/tree/main/docs) · [self-hosting guide](https://github.com/elie222/rakazo/blob/main/docs/self-host.md) |

## What It Is

The README opens with: *"Rakazo is an open source, self-hosted alternative to Grok Bot."* and *"Persistent AI teammates with their own memory, routines, apps, and computer. Run it on your own machine, with your own model."* It also names Meta Muse, OpenAI Dots, Instinct, OpenClaw, Hermes Agent and Claude Duet as products it is an alternative to.

The unit is a **bot**. Around each one it puts:

- **A computer**: "A browser, terminal, files, and a full desktop. Watch it work, take control to sign in, and hand it back." Each workspace gets one Team Computer by default, or a bot can use a Private Computer. Computers run in local Docker (on by default) or on remote providers such as E2B, Daytona, Boat, CreateOS and Railway.
- **Apps and tools**: Gmail, Slack, GitHub, Notion, Linear "and thousands more" through Composio or Pipedream catalogs, plus your own HTTPS MCP servers and OpenAPI documents. Local stdio MCP servers stay off until the operator allowlists their commands.
- **Memory**: each bot keeps short notes indexed in `MEMORY.md`, rewriting a note when a fact changes. **Shared memory** holds what every bot in the space should know. Optional providers (Supermemory, Serenity, Honcho, Hindsight, Mnemoverse) add recall by meaning.
- **Routines**: a prompt a bot runs on a schedule (cron accepted), when a watched file, command or app tool changes, from a webhook, from an email, or on a Git event.
- **Teamwork**: group chats of 2 to 10 bots that you @mention; "Each bot keeps its own memory, computer and instructions; the group only shares the conversation." A bot can also message another bot and use the answer, and the README lists "Delegation and subagents".
- **Pages**: dashboards and documents a bot builds and you share by link. Voice chat and calls are built in.

It can import an existing agent from OpenClaw, Hermes Agent, Grok Bot (through an export prompt, since Grok Bot "has no export button") or ChatGPT.

## When To Pick It

- You want several agents with separate jobs that work in the same chat, check each other and pass work along, on infrastructure you control.
- The work needs a real computer and browser: the bot can sign in to sites, use a desktop, and let you take over the screen.
- You want to message the bots from where you already are. The chat-app guide covers Microsoft Teams, Slack, Telegram, WhatsApp, iMessage and SMS, and Feishu/Lark; replies come back to the same app and show in the same conversation.
- You want approvals that are not all-or-nothing. **Auto** lets an approval model pass on-task actions and ask about the rest; **Always allow** and **Block** rules, per-space overrides and a spending limit sit on top.
- You share it with a team. Accounts sign up against an operator allowlist, spaces keep chats, memory, computers and app connections apart, and an audit log records "which bot or person took an action, what was approved and by whom". Recording is always on.
- You want to choose and change the model, including a local one, per bot or per routine.

## When Not To Pick It

- **You want a small thing to run on a laptop.** The source install needs Node.js 24, pnpm 12, Docker and a set of generated secrets; the server guide starts at a VPS with 2 vCPUs and 4 GB of RAM. The Docker-free desktop path is limited to Apple silicon Macs on macOS 26 or later.
- You need isolation between bots on one computer. The runtime doc: Team Computer folders "are not security boundaries: every Team bot can access the full Team workspace"; "The computer container is the security boundary." Use Private Computers or separate computers when bots must not see each other's files.
- You run it on a cloud VM and leave the defaults. `SANDBOX_COMPUTER_EGRESS` defaults to `auto`, which "can allow access to cloud metadata and internal networks"; the docs say to choose `restricted` after installing the host rules.
- You switch approvals to **Never ask**. Then "every action runs without waiting. Only Block rules and your spending limit stop one."
- You need stable interfaces. Releases are pre-1.0 and frequent: the server went from v0.5.0 (2026-11-03) to v0.19.0 (2026-12-03) in a month, with v0.18.0 the day before.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Tool use | Very strong | Managed app catalogs, HTTPS MCP, OpenAPI tools, a browser and a full desktop per bot |
| Code execution | Strong | A Linux computer with a terminal per bot or per team, in Docker or on a cloud provider |
| Multi-agent | Very strong | Group chats of 2 to 10 bots, bot-to-bot messages, delegation and subagents, "bots that manage bots" |
| Scheduling | Strong | Routines on a schedule, a watched change, a webhook, an email or a Git event, with run history |
| Human approval | Strong | Auto by default with an approval model, approval cards, allow and block lists, always-ask actions, a spending limit |
| Memory | Medium | Per-bot notes capped at 4 KB by default (`RAKAZO_BOT_MEMORY_MAX_KB`), shared space memory, optional external providers |
| Delivery surfaces | Very strong | Web, desktop, iPhone/iPad, Android, six chat-app integrations, voice and calls |
| Governance | Strong | Apache-2.0, spaces, signup allowlists, an always-on audit log |

## Operating Cost

Low to start if you have Docker: one script (`install-images.sh`) downloads the Compose files, writes `.env` with random secrets and starts the stack at `http://127.0.0.1:5173`, where you create an account and connect a model. The cost grows when you keep it online. Bots stay on only while the backend runs, so the README points to a server, HTTPS in front of port 5173, and the production guide's Caddy and host-hardening steps. Remote computers need each provider's API key, and the Railway notes add that "Railway sandbox usage is metered". Chat apps are configured by the operator per platform. Product analytics are off by default on a self-hosted server ("Product analytics is off by default"); the PostHog adapter is opt-in. Model calls go to whichever provider each person connects.

## Relationship To The Rest Of This Map

Rakazo is the open-source counterpart to [Grok Bot](grok-bot.md): the same "bots as teammates sharing a computer" shape, but on your server and with your model rather than in a vendor cloud with no model picker. In the self-hosted lane it sits closer to [Hermes Agent](hermes-agent.md) and [OpenClaw](openclaw.md) (both of which it can import from) than to [nanobot](nanobot.md) or [NanoClaw](nanoclaw.md): heavier to run, but with a desktop computer per bot, group chats and team accounts built in. Its approval model is closer to [Nod](nod.md), which checks each app action against your request, though Nod is single-owner and puts approval first, while Rakazo is built around several bots and several people. Both run on the [Pi](pi.md) agent runtime.

## Bottom Line

Rakazo is a good fit if you want a standing team of agents that each have a computer, a schedule and their own memory, run on hardware and models you choose, and are reachable from phones and chat apps. It is a full stack to operate, not a single binary. Keep approvals on Ask or Auto, give bots that should not share files their own computers, and set restricted egress before you put it on a cloud VM.

## Sources

- [elie222/rakazo README](https://github.com/elie222/rakazo) · [LICENSE](https://github.com/elie222/rakazo/blob/main/LICENSE) · [CONTRIBUTING](https://github.com/elie222/rakazo/blob/main/CONTRIBUTING.md) · [Releases (v0.19.0, 2026-12-03)](https://github.com/elie222/rakazo/releases) · [`.env.example`](https://github.com/elie222/rakazo/blob/main/.env.example) · [rakazo.com](https://rakazo.com)
- Source defaults: [`approvals.ts`](https://github.com/elie222/rakazo/blob/main/packages/contracts/src/integrations/approvals.ts) · [`account.ts`](https://github.com/elie222/rakazo/blob/main/apps/api/src/routes/account.ts) · [`action-approval.ts`](https://github.com/elie222/rakazo/blob/main/packages/core/src/runs/action-approval.ts)
- Docs: [Approvals](https://github.com/elie222/rakazo/blob/main/docs/approvals.md) · [Memory](https://github.com/elie222/rakazo/blob/main/docs/memory.md) · [Models](https://github.com/elie222/rakazo/blob/main/docs/models.md) · [Self-host models](https://github.com/elie222/rakazo/blob/main/docs/self-host-models.md) · [Chat apps](https://github.com/elie222/rakazo/blob/main/docs/messaging-apps.md) · [Routines](https://github.com/elie222/rakazo/blob/main/docs/routines.md) · [Groups](https://github.com/elie222/rakazo/blob/main/docs/groups.md) · [Spaces](https://github.com/elie222/rakazo/blob/main/docs/spaces.md) · [Computer runtime](https://github.com/elie222/rakazo/blob/main/docs/computer-runtime.md) · [Docker computers](https://github.com/elie222/rakazo/blob/main/docs/self-host-docker-computers.md) · [Audit log](https://github.com/elie222/rakazo/blob/main/docs/self-host-audit-log.md) · [Observability](https://github.com/elie222/rakazo/blob/main/docs/self-host-observability.md) · [Import an agent](https://github.com/elie222/rakazo/blob/main/docs/import-an-agent.md)
