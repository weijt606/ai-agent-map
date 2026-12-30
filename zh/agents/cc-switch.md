# CC Switch

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](cc-switch.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/cc-switch.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：CC Switch 是一个开源桌面应用，管的是你已经装好的那些编码 agent 的配置文件。它负责切换每个 agent 连哪家模型供应商，可以让它们的请求经过本地代理做格式转换和故障转移，还把 MCP 服务器、skill 和提示词文件集中到一处管理。它不是 agent，从不执行任务，只改变你的 agent 把请求发到哪里。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | Jason Young（GitHub `farion1231`；LICENSE 写的是"MIT © Jason Young"）；官网 [ccswitch.io](https://ccswitch.io)，仓库称它为"Only official website" |
| 路线 | 运行时与工具：编码 CLI 的本地配置管理器加供应商路由，最接近单人用的网关 |
| 仓库 | [`farion1231/cc-switch`](https://github.com/farion1231/cc-switch)：MIT，Rust（Tauri 2）加 React 前端，截至 2026-12-03 共 158,975 star（仓库创建于 2025-08-04） |
| 是否开源 | 是（MIT）。贡献方面："Before developing a new feature, please open an issue to discuss the approach first" |
| 形态 | Windows 10+、macOS 12+、Linux（x86_64 或 ARM64，glibc 2.35+，WebKitGTK 4.1）桌面应用，带系统托盘切换器。README 说没有官方 CLI 或无界面版本，推荐社区维护的 CC Switch CLI |
| 管理的工具 | 二十个，README 和源码的 `AppType` 列表一致（`v4.0.65`，2026 年 12 月）：Claude Code、Claude Desktop、Codex、Gemini CLI、Grok Build、OpenCode、OpenClaw、Hermes Agent、Pi、MiniMax Code、Kimi Code、DeepSeek Harness、Antigravity、Oh My Pi、GitHub Copilot CLI、WorkBuddy、CodeBuddy CLI、ZCode、Qoder CLI 和 Step Code |
| 模型与计费 | 没有自己的服务。用你自己的 key、中转账号或官方订阅，从 90 多个供应商预设里选或填自定义端点。本地兼容 OpenAI 的模型服务要走路由模式 |
| 默认安全姿态 | 开箱是**直连**模式：只改写各工具配置里的端点、key 和模型字段，每个文件第一次改写前先备份。本地路由默认关闭，开启后默认监听 `127.0.0.1:15721`；SECURITY.md 提醒，如果你改了地址，它"may be bound to a non-loopback interface"。在路由请求离开本机前遮掉密钥和个人信息的隐私过滤器默认关闭 |
| 最适合 | 在好几个编码 CLI、好几家供应商或中转之间来回切、受够了手改 JSON、TOML、YAML 和 `.env` 文件的开发者 |
| 主要代价 | 它会改写你各个 agent 的配置文件，路由模式下它们的流量依赖这个应用一直开着；README 里有一大段 API 中转服务的赞助区，带推荐链接，源码里不少供应商预设被标成商业合作伙伴 |
| 文档 | [User manual](https://github.com/farion1231/cc-switch/blob/main/docs/user-manual/en/README.md) · [Changelog](https://github.com/farion1231/cc-switch/blob/main/CHANGELOG.md)（在仓库里） |

## 它是什么

README 直接写了它要解决的问题："AI coding tools like Claude Code, Codex, and Gemini CLI each have their own configuration format. Switching API providers means hand-editing JSON, TOML, YAML, or `.env` files, and MCP, Skills, and prompts have to be maintained separately in every tool." 它给的答案是："pick a preset, enter your key, and switch in one click."

它有三种连接模式：

- **直连**：把供应商的端点、key 和模型写进工具自己的配置，工具直接连供应商。Claude Code、Claude Desktop、Codex、Gemini CLI、Grok Build 和 Antigravity 同一时间只有一个生效的供应商。OpenCode、OpenClaw、Hermes、Pi 等是**共存**型工具：多个供应商一起写进去，在工具里自己选。
- **路由**（Claude Code、Claude Desktop、Codex、Gemini CLI、Grok Build 和 Antigravity）：让工具指向本地代理，key 写成占位符 `PROXY_MANAGED`。代理在 Anthropic Messages、OpenAI Chat Completions、OpenAI Responses 和 Gemini Native 之间互转，所以"you can use GPT in Claude Code and Claude in Codex"。除 Claude Desktop 外，每个工具可以配一条带熔断器的故障转移队列。
- **聚合**（Claude Code、Claude Desktop、Codex 和 Antigravity）：把几家供应商的模型放进客户端的同一个模型列表，每个请求发给你选中那个模型的供应商。README 注明聚合"doesn't provide failover"。

围绕这些，它还配了：把服务器同步到各工具的 MCP 面板；skill 安装器（搜 skills.sh、GitHub 仓库或 ZIP 包）；按工具分开的提示词库，负责写 `CLAUDE.md`、`AGENTS.md` 或 `GEMINI.md`；能把供应商、MCP、skill 和提示词一起切换的**项目**；跨工具的会话阅读器；从本地会话日志读出来的用量和额度统计；以及安装、升级各个 CLI 的**应用**页。从 v4.0.47 起，走 WebDAV 或 S3 的云同步可以先在本机加密再上传。

## 什么时候选它

- 你同时用 [Claude Code](claude-code.md)、[Codex](codex.md)、[Gemini CLI](gemini-cli.md)、[Grok Build](grok-build.md)、[OpenCode](opencode.md)、[Pi](pi.md)、[Kimi Code](kimi-code.md)、[DeepSeek Harness](deepseek-harness.md) 等其中两个以上，而且常换供应商。
- 你想让某个 CLI 用另一家的模型，比如在 Claude Code 后面接一个 Chat Completions 端点或本地模型服务。这要走路由模式。
- 你想在一台机器上、不跑服务器，就能在几家供应商或中转之间自动故障转移。
- 你想把 MCP 服务器和 skill 定义一次、推到每个工具，并且看清每个订阅还剩多少额度。

## 什么时候不选它

- 你想要一个 agent。CC Switch 是配置 agent 的，自己不规划、不改代码、不执行任何东西。
- 你需要团队共用的网关，带虚拟 key、按团队的预算和集中日志。这是 [LiteLLM](litellm.md) 的活；CC Switch 是单人桌面应用，项目方不运营任何后端。
- 你只在无界面服务器或 SSH 上工作。没有官方 CLI；README 指向社区版 CC Switch CLI，它支持的数据库版本"sometimes lags behind the desktop app"。
- 你想在一家的客户端里用另一家的订阅。**Accounts (Beta)** 功能能做到，但 README 自己就警告："Using a subscription outside the official client may violate the vendor's terms of service; assess the risk yourself."
- 你希望配置文件别被动。切换会改写它们；在工具里用 `/model` 选的模型"stays in effect until the next switch"，之后会被供应商里保存的模型覆盖。

## 能力形状

| 维度 | 判断 | 说明 |
| --- | --- | --- |
| 供应商切换 | 很强 | 90 多个预设，一键和托盘切换，项目可以整套切换 |
| 协议转换与故障转移 | 强 | 四种 API 格式；每个工具一条带熔断器的故障转移队列（Claude Desktop 除外）；路由只覆盖二十个工具里的六个 |
| 工具覆盖面 | 很强 | README 和源码里都是二十个工具 |
| MCP、skill 与提示词 | 强 | 定义一次、按工具同步；按工具写提示词文件，写之前先把旧内容存回库里 |
| 用量可见性 | 强 | 即使不走路由，也能从本地会话日志读出 token、缓存命中和额度 |
| Agent 能力 | 不是目标 | 不执行任务 |
| 无界面与团队使用 | 弱 | 只有桌面端；没有多用户模型 |

## 使用代价

起步低：macOS 上 `brew install --cask cc-switch`（已签名并经 Apple 公证），Windows 上 MSI 或便携 ZIP，Linux 上 `.deb`、`.rpm` 或 AppImage。首次启动会把现有的 Claude Code、Codex、Gemini CLI、Grok Build 和 Antigravity 配置导入成一个叫 `default` 的供应商，随时能切回去。它保存的所有东西都在 `~/.cc-switch/`：一个 SQLite 数据库，存供应商、MCP、提示词、skill 和用量记录；已登录账号的 OAuth 凭据文件；每天一次的备份（保留最近 10 份）；以及 `backups/live-first-write/` 下的原始配置文件。不设加密密钥时，云同步按明文上传这个数据库。持续的成本来自路由模式：工具的配置这时指向 `127.0.0.1`，所以应用得一直开着（退出时会先把直连供应商写回去）；模型变了的话，Codex、Gemini CLI 和 Grok Build 可能要重启；WSL2 要切到 mirrored 网络才能连上代理。README 和 SECURITY.md 都没有描述遥测；SECURITY.md 说"no project-operated cloud backend"，应用会拉取模型定价数据和供应商头像。发版很勤：v4.0.45 到 v4.0.47 在 2026-11-29 到 2026-12-02 之间发出。

## 和本地图其他条目的关系

CC Switch 和 [LiteLLM](litellm.md) 同在运行时这一层，但站在两头。LiteLLM 是你为团队部署、挡在许多应用前面的服务器；CC Switch 是给一个开发者用的桌面应用，主要工作是改写每个 CLI 自己的配置，代理只是可选项。它和 [T3 Code](t3-code.md)、[Orca](orca.md)、[Paseo](paseo.md) 这类在 thread 和 worktree 里跑 agent 的控制面不冲突。CC Switch 只决定这些 agent 连到哪家供应商，两类工具可以一起用。它的 MCP 和 skill 同步，和 [Superpowers](superpowers.md)、[gstack](gstack.md) 这类 skill 框架的分发方式有交集，但它只负责安装，不改变它们怎么工作。想在每个 harness 前面加审批和花费策略，看 [Omnigent](omnigent.md)。

## 结论

如果你在自己的机器上用好几个编码 CLI 对接好几家供应商，CC Switch 是很实用的选择：一键切换供应商，转换格式让一个 CLI 用上另一家的模型，在中转之间故障转移，并让 MCP、skill 和提示词保持同步。它不是 agent，也不是团队网关。要记住：它会改写你各个 agent 的配置文件；路由模式让这个应用进入请求链路；供应商列表和 README 有一部分是商业中转赞助方塑造的，选哪家要自己判断。

## 来源

- [farion1231/cc-switch README](https://github.com/farion1231/cc-switch) · [中文 README](https://github.com/farion1231/cc-switch/blob/main/README_ZH.md) · [LICENSE (MIT)](https://github.com/farion1231/cc-switch/blob/main/LICENSE) · [SECURITY.md](https://github.com/farion1231/cc-switch/blob/main/SECURITY.md) · [Releases（v4.0.65，2026-12-29）](https://github.com/farion1231/cc-switch/releases) · [v4.0.47 发布说明](https://github.com/farion1231/cc-switch/blob/main/docs/release-notes/v4.0.47-en.md) · [CHANGELOG](https://github.com/farion1231/cc-switch/blob/main/CHANGELOG.md) · [ccswitch.io](https://ccswitch.io)
- 源码：[`app_config.rs`](https://github.com/farion1231/cc-switch/blob/main/src-tauri/src/app_config.rs)（`AppType` 列表）· [`database/schema.rs`](https://github.com/farion1231/cc-switch/blob/main/src-tauri/src/database/schema.rs)（代理默认值：`proxy_enabled` 0，`listen_address` `127.0.0.1`，`listen_port` 15721）· [`proxy/privacy_filter/mod.rs`](https://github.com/farion1231/cc-switch/blob/main/src-tauri/src/proxy/privacy_filter/mod.rs) · [`claudeProviderPresets.ts`](https://github.com/farion1231/cc-switch/blob/main/src/config/claudeProviderPresets.ts)（`isPartner` 标记）
- 文档：[User manual](https://github.com/farion1231/cc-switch/blob/main/docs/user-manual/en/README.md) · [Using GPT in Claude Code](https://github.com/farion1231/cc-switch/blob/main/docs/guides/claude-codex-routing-guide-en.md) · [DeepSeek Harness 接入](https://github.com/farion1231/cc-switch/blob/main/docs/deepseek-harness-integration-zh.md)
- GitHub API（`gh api repos/farion1231/cc-switch`），2026-12-03 读取：star、许可证、创建日期、未归档、默认分支 `main`
