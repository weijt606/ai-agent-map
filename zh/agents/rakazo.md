# Rakazo

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](rakazo.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/rakazo.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：Rakazo 是一支自托管的 AI "bot" 团队，每个 bot 都有自己的记忆、routine、已连接的应用，以及一台带浏览器的 Linux 电脑；你可以从网页、桌面端、手机 App 或聊天应用里找到它们。它自称是 [Grok Bot](grok-bot.md) 的开源替代品，区别在于模型和电脑跑在哪里都由你来选。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | 由 Elie Steinbock 发起（GitHub `elie222`，也是 Inbox Zero 的作者）；官网 [rakazo.com](https://rakazo.com)。LICENSE 里写的是"Copyright 2026 Rakazo contributors" |
| 路线 | 自托管 / 本地 runtime，另有托管实例 `app.rakazo.com` |
| 仓库 | [`elie222/rakazo`](https://github.com/elie222/rakazo)：Apache-2.0，TypeScript，截至 2026-12-03 共 10,914 star（仓库创建于 2026-08-13） |
| 是否开源 | 是（Apache-2.0）。"Contributions are welcome"；CONTRIBUTING 列出了提 PR 前要跑的检查 |
| 形态 | 一个服务端（API、worker、PostgreSQL），用 Docker Compose、Kubernetes、Railway 或 Render 部署；客户端有网页、Electron 桌面端（macOS、Windows、Linux）、iPhone/iPad 和 Android。在 macOS 26 及以上的 Apple 芯片 Mac 上，桌面端可以不装 Docker 直接跑服务端 |
| Agent runtime | [Pi](pi.md) 跑在 API/worker 进程里，电脑 runtime 是分开的（"Pi runs in the API/worker process. It is not installed in, or executed by, E2B"） |
| 模型与计费 | "Any model, with your own keys"：OpenAI、Anthropic、Google、OpenRouter 等的 API key，用 ChatGPT 登录使用 Codex 额度，或者 Ollama、vLLM 这类兼容 OpenAI 的服务。在 rakazo.com 上也可以改用 Rakazo credits |
| 默认模型 | 每个人在 Settings 里选一个 **Main model**，可加备用模型。没有自己连模型的人用部署级模型：`PI_DEFAULT_PROVIDER` 默认是 `openrouter`，模型 `anthropic/claude-haiku-5.5`（`anthropic` 对应 `claude-sonnet-5`，`deepseek` 对应 `deepseek-flash`） |
| 默认安全姿态 | 审批有三档（Ask、Auto、Never ask）。"A space starts in Auto, which asks like Ask until an approval model is available."在 Ask 和 Auto 下，付款、修改 bot 指令、第一次使用你自己的电脑总会弹审批 |
| 最适合 | 想在自己的服务器和模型上，养几个各有电脑、各有日程、能拉群协作的常驻 agent 的个人或小团队 |
| 主要代价 | 要运维一整套多服务栈（Postgres、API、worker、Docker 或云电脑）。同一台 Team Computer 上的 bot 共享文件和浏览器宿主；默认的 Docker 出网设置在云主机上可能访问到云元数据 |
| 文档 | [仓库内文档](https://github.com/elie222/rakazo/tree/main/docs) · [自托管指南](https://github.com/elie222/rakazo/blob/main/docs/self-host.md) |

## 它是什么

README 开头写道：*"Rakazo is an open source, self-hosted alternative to Grok Bot."* 以及 *"Persistent AI teammates with their own memory, routines, apps, and computer. Run it on your own machine, with your own model."* 它还点名自己是 Meta Muse、OpenAI Dots、Instinct、OpenClaw、Hermes Agent 和 Claude Duet 的替代品。

基本单位是 **bot**。每个 bot 身边配了：

- **一台电脑**："A browser, terminal, files, and a full desktop. Watch it work, take control to sign in, and hand it back."每个工作区默认一台 Team Computer，bot 也可以用独享的 Private Computer。电脑可以跑在本地 Docker 里（默认开启），也可以跑在 E2B、Daytona、Boat、CreateOS、Railway 等远程平台上。
- **应用和工具**：通过 Composio 或 Pipedream 目录接 Gmail、Slack、GitHub、Notion、Linear "and thousands more"，也可以加你自己的 HTTPS MCP server 和 OpenAPI 文档。本地 stdio MCP server 默认关闭，要运维方把命令加进白名单才能用。
- **记忆**：每个 bot 把简短笔记索引在 `MEMORY.md` 里，事实变了就改写旧笔记。**Shared memory** 存放空间里所有 bot 都该知道的事。可选的记忆服务（Supermemory、Serenity、Honcho、Hindsight、Mnemoverse）提供按语义召回。
- **Routine**：bot 自己执行的提示词，可以按计划（支持 cron）、在被监视的文件/命令/应用工具发生变化时、由 webhook、由邮件或由 Git 事件触发。
- **协作**：2 到 10 个 bot 的群聊，用 @ 点名；"Each bot keeps its own memory, computer and instructions; the group only shares the conversation."bot 也可以直接给另一个 bot 发消息并拿回答案接着干，README 还列出了"Delegation and subagents"。
- **Pages**：bot 做出来的看板和文档，可以用链接分享。另外内置语音聊天和通话。

它可以从 OpenClaw、Hermes Agent、Grok Bot（靠一段导出提示词，因为 Grok Bot "has no export button"）或 ChatGPT 导入已有的 agent。

## 什么时候选它

- 你想要几个分工不同的 agent，在同一个群里干活、互相检查、互相交接，而且跑在你自己控制的基础设施上。
- 活儿需要一台真正的电脑和浏览器：bot 能登录网站、操作桌面，你也能接管屏幕。
- 你想在常用的地方给 bot 发消息。聊天应用文档覆盖 Microsoft Teams、Slack、Telegram、WhatsApp、iMessage 与短信、飞书/Lark；回复会回到原应用，也显示在同一段对话里。
- 你想要不是"全放或全拦"的审批。**Auto** 让一个审批模型放行贴合任务的操作、其余的来问你；上面还叠着 **Always allow** 和 **Block** 规则、按空间覆盖的设置和花费上限。
- 你要和团队一起用。账号按运维方的白名单注册，空间（space）把对话、记忆、电脑和应用连接隔开，审计日志记录"which bot or person took an action, what was approved and by whom"，记录始终开启。
- 你想按 bot 或按 routine 自由选模型、换模型，包括本地模型。

## 什么时候不选它

- **你想在笔记本上跑个小东西。** 源码安装需要 Node.js 24、pnpm 12、Docker 和一组生成的密钥；服务器指南的起点是一台 2 vCPU、4 GB 内存的 VPS。不用 Docker 的桌面端路径只限 macOS 26 及以上的 Apple 芯片 Mac。
- 你需要同一台电脑上的 bot 互相隔离。runtime 文档写明，Team Computer 里的文件夹"are not security boundaries: every Team bot can access the full Team workspace"；"The computer container is the security boundary."bot 之间不能互看文件时，用 Private Computer 或分开的电脑。
- 你在云主机上跑它却保留默认值。`SANDBOX_COMPUTER_EGRESS` 默认为 `auto`，"can allow access to cloud metadata and internal networks"；文档要求装好主机规则后改成 `restricted`。
- 你把审批切到 **Never ask**。这时"every action runs without waiting. Only Block rules and your spending limit stop one."
- 你需要稳定的接口。版本还在 1.0 之前且发得很密：服务端一个月内从 v0.5.0（2026-11-03）升到 v0.19.0（2026-12-03），前一天刚发过 v0.18.0。

## 能力形状

| 维度 | 判断 | 说明 |
| --- | --- | --- |
| 工具调用 | 很强 | 托管应用目录、HTTPS MCP、OpenAPI 工具，每个 bot 一个浏览器和完整桌面 |
| 代码执行 | 强 | 每个 bot 或每个团队一台带终端的 Linux 电脑，跑在 Docker 或云平台上 |
| 多 agent | 很强 | 2 到 10 个 bot 的群聊、bot 之间互发消息、委派和 subagent、"bots that manage bots" |
| 定时调度 | 强 | routine 可按计划、按监视到的变化、webhook、邮件或 Git 事件触发，带运行记录 |
| 人工审批 | 强 | 默认 Auto，配审批模型、审批卡片、允许/拦截清单、必问操作和花费上限 |
| 记忆 | 中 | 每个 bot 的笔记默认上限 4 KB（`RAKAZO_BOT_MEMORY_MAX_KB`），空间共享记忆，可接外部记忆服务 |
| 交付面 | 很强 | 网页、桌面端、iPhone/iPad、Android、六种聊天应用集成、语音和通话 |
| 治理 | 强 | Apache-2.0、空间隔离、注册白名单、始终开启的审计日志 |

## 使用代价

有 Docker 的话起步低：一个脚本（`install-images.sh`）下载 Compose 文件、生成带随机密钥的 `.env`，在 `http://127.0.0.1:5173` 启动整套服务，你注册账号、连上模型就能用。要长期在线，成本就上来了。只有后端在跑 bot 才在线，所以 README 建议放到服务器上，在 5173 端口前加 HTTPS，并按生产部署指南配置 Caddy 和主机加固。远程电脑需要各平台的 API key，Railway 的说明还提到"Railway sandbox usage is metered"。聊天应用由运维方逐个平台配置。自托管服务器上产品分析默认关闭（"Product analytics is off by default"），PostHog 适配器需要主动开启。模型调用发往每个人自己连接的服务商。

## 和本地图其他条目的关系

Rakazo 是 [Grok Bot](grok-bot.md) 的开源对应物：同样是"bot 当队友、共用一台电脑"的形态，但跑在你的服务器上、用你的模型，而不是在厂商云里、连模型都选不了。在自托管赛道里，它更接近 [Hermes Agent](hermes-agent.md) 和 [OpenClaw](openclaw.md)（这两家它都能导入），而不是 [nanobot](nanobot.md) 或 [NanoClaw](nanoclaw.md)：运维更重，但每个 bot 一台桌面电脑、群聊和团队账号都是内置的。它的审批方式更接近 [Nod](nod.md)，后者也会拿你的请求去核对每个应用操作；不过 Nod 只服务一个主人、审批放在第一位，Rakazo 则围绕多个 bot 和多个人设计。两者都跑在 [Pi](pi.md) agent runtime 上。

## 结论

如果你想要一支常驻的 agent 团队，每个都有电脑、有日程、有自己的记忆，跑在你选的硬件和模型上，并且能从手机和聊天应用里找到，Rakazo 很合适。它是一整套要运维的服务，不是一个单文件。审批保持在 Ask 或 Auto，不该共享文件的 bot 给它们各自的电脑，放到云主机上之前先打开受限出网。

## 来源

- [elie222/rakazo README](https://github.com/elie222/rakazo) · [LICENSE](https://github.com/elie222/rakazo/blob/main/LICENSE) · [CONTRIBUTING](https://github.com/elie222/rakazo/blob/main/CONTRIBUTING.md) · [Releases（v0.19.0，2026-12-03）](https://github.com/elie222/rakazo/releases) · [`.env.example`](https://github.com/elie222/rakazo/blob/main/.env.example) · [rakazo.com](https://rakazo.com)
- 源码默认值：[`approvals.ts`](https://github.com/elie222/rakazo/blob/main/packages/contracts/src/integrations/approvals.ts) · [`account.ts`](https://github.com/elie222/rakazo/blob/main/apps/api/src/routes/account.ts) · [`action-approval.ts`](https://github.com/elie222/rakazo/blob/main/packages/core/src/runs/action-approval.ts)
- 文档：[Approvals](https://github.com/elie222/rakazo/blob/main/docs/approvals.md) · [Memory](https://github.com/elie222/rakazo/blob/main/docs/memory.md) · [Models](https://github.com/elie222/rakazo/blob/main/docs/models.md) · [Self-host models](https://github.com/elie222/rakazo/blob/main/docs/self-host-models.md) · [Chat apps](https://github.com/elie222/rakazo/blob/main/docs/messaging-apps.md) · [Routines](https://github.com/elie222/rakazo/blob/main/docs/routines.md) · [Groups](https://github.com/elie222/rakazo/blob/main/docs/groups.md) · [Spaces](https://github.com/elie222/rakazo/blob/main/docs/spaces.md) · [Computer runtime](https://github.com/elie222/rakazo/blob/main/docs/computer-runtime.md) · [Docker computers](https://github.com/elie222/rakazo/blob/main/docs/self-host-docker-computers.md) · [Audit log](https://github.com/elie222/rakazo/blob/main/docs/self-host-audit-log.md) · [Observability](https://github.com/elie222/rakazo/blob/main/docs/self-host-observability.md) · [Import an agent](https://github.com/elie222/rakazo/blob/main/docs/import-an-agent.md)
