# Claude Code Router

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](claude-code-router.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/claude-code-router.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：Claude Code Router（CCR）是一个带桌面控制面板的本地模型网关。你的编码 agent（Claude Code、Codex、OpenCode、Pi、Kimi CLI 等）都指向 `127.0.0.1:3456` 这一个端点，由 CCR 按规则、重试和降级决定每个请求交给哪家服务商、哪个模型、哪份凭据，并记下发生了什么。它是 `musistudio` 的独立项目，不是 Anthropic 的产品；名字虽然叫 Claude Code Router，现在早已不只服务 Claude Code。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | `musistudio`（个人 GitHub 账号；文档站 [ccrdesk.top](https://ccrdesk.top/)）。LICENSE："Copyright (c) 2025 musistudio"。与 Anthropic 无关 |
| 路线 | 运行时与工具：挡在编码 agent 前面的模型网关 / 控制面 |
| 仓库 | [`musistudio/claude-code-router`](https://github.com/musistudio/claude-code-router)：MIT，TypeScript，截至 2026-12-03 共 38,465 star（仓库创建于 2025-02-25） |
| 是否开源 | 是（MIT）。`musistudio` 贡献了 789 个 commit，第二名是 22 个。README 里有一大段赞助商，企业赞助方主要是模型服务商和 API 中转服务 |
| 形态 | macOS、Windows、Linux 的 Electron 桌面应用；npm CLI `@musistudio/claude-code-router`（命令 `ccr`，需 Node.js 22+），带浏览器管理界面；以 Nginx 作入口的 Docker 镜像 |
| Agent | Claude Code（CLI 和 App）、Claude Design、Codex（CLI 和 App）、Grok CLI、Kimi CLI、Kilo Code、OpenCode、Pi、ZCode、WorkBuddy，"and compatible API clients" |
| 服务商 | OpenAI Chat / Responses、Anthropic Messages、Gemini、OpenRouter、DeepSeek、SiliconFlow、Moonshot、Kimi Code、Mistral、Z.AI、百炼以及自定义兼容端点。还能把本机 agent 的登录态（Claude Code OAuth、Codex auth、Kimi CLI、OpenCode、ZCode）导入成服务商 |
| 模型与计费 | 自己不带模型。请求路由到哪家服务商、哪把 key 或哪个导入的登录，就由那一方计费 |
| 默认安全姿态 | 网关和 CLI 管理界面都绑定 `127.0.0.1`（端口 3456 和 3458）。网关要求 CCR 客户端 key，一把都没有时直接返回 `403`；CLI 和 Docker 的管理界面另用一个 token，除非设置 `CCR_WEB_AUTH_TOKEN`，否则随机生成。请求日志默认关闭（`requestLogs: false`）；打开后默认完整记录请求体和响应体。源码里没找到 CCR 自己的遥测 |
| 最适合 | 同时跑好几个编码 agent、想在自己机器上一处统一把它们接到非默认的服务商或模型、做凭据池和故障切换的开发者 |
| 主要代价 | 它会改写请求（见下文），可以接管 agent 自己的配置文件，还提供几项影响面很大的可选功能：系统级 MITM 代理、导入 Chrome cookie、IM 中继。大部分 commit 来自一位维护者 |
| 文档 | [ccrdesk.top](https://ccrdesk.top/)（源文件在仓库的 [`docs/`](https://github.com/musistudio/claude-code-router/tree/main/docs) 下） |

## 它是什么

README："Claude Code Router (CCR) is a local model gateway and control plane for coding agents. It gives [the supported agents] **one stable local endpoint**, while you manage the providers, models, accounts, routing rules, and tools behind it from one place." 链路是 agent → `:3456` 上的 CCR →"Profiles · Routing · Credentials · Tools · Logs"→ 选中的服务商、模型和账号。

v3 这条线（GitHub Releases 从 2026-06-25 的 v3.0.0 开始）和老博客里讲的那个靠配置文件的 router 已经是两样东西。配置现在存在 SQLite 数据库里（`~/.claude-code-router/config.sqlite`），老的 `config.json`"read only once as a migration source"。

主要部件：

- **Agent Config 配置**：每个 agent、每种用途一份启动配置，带默认模型；Claude Code 还能按档位（Fable、Opus、Sonnet、Haiku）分别覆盖。作用范围可选"Only opened from CCR"或"System default"，后者会改 agent 自己的设置文件（Claude Code 是 `~/.claude/settings.json`），并提供 **Restore original settings** 用备份还原。
- **路由**：Claude Code 和 Codex 的内置路由，加上按顺序匹配请求头或请求体字段、改写参数的自定义规则，带重试和降级模型。降级默认关闭。
- **凭据**：单把 key、可轮换的凭据池、导入的 agent 登录，以及可选的账户用量查询。
- **Fusion 和 ToolHub**：Fusion 把"a base model with capability models or tools"组合起来，补上看图、联网搜索或 MCP 工具调用。ToolHub 把多个 MCP server"into one compact entry point"。两者都要你配置后才生效。
- **可观测性**：请求日志，含最终路由到的服务商、模型和凭据，状态、延迟、token 和 agent trace。常规日志只保留"for the current day"。
- **AgentClaw**：把经 CCR 打开的 agent App 中继到 Slack、Discord、Telegram、LINE、微信、企业微信、飞书或钉钉，可以在手机上看输出、"answer permission requests"。默认关闭。

## 什么时候选它

- **你想让 agent 跑在厂商不提供的模型上。** 比如 Claude Code 接 Kimi 或 DeepSeek，Codex 接非 GPT 模型：CCR 负责协议转换；对 Codex，它会把 `apply_patch` 桥接成非 GPT 模型更擅长的函数工具，再把调用改写回原样，"Codex still executes the resulting patch"。
- **你跑好几个 agent，受够了挨个改配置。** 一份服务商列表、一套配置喂给所有 agent；在 Claude Code 里 `/model` 就能看到 CCR 暴露的模型。
- **你想让子 agent 用更便宜或更快的模型。** 给模型写上 **Description** 后，CCR 会把它们注入 Claude Code 的 `Agent` / `Task` 工具描述，派生出来的 agent 可以打上模型标签，CCR 再按标签路由。
- **你常被限流，或者服务商不稳定。** 凭据池、key 轮换、重试和按顺序的降级模型能让请求继续跑。
- **你想看清 agent 到底发了什么。** 每条请求的日志里有最终路由、token、延迟和请求体。

## 什么时候不选它

- **你需要请求原样到达服务商。** CCR 的设计就是改写流量：它会去掉 Claude Code 注入的第一条 `x-anthropic-billing-header` system 消息；设了模型描述时，会往 Claude Code 的工具描述里注入模型列表；还会为 Codex 改写工具形态。上游某个功能如果依赖请求原样，先经 CCR 测一遍。
- **你不确定订阅是否允许第三方客户端使用。** 导入 Claude Code 或 Codex 的登录后，它就变成一个 CCR 服务商（"CCR creates OAuth provider plugins that convert requests to use the Claude Code login state"）。CCR 的文档没有讨论服务商条款，这样用是否被允许，要你自己和服务商确认。
- **你不想让一个工具碰证书或浏览器。** 代理模式会安装 CCR 的 CA，"uses MITM interception to identify and decrypt HTTPS requests"，还可以设成系统代理。Chrome 扩展会把选定域名的 cookie 和 localStorage 导入 CCR 的内置浏览器。两者都要手动打开，但它们和你的服务商 key 在同一个应用里。
- **你需要一个带预算、RBAC 和高可用的团队网关。** CCR 是围绕个人桌面设计的。客户端 key 有过期时间，也能设本地的请求数、token 和图片数上限，Docker 也支持服务器部署；但要做全组织共享的统一管控，看 [LiteLLM](litellm.md)。
- **你需要长期保存的审计日志。** 常规请求日志在本地日期变更后就会被清理。
- **你在意维护者是否分散。** 789 个 commit 出自同一个账号。

## 能力形状

| 维度 | 判断 | 说明 |
| --- | --- | --- |
| 模型路由 | 很强 | Claude Code 和 Codex 内置路由、请求头/请求体规则、参数改写、重试、按顺序降级、子 agent 模型标签 |
| Agent 覆盖面 | 强 | 十个点名 agent 有启动配置，外加任何兼容 API 的客户端 |
| 服务商覆盖面 | 强 | 主流原生协议、大量预设、自定义端点、凭据池、导入的 agent 登录 |
| 工具增强 | 中 | Fusion 看图、联网搜索和 MCP 工具，ToolHub，浏览器自动化；都要手动打开 |
| 可观测性 | 中 | 详细的逐请求日志和 agent trace，只保留当天；默认关闭 |
| 交付面 | 中 | 三个系统的桌面应用、带网页界面的 CLI、Docker、托盘、AgentClaw IM 中继 |
| 人工审批 | 弱 | AgentClaw 把 agent 自己的权限请求转发到 IM；CCR 自己不加审批层 |
| 团队治理 | 弱 | 客户端 key 有过期和本地限额；没有组织、RBAC 或预算模型 |

## 使用代价

起步低：装桌面应用（或 `npm install -g @musistudio/claude-code-router@latest && ccr ui`），添加服务商，启动服务，套用一份 agent 配置，然后看 **Logs** 确认。之后的成本主要在小心使用上。除非确实要对外开放，网关就留在 `127.0.0.1`；文档说绑定 `0.0.0.0` 时要配"CCR client API keys, firewall/private-network controls, and TLS at a reverse proxy"。管理 URL 里带着 `ccr_web_token`，文档要求"treat the full URL as a password"。记得"System default"配置会改 CCR 之外的 agent 设置文件。打开请求日志后，prompt 和回复会完整写到磁盘上，除非把 `requestLogBodyCapture` 改成 `errors` 或 `none`。发版很勤（2026 年 11 月发了三个，v3.1.4 到 v3.1.6）。

## 和本地图其他条目的关系

CCR 和 [LiteLLM](litellm.md) 都夹在 agent 和服务商之间，但面向的人不同。LiteLLM 是给团队用的服务端网关，有虚拟 key、预算和可观测性导出，并不关心调用它的是哪个 agent。CCR 是桌面上的控制面，叫得出每个 agent 的名字：用配置启动它们、改它们的配置文件、适配它们的工具协议、给它们的子 agent 分配模型。[T3 Code](t3-code.md) 和 [Orca](orca.md) 这类编排器并排跑多个 agent，但模型接入交给每个 agent 自己；CCR 管的是下面那一层，可以垫在它们后面。想在各个 harness 前面加审批和花费策略，看 [Omnigent](omnigent.md)。

## 结论

Claude Code Router 是一个本地总开关，适合想让编码 agent 跑在自己选定的模型和账号上、要降级兜底、又想一处看清全貌的人。它文档齐全，网络侧默认也安全（只听回环地址、要客户端 key、管理 token 独立）。但它同时是一个主动改写请求的中间层，主要靠一位维护者撑着；它最强的几项附加功能（MITM 代理、导入浏览器 cookie、IM 中继、复用 agent 的订阅登录）会扩大这一个桌面应用能看到的范围。这些功能要想清楚再开。

## 来源

- [musistudio/claude-code-router README](https://github.com/musistudio/claude-code-router) · [LICENSE](https://github.com/musistudio/claude-code-router/blob/main/LICENSE) · [Releases（v3.1.6，2026-11-21）](https://github.com/musistudio/claude-code-router/releases/tag/v3.1.6) · [ccrdesk.top](https://ccrdesk.top/)
- 文档（源文件在仓库 `docs/src/content/docs/en/` 下，发布在 ccrdesk.top）：[Server](https://ccrdesk.top/en/configuration/server/) · [API keys](https://ccrdesk.top/en/configuration/api-keys/) · [Config database](https://ccrdesk.top/en/configuration/configuration-file/) · [Routing](https://github.com/musistudio/claude-code-router/blob/main/docs/src/content/docs/en/configuration/routing.md) · [Providers](https://ccrdesk.top/en/configuration/providers/) · [Agent profiles](https://ccrdesk.top/en/configuration/profiles/) · [Claude Code profile](https://ccrdesk.top/en/configuration/agents/claude-code/) · [ToolHub](https://ccrdesk.top/en/configuration/toolhub/) · [Observability](https://ccrdesk.top/en/configuration/observability/) · [AgentClaw](https://ccrdesk.top/en/agentclaw/) · [CLI](https://ccrdesk.top/en/guides/cli/) · [Docker](https://ccrdesk.top/en/guides/docker/)
- 源码默认值：[`default-config.ts`](https://github.com/musistudio/claude-code-router/blob/main/packages/core/src/config/default-config.ts) · [`api-key-authorizer.ts`](https://github.com/musistudio/claude-code-router/blob/main/packages/core/src/gateway/auth/api-key-authorizer.ts)
- 仓库元数据（star、许可证、创建日期、贡献者、release 列表）：GitHub API，2026-12-03 读取
