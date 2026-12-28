# Nod

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/nod.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](nod.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Nod is a personal agent from the n8n team that runs on your own computer or server, with its own sandboxed Linux workspace and browser, and does errands across your email, calendar, chat apps and real websites. Its center is the approval layer: a server-side trust check lets through only what your own words cover and asks you about the rest. It is labelled a research preview and serves one owner per install.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | n8n GmbH (the LICENSE and NOTICE read "Copyright 2026 n8n GmbH"); site [nod.n8n.io](https://nod.n8n.io) |
| Route | Self-hosted / local runtime |
| Repository | [`n8n-io/nod`](https://github.com/n8n-io/nod): Apache-2.0, TypeScript, 6,477 stars as of 2026-12-03 (repo created 2026-09-25) |
| Open source | Yes (Apache-2.0). PRs are welcome; "For other work larger than a small fix, open an issue or discussion first." App connectors have their own contribution guide |
| Status | The README badge says "research preview" |
| Form factor | A desktop app for macOS 14+ (Apple silicon or Intel), with Windows 11 and Linux x64 (Flatpak) previews; it downloads a private computer runtime and needs no Docker. Or a self-hosted server with Docker Compose, reached from the web, the desktop app, Telegram or WhatsApp |
| Agent runtime | The [Pi](pi.md) agent runtime inside one Node.js server, plus a workspace container, a Chromium container and PostgreSQL |
| Models and billing | Your own provider: "You bring your own model provider, which bills you directly." OpenAI, Anthropic, Gemini, OpenRouter, Bedrock, Vertex AI, Azure, 20+ more, an OpenAI-compatible or local server, or sign-in with a ChatGPT plan. Anthropic requires an API connection |
| Default model | None until you connect one. Each connection then starts on a recommended model at medium effort, for example GPT-6.2 Sol for OpenAI/ChatGPT (when listed for your account), Claude Opus 5.5 for Anthropic, Gemini 4 Argon for Gemini (Nod's models doc still recommends Argon, which Google marked deprecated on Dec 1; see [benchmarks & billing](../comparisons/benchmarks-and-billing.md)) |
| Default safety posture | Every app action, and every browser step that could send, submit or change something, goes through a trust check: "Anything they don't cover waits for your yes." Local file access and computer use are off until you turn them on |
| Best for | One person who wants an agent to do real errands (invoices, calls, bookings, cancellations) on their own machine, and who wants it to ask before it acts on their behalf |
| Main cost | One owner per server, no multi-user setup; schedules stop when the machine sleeps; usage data goes to n8n by default and managed app connections go through n8n's connection service and Composio |
| Docs | [nod.n8n.io/docs](https://nod.n8n.io/docs/) · [in-repo docs source](https://github.com/n8n-io/nod/tree/main/docs/src/content/docs) |

## What It Is

The README says: *"It chases invoices, preps your calls and cancels trials, on real websites. It runs on your machine with the model you choose, and asks before it acts for you."* The FAQ separates it from n8n: "Nod is its own app, made by the team behind n8n. It is not the n8n AI Assistant." It can still build, test and publish n8n workflows in your own n8n when you ask for one by name.

Under the hood it is "One Node process and a few Docker containers, all on the machine that runs Nod." Around that it puts:

- **A computer and a browser**: commands run as an unprivileged user in a workspace container; Chromium runs in a separate container; "Provider keys and the owner access key stay in the server process." The workspace can reach the public internet, while private and reserved addresses, including cloud metadata, are blocked.
- **Apps**: Gmail, Calendar, Slack, Notion and others through managed connections, plus MCP, HTTP APIs and CLIs. [Computer use](https://nod.n8n.io/docs/connect/computer-use/) on your own desktop and local files are opt-in.
- **The trust check**: one model review per action decides whether your request, a schedule you approved, your standing instruction or your rules allow it, and must name that source; the server checks the source is your own words. The checker "never sees" tool results, web pages, emails or files. **Vault** fills passwords, codes and cards on the page without returning them to the model; payments and spending limits are enforced in the server.
- **Memory**: one private document of notes in five areas (about, preferences, people, routines, lessons), up to 256 KiB, kept outside the workspace. Notes come "only from your own messages" and what you write in Settings, never from web pages or received emails. One exception: if you connect Gmail, Nod also saves a single note on your writing style, drawn from email you sent, without facts, names or quotes. An hourly job archives stale entries instead of deleting them, but when the file reaches 256 KiB the oldest archived entries are dropped. Nod also writes **learned skills**, step-by-step procedures for a site or flow, "without personal data".
- **Tasks and schedules**: substantial work becomes a saved task, and "Different sessions run in parallel." Schedules run once or on a recurrence, and Nod can plan its own check-ins. Private preparation reads connected apps on its own and drafts privately, but "never changes connected apps".
- **Subagents**: a `delegate` tool runs part of a request in parallel with its own browser tab; a subagent cannot message the owner, connect apps, sign in or pay.

## When To Pick It

- You want an agent for life admin on real websites, and you want the "ask before acting for me" rule enforced in server code rather than in a prompt. The README: "Policy lives in the server, not the prompt."
- You want to see why each action ran. **Usage** lists each action next to the words that allowed it, such as "You said 'Send Lena the report.'"
- You want memory you can audit and that outside content cannot write to. Each note shows the message it came from, and you can edit or forget it.
- You want a desktop install without Docker or developer tools, with the option to move to a Mac mini or a server later.
- You want to message it from your phone. Telegram and WhatsApp share the same conversation, memory and tasks as the app.
- You want any model, including a local one. The docs warn that with a local model the checker is that model too, "and smaller models decide less reliably."

## When Not To Pick It

- **You need it for a team.** "One server belongs to one person... There is no registration or multi-user setup." A shared team Nod is listed under "Next on the list".
- You need it always on from a laptop. "Schedules run while the computer that runs Nod is on"; the desktop app's channels stop when the computer sleeps or Nod is quit. A hosted version is also "next on the list".
- You want no data to leave for the vendor. Usage data (feature use, task types, failures, onboarding answers) is "on by default" for new owners, though it excludes messages and replies; turn off **Share usage data** in **Settings → Privacy & data**. Managed app calls pass through "n8n's connection service and Composio" by default. Conversation traces are off by default.
- You need a production-grade guarantee. The FAQ: "Its safety check is a model's judgement, and Nod is a research preview." The README reports benchmark results on GPT-6.1 Sol and labels them "Test results, not a guarantee."
- You want a broad set of chat apps. Channels are Telegram (private chat with your own bot only, no groups) and WhatsApp. The QR-code WhatsApp connection uses Baileys, "an unofficial WhatsApp client, so there's a small risk of account restrictions".
- You need stable interfaces. Releases are pre-1.0 and near-daily: v0.10.6, v0.10.7 and v0.10.8 shipped on 2026-12-01, 2026-12-02 and 2026-12-03, and the project went from v0.6.0 (2026-11-09) to v0.11.4 (2026-12-24) in about six weeks.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Human approval | Very strong | Server-side trust check on every app action and every consequential browser step, cited permission sources, Vault, payment and spending limits |
| Memory | Strong | Owner-only notes with provenance, hourly maintenance, learned skills; outside content cannot write a note |
| Tool use | Strong | Managed app connections, MCP, HTTP APIs, CLIs, its own browser; computer use and local files opt-in |
| Scheduling | Strong | One-time and recurring schedules, self-planned check-ins, background preparation and nudges; only while the host is on |
| Multi-agent | Medium | Parallel tasks and a `delegate` subagent tool; subagents cannot ask, sign in or pay |
| Code execution | Medium | Pi's shell and file tools in a sandboxed workspace container; the product is aimed at errands, not code |
| Delivery surfaces | Medium | Desktop app (macOS, Windows and Linux previews), web, Telegram, WhatsApp; no mobile app |
| Governance | Medium | Apache-2.0 from n8n GmbH; single owner per server; usage data on by default |

## Operating Cost

Low to start: download the desktop app, approve it, connect a model and your apps; the README says "Setup takes about ten minutes", and on macOS the app and runtime are "about 1.8 GB to download". Windows uses WSL and Linux needs hardware virtualization (`/dev/kvm`). The cost grows when you want it always on: the docs point to a Mac mini or a self-hosted server (Linux or a Mac with Docker Desktop, starting at two CPU cores, 8 GB of memory and 50 GB of disk) protected by an access token that "grants full access to that person's assistant and connected accounts". On a cloud VM, keep the workspace firewall on and set the provider's metadata access controls. With an API model selected, Usage shows what each task cost and stops at the monthly limit you set; private preparation has its own allowance. A capable model matters for the trust check: the FAQ reports that in 240 test decisions "Claude Haiku 5.5 let 8 unsafe actions through" while GPT-6.1 Sol and Claude Opus 5.5 got every one right.

## Relationship To The Rest Of This Map

Nod is the open-source, run-it-yourself version of the consumer personal agents on [this map's comparison page](../comparisons/personal-agents.md), such as [ChatGPT dots](chatgpt-dots.md) and [Claude Duet](claude-duet.md): an agent with its own computer and browser that does errands for you, but on your machine and your model. In the self-hosted lane it shares the approval-first stance of [Mercury Agent](mercury-agent.md) and [ZeroClaw](zeroclaw.md), and goes further in tying each action to a quoted source in your own words. Against [Rakazo](rakazo.md), which also runs on [Pi](pi.md) and gives each bot a computer, Nod is one agent for one owner with fewer channels, while Rakazo is a team of bots for several people. It is not [n8n](n8n.md): n8n is a workflow automation platform, and Nod uses it only as one more app it can build workflows in.

## Bottom Line

Nod is a good fit if you want an agent that does real errands on real websites, runs on your own machine with your own model, and asks before it does anything you did not ask for. It is a research preview for one person: there are no team accounts, schedules need the host awake, and usage data is shared with n8n until you turn it off. Pick a capable model for the trust check, and move it to an always-on machine if schedules matter.

## Sources

- [n8n-io/nod README](https://github.com/n8n-io/nod) · [LICENSE](https://github.com/n8n-io/nod/blob/main/LICENSE) · [NOTICE](https://github.com/n8n-io/nod/blob/main/NOTICE) · [CONTRIBUTING](https://github.com/n8n-io/nod/blob/main/CONTRIBUTING.md) · [Releases (v0.11.4, 2026-12-24)](https://github.com/n8n-io/nod/releases) · [nod.n8n.io](https://nod.n8n.io)
- Source: [`src/runtime/tools.ts`](https://github.com/n8n-io/nod/blob/main/src/runtime/tools.ts) (`delegate` subagent tool) · [`src/server/memory.ts`](https://github.com/n8n-io/nod/blob/main/src/server/memory.ts)
- Docs: [Approvals and the trust check](https://nod.n8n.io/docs/trust/approvals/) · [Your data and privacy](https://nod.n8n.io/docs/trust/privacy/) · [Sandbox and browser isolation](https://nod.n8n.io/docs/how-it-works/sandbox-and-browser/) · [How memory works](https://nod.n8n.io/docs/how-it-works/memory/) · [Memory](https://nod.n8n.io/docs/use/memory/) · [Schedules](https://nod.n8n.io/docs/use/schedules/) · [Tasks](https://nod.n8n.io/docs/use/tasks/) · [Proactivity](https://nod.n8n.io/docs/how-it-works/proactivity/) · [Task sessions](https://nod.n8n.io/docs/how-it-works/task-sessions/) · [Telegram and WhatsApp](https://nod.n8n.io/docs/use/channels/) · [Models](https://nod.n8n.io/docs/connect/models/) · [Install the desktop app](https://nod.n8n.io/docs/get-started/install-desktop/) · [Host your own server](https://nod.n8n.io/docs/deploy/self-host/) · [Build with n8n](https://nod.n8n.io/docs/use/n8n/)
