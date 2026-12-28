# nanobot

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/nanobot.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](nanobot.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: nanobot is a self-hosted personal agent from HKU's Data Intelligence Lab that runs as one local gateway and meets you in a browser, a terminal or a chat app. It remembers preferences, runs scheduled automations and delegates to subagents. Its README pitches a fast workspace built around "a single lightweight Python gateway" and a WebUI.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | HKUDS (Data Intelligence Lab@HKU). The LICENSE names "Xubin Ren and the nanobot contributors" |
| Route | Self-hosted / local runtime |
| Repository | [`HKUDS/nanobot`](https://github.com/HKUDS/nanobot): MIT, Python, 50,167 stars as of 2026-11-18 (repo created 2026-02-01) |
| Open source | Yes (MIT). Issues are open to everyone; "Pull requests are limited to repository collaborators" |
| Form factor | A Python gateway with a bundled WebUI, a native TUI, chat-app channels and a Python SDK; PyPI package `nanobot-ai` |
| Models and billing | Bring your own provider or local server; nanobot does not come with a model account. OpenAI-compatible APIs, Ollama, vLLM, and OAuth sign-in for some providers |
| Default model | Nothing usable until you add a provider credential; the docs say to save a preset in **Settings → Models**. The config schema's built-in default is `anthropic/claude-opus-4-5` with provider `auto` |
| Best for | One person, or a small trusted group, who wants a personal agent on their own machine or server, reachable from chat apps, with memory and schedules |
| Main cost | The default file boundary is application-level, not an OS sandbox, and there is no per-action approval step; you set up the shell sandbox and channel allowlists yourself |
| Docs | [nanobot.wiki](https://nanobot.wiki) (released version) · [repo docs](https://github.com/HKUDS/nanobot/tree/main/docs) (current source; the README "tracks `main`", so some features below may be newer than v0.5.1) |

## What It Is

The README opens with: *"A fast, self-hosted workspace for getting real work done with AI models"*, used from a browser, a terminal or chat apps. (Until v0.4.1 it called itself an "ultra-lightweight" personal agent framework.) Architecturally it is one Python gateway that runs the agent and holds its sessions, tools and memory. The WebUI, TUI and chat apps all share it.

Around that loop it puts:

- **Tools**: file read/write/edit, shell, web search and fetch with SSRF checks, MCP servers, cron, image generation, and subagents. Apps, Skills and Agent Plugins add more.
- **Memory** in four layers: the active conversation; summaries of older turns in `memory/history.jsonl`; core files (`SOUL.md`, `USER.md`, `memory/MEMORY.md`) loaded into every conversation; and a wiki in `memory/wiki/` that the agent opens when it needs a page. There is no ranked or embedding search over older notes; the agent follows links or searches the text. **Dream** reviews new summaries and updates the core files and the wiki. It is enabled by default and runs every 2 hours (`intervalH: 2`) while the gateway runs.
- **Automations**: reminders and scheduled tasks on a cron service, local triggers that let a script start a saved task, and a built-in `heartbeat` job (on by default) that works through `HEARTBEAT.md`.
- **Subagents**: delegated tasks that stay attached to the conversation that started them, four at a time by default (`maxConcurrentSubagents: 4`).
- **Long-horizon goals**: `/goal` starts a sustained goal. Active goals "can exceed the ordinary iteration limit and consume more model tokens"; you can stop the work or cancel the goal.

## When To Pick It

- You want one agent you can message from many places. v0.5.1 ships 18 channel packages besides the WebUI's WebSocket (`main` has since dropped one, Mochat), including Telegram, Discord, Slack, WhatsApp, WeChat, Feishu, DingTalk, QQ, Matrix, Mattermost, Signal, Email, Microsoft Teams and Linear.
- You want memory that consolidates on its own and that you can inspect. Dream writes to files in the workspace, `/dream-log` shows what changed, and `/dream-restore` rolls it back.
- You want background work: nanobot has sustained goals and scheduled automations, and `nanobot gateway --background` keeps channels and automations running after clients close.
- You want to embed the same agent in your own code through the Python SDK.
- You want to choose the model freely, including a local one.

## When Not To Pick It

- **You need an approval step before risky actions.** Access is set per topic (**Workspace only** or **Full access**) and per channel sender (pairing and `allowFrom`), but the docs describe no per-action approval card. `/stop` interrupts work, but "it does not undo file changes already made".
- You expect isolation by default. Since v0.5.0 (2026-12-07), setup turns on `tools.restrictToWorkspace` for new profiles, but the docs say this "is not an OS sandbox". Existing configs that never set it stay unrestricted, and `tools.exec.sandbox` is still empty by default. The docs tell production deployments to set both, and note that Windows "runs commands without OS sandboxing" and "Neither backend restricts network access."
- You need separate memory per client or user inside one instance. Topics and projects do not create separate long-term memory; the docs say to run separate instances.
- You want to contribute code without being a collaborator.
- You want a team platform with roles and audit. The WebUI "is an admin workbench for one nanobot instance", with no per-user accounts or private topics.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Delivery surfaces | Very strong | WebUI (desktop and mobile), native TUI, 18 chat channels, Python SDK |
| Scheduling | Strong | Cron reminders, scheduled automations, local triggers, heartbeat on by default; missed times are not replayed after a restart |
| Memory | Medium | Session summaries, core files loaded every time and a wiki, kept up by Dream (on by default, editable as files); no ranked search over older notes |
| Tool use | Strong | Files, shell, web, MCP, image generation, Apps, Skills and Agent Plugins |
| Multi-agent | Medium | Subagents per conversation, four concurrent by default; interrupted tasks are not resumed automatically |
| Human approval | Weak | Channel pairing and access modes, no per-action approval |
| Governance | Medium | MIT and open issues, but PRs limited to collaborators |

## Operating Cost

Low to start: one installer command (`curl … install.sh | sh`) or `uv tool install nanobot-ai`, then `nanobot webui` and a model preset. The first-run WebUI binds to localhost and uses a login link that the docs tell you to keep private. The cost grows when you keep it online. Background mode does not restart after a reboot or crash, so the docs point to an OS-managed service (Docker Compose, Linux services, macOS LaunchAgent). Exposing it to chat apps means setting allowlists per platform. Slack and Mattermost DMs "are open by default", and `allowFrom: ["*"]` "allows anyone who can reach that channel to talk to the bot." A one-click Render Blueprint exists; it asks for `ANTHROPIC_API_KEY` and a `NANOBOT_WEB_TOKEN`.

## Relationship To The Rest Of This Map

nanobot sits in the same self-hosted lane as [Hermes Agent](hermes-agent.md), [OpenClaw](openclaw.md) and [Mercury Agent](mercury-agent.md): one runtime you own, many chat surfaces, memory and schedules. Within that lane its distinguishing claim is one lightweight gateway with a polished WebUI, and its weak spot is the approval layer, which [Mercury Agent](mercury-agent.md) puts at the centre. Against [DeerFlow](deer-flow.md), nanobot is a personal agent for one owner; DeerFlow is a multi-user harness with sub-agent batches, sandbox containers and an optional approval policy.

## Bottom Line

nanobot is a good fit if you want a personal agent that lives on your machine or server, answers in the chat apps you already use, and keeps its memory in files you can read. The defaults are built for a single trusted owner: an application-level workspace boundary, no per-action approvals, and a WebUI that is an admin console. Turn on the shell sandbox and channel allowlists before you let anyone else talk to it.

## Sources

- [HKUDS/nanobot README](https://github.com/HKUDS/nanobot) · [LICENSE](https://github.com/HKUDS/nanobot/blob/main/LICENSE) · [Releases (v0.5.1, Dec 14 2026)](https://github.com/HKUDS/nanobot/releases) · [config schema](https://github.com/HKUDS/nanobot/blob/main/nanobot/config/schema.py)
- Docs: [Concepts](https://github.com/HKUDS/nanobot/blob/main/docs/concepts.md) · [Configuration](https://github.com/HKUDS/nanobot/blob/main/docs/configuration.md) · [Memory](https://github.com/HKUDS/nanobot/blob/main/docs/memory.md) · [Automations](https://github.com/HKUDS/nanobot/blob/main/docs/automations.md) · [Chat Apps](https://github.com/HKUDS/nanobot/blob/main/docs/chat-apps.md) · [WebUI](https://github.com/HKUDS/nanobot/blob/main/docs/webui.md) · [Providers](https://github.com/HKUDS/nanobot/blob/main/docs/providers.md) · [Deployment](https://github.com/HKUDS/nanobot/blob/main/docs/deployment.md) · [nanobot.wiki](https://nanobot.wiki)
