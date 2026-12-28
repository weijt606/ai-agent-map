# Nod

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](nod.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/nod.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：Nod 是 n8n 团队出的个人 agent，跑在你自己的电脑或服务器上，自带一个沙箱化的 Linux 工作区和浏览器，在你的邮箱、日历、聊天应用和真实网站之间跑腿办事。它的重心是审批层：服务端的信任检查只放行你自己的话覆盖到的操作，其余的都先问你。它标着研究预览（research preview），一个安装只服务一个主人。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | n8n GmbH（LICENSE 和 NOTICE 写的是"Copyright 2026 n8n GmbH"）；官网 [nod.n8n.io](https://nod.n8n.io) |
| 路线 | 自托管 / 本地 runtime |
| 仓库 | [`n8n-io/nod`](https://github.com/n8n-io/nod)：Apache-2.0，TypeScript，截至 2026-12-03 共 6,477 star（仓库创建于 2026-09-25） |
| 是否开源 | 是（Apache-2.0）。欢迎 PR；"For other work larger than a small fix, open an issue or discussion first."应用连接器有单独的贡献指南 |
| 状态 | README 徽章写的是"research preview" |
| 形态 | 桌面 App，支持 macOS 14 及以上（Apple 芯片或 Intel），Windows 11 和 Linux x64（Flatpak）为预览版；App 会下载一个私有的电脑 runtime，不需要 Docker。或者用 Docker Compose 自托管服务端，从网页、桌面 App、Telegram 或 WhatsApp 访问 |
| Agent runtime | 一个 Node.js 服务端里跑 [Pi](pi.md) agent runtime，外加一个工作区容器、一个 Chromium 容器和 PostgreSQL |
| 模型与计费 | 用你自己的服务商："You bring your own model provider, which bills you directly."支持 OpenAI、Anthropic、Gemini、OpenRouter、Bedrock、Vertex AI、Azure 和另外 20 多家，兼容 OpenAI 的服务或本地模型，也可以用 ChatGPT 套餐登录。Anthropic 必须走 API 连接 |
| 默认模型 | 连上模型之前没有。每个连接会从一个推荐模型、medium 推理强度开始，例如 OpenAI/ChatGPT 是 GPT-6.2 Sol（账号可用时），Anthropic 是 Claude Opus 5.5，Gemini 是 Gemini 4 Argon（Nod 的模型文档仍推荐 Argon，而 Google 已在 12 月 1 日把它标为弃用，见[基准与计费](../comparisons/benchmarks-and-billing.md)） |
| 默认安全姿态 | 每个应用操作，以及每个可能发送、提交或修改东西的浏览器步骤，都要过信任检查："Anything they don't cover waits for your yes."本地文件访问和 computer use 默认关闭，要你自己打开 |
| 最适合 | 想让 agent 在自己电脑上真正跑腿办事（催发票、准备通话、订位、退订试用），并希望它在替你出手前先问你的个人 |
| 主要代价 | 一台服务器只属于一个人，没有多用户；电脑睡眠时定时任务就停；使用数据默认发给 n8n，托管的应用连接默认经过 n8n 的连接服务和 Composio |
| 文档 | [nod.n8n.io/docs](https://nod.n8n.io/docs/) · [仓库内文档源码](https://github.com/n8n-io/nod/tree/main/docs/src/content/docs) |

## 它是什么

README 这样写：*"It chases invoices, preps your calls and cancels trials, on real websites. It runs on your machine with the model you choose, and asks before it acts for you."* FAQ 把它和 n8n 分开："Nod is its own app, made by the team behind n8n. It is not the n8n AI Assistant."不过你点名要求时，它可以在你自己的 n8n 里搭建、测试并发布 workflow。

底层是"One Node process and a few Docker containers, all on the machine that runs Nod."围绕它配了：

- **一台电脑和一个浏览器**：命令以非特权用户在工作区容器里运行；Chromium 在另一个容器里；"Provider keys and the owner access key stay in the server process."工作区能访问公网，但私有和保留地址（包括云元数据）会被拦截。
- **应用**：通过托管连接接 Gmail、Calendar、Slack、Notion 等，也支持 MCP、HTTP API 和 CLI。对你自己桌面的 [computer use](https://nod.n8n.io/docs/connect/computer-use/) 和本地文件都需要主动开启。
- **信任检查**：每个操作由一次模型审查判断它是否被你的请求、你批准过的定时任务、你的常设指令或你的规则所允许，并且必须说出依据；服务端再核对这个依据确实是你本人的话。检查器"never sees"工具结果、网页、邮件或文件。**Vault** 在页面上代填密码、验证码和银行卡，不把值返回给模型；付款和花费上限在服务端执行。
- **记忆**：一份私有笔记文档，分五个区（about、preferences、people、routines、lessons），上限 256 KiB，放在工作区之外。笔记"only from your own messages"和你在设置里写的内容，绝不来自网页或收到的邮件。有一个例外：连上 Gmail 后，Nod 会根据你发出的邮件存一条关于写作风格的笔记，不含事实、人名或原句。每小时一次的任务会把过时条目归档而不是删除，但文件达到 256 KiB 时，最早归档的条目会被删掉。Nod 还会写 **learned skills**，也就是针对某个网站或流程的分步操作步骤，"without personal data"。
- **任务和定时**：较大的活会变成一个保存的任务，"Different sessions run in parallel."定时任务可以一次性或循环执行，Nod 也会自己安排回头检查。私下准备会主动读取已连接的应用并私下起草，但"never changes connected apps"。
- **Subagent**：`delegate` 工具把请求的一部分拆出去并行跑，各自带一个浏览器标签页；subagent 不能联系主人、连接应用、登录或付款。

## 什么时候选它

- 你想要一个在真实网站上处理生活杂事的 agent，并希望"替我出手前先问我"这条规则由服务端代码执行，而不是写在提示词里。README："Policy lives in the server, not the prompt."
- 你想看到每个操作为什么会被执行。**Usage** 把每个操作和允许它的那句话列在一起，比如"You said 'Send Lena the report.'"
- 你想要可以审计、外部内容写不进去的记忆。每条笔记都能看到出自哪条消息，可以编辑或让它忘掉。
- 你想要一个不需要 Docker 和开发工具的桌面安装，之后还能搬到 Mac mini 或服务器上。
- 你想用手机给它发消息。Telegram 和 WhatsApp 与 App 共用同一段对话、记忆和任务。
- 你想用任意模型，包括本地模型。文档提醒，用本地模型时检查器也是这个模型，"and smaller models decide less reliably."

## 什么时候不选它

- **你需要给团队用。** "One server belongs to one person... There is no registration or multi-user setup."共享的团队版 Nod 写在"Next on the list"里。
- 你需要笔记本上的它一直在线。"Schedules run while the computer that runs Nod is on"；桌面 App 的聊天渠道在电脑睡眠或退出 Nod 时就停了。托管版也还在"next on the list"。
- 你不希望任何数据流向厂商。使用数据（功能使用、任务类型、失败、引导问卷答案）对新用户"on by default"，但不含你的消息和回复；可以在 **Settings → Privacy & data** 里关掉 **Share usage data**。托管的应用调用默认经过"n8n's connection service and Composio"。对话 trace 默认关闭。
- 你需要生产级的保证。FAQ："Its safety check is a model's judgement, and Nod is a research preview."README 里的基准结果跑在 GPT-6.1 Sol 上，并注明"Test results, not a guarantee."
- 你需要覆盖很多聊天应用。渠道只有 Telegram（只限你和自己 bot 的私聊，不进群）和 WhatsApp。扫码连接 WhatsApp 用的是 Baileys，"an unofficial WhatsApp client, so there's a small risk of account restrictions"。
- 你需要稳定的接口。版本在 1.0 之前，几乎每天一发：v0.10.6、v0.10.7、v0.10.8 分别发布于 2026-12-01、2026-12-02 和 2026-12-03，从 v0.6.0（2026-11-09）到 v0.11.4（2026-12-24）只用了六周多。

## 能力形状

| 维度 | 判断 | 说明 |
| --- | --- | --- |
| 人工审批 | 很强 | 服务端对每个应用操作和每个有后果的浏览器步骤做信任检查，注明许可来源，配 Vault、付款和花费上限 |
| 记忆 | 强 | 只来自主人的笔记并带出处，每小时维护，learned skills；外部内容写不进笔记 |
| 工具调用 | 强 | 托管应用连接、MCP、HTTP API、CLI、自带浏览器；computer use 和本地文件需要主动开启 |
| 定时调度 | 强 | 一次性和循环定时、自己安排的回头检查、后台准备和提醒；只在宿主机开着时运行 |
| 多 agent | 中 | 任务并行，加一个 `delegate` subagent 工具；subagent 不能提问、登录或付款 |
| 代码执行 | 中 | Pi 的 shell 和文件工具跑在沙箱化的工作区容器里；产品面向跑腿办事，不是写代码 |
| 交付面 | 中 | 桌面 App（macOS，Windows 和 Linux 为预览）、网页、Telegram、WhatsApp；没有手机 App |
| 治理 | 中 | n8n GmbH 出品，Apache-2.0；一台服务器一个主人；使用数据默认开启 |

## 使用代价

起步低：下载桌面 App、放行安装、连上模型和应用；README 说"Setup takes about ten minutes"，macOS 上 App 加 runtime"about 1.8 GB to download"。Windows 依赖 WSL，Linux 需要硬件虚拟化（`/dev/kvm`）。想让它一直在线，成本就上来了：文档指向 Mac mini 或自托管服务器（Linux，或装了 Docker Desktop 的 Mac，起步两核 CPU、8 GB 内存、50 GB 磁盘），由一个访问令牌保护，这个令牌"grants full access to that person's assistant and connected accounts"。在云主机上要保持工作区防火墙开启，并配置云厂商的元数据访问控制。选用 API 模型时，Usage 会显示每个任务的花费，到你设定的月度上限就停；私下准备另有一份额度。信任检查对模型能力很敏感：FAQ 说在 240 次测试判断里，"Claude Haiku 5.5 let 8 unsafe actions through"，而 GPT-6.1 Sol 和 Claude Opus 5.5 全部判对。

## 和本地图其他条目的关系

Nod 是本地图[个人 agent 对比页](../comparisons/personal-agents.md)上那些消费级产品（如 [ChatGPT dots](chatgpt-dots.md)、[Claude Duet](claude-duet.md)）的开源、自己跑的版本：同样是有自己电脑和浏览器、替你跑腿的 agent，但跑在你的机器上、用你的模型。在自托管赛道里，它和 [Mercury Agent](mercury-agent.md)、[ZeroClaw](zeroclaw.md) 一样把审批放在前面，而且更进一步，把每个操作都绑定到你原话里的一处引用。和同样跑在 [Pi](pi.md) 上、给每个 bot 一台电脑的 [Rakazo](rakazo.md) 相比，Nod 是一个主人一个 agent、渠道更少，Rakazo 则是给多人用的一支 bot 团队。它也不是 [n8n](n8n.md)：n8n 是工作流自动化平台，Nod 只是把它当成又一个可以在里面搭 workflow 的应用。

## 结论

如果你想要一个在真实网站上办真事、跑在自己机器和模型上、做你没要求的事之前一定先问你的 agent，Nod 很合适。它是给一个人用的研究预览版：没有团队账号，定时任务需要宿主机醒着，使用数据在你关掉之前会发给 n8n。信任检查要配一个能力够强的模型；如果定时任务很重要，就把它搬到一台常开的机器上。

## 来源

- [n8n-io/nod README](https://github.com/n8n-io/nod) · [LICENSE](https://github.com/n8n-io/nod/blob/main/LICENSE) · [NOTICE](https://github.com/n8n-io/nod/blob/main/NOTICE) · [CONTRIBUTING](https://github.com/n8n-io/nod/blob/main/CONTRIBUTING.md) · [Releases（v0.11.4，2026-12-24）](https://github.com/n8n-io/nod/releases) · [nod.n8n.io](https://nod.n8n.io)
- 源码：[`src/runtime/tools.ts`](https://github.com/n8n-io/nod/blob/main/src/runtime/tools.ts)（`delegate` subagent 工具）· [`src/server/memory.ts`](https://github.com/n8n-io/nod/blob/main/src/server/memory.ts)
- 文档：[Approvals and the trust check](https://nod.n8n.io/docs/trust/approvals/) · [Your data and privacy](https://nod.n8n.io/docs/trust/privacy/) · [Sandbox and browser isolation](https://nod.n8n.io/docs/how-it-works/sandbox-and-browser/) · [How memory works](https://nod.n8n.io/docs/how-it-works/memory/) · [Memory](https://nod.n8n.io/docs/use/memory/) · [Schedules](https://nod.n8n.io/docs/use/schedules/) · [Tasks](https://nod.n8n.io/docs/use/tasks/) · [Proactivity](https://nod.n8n.io/docs/how-it-works/proactivity/) · [Task sessions](https://nod.n8n.io/docs/how-it-works/task-sessions/) · [Telegram and WhatsApp](https://nod.n8n.io/docs/use/channels/) · [Models](https://nod.n8n.io/docs/connect/models/) · [Install the desktop app](https://nod.n8n.io/docs/get-started/install-desktop/) · [Host your own server](https://nod.n8n.io/docs/deploy/self-host/) · [Build with n8n](https://nod.n8n.io/docs/use/n8n/)
