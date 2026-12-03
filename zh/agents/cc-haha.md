# cc-haha

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](cc-haha.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/cc-haha.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：cc-haha（原名"Claude Code Haha"）是一个桌面加手机端的编码 agent 应用，内核是一份改过的 Claude Code 源码。仓库最早的 README 说它是"基于 Claude Code 泄露源码修复的本地可运行版本"，最早的 LICENSE 写明原始代码的版权全部属于 Anthropic。它不是去驱动你装好的 Claude Code，而是自带一份这个内核的构建，再让你把它接到 Claude、ChatGPT、Grok、国内模型 API 或本地模型上。代码现在用的是一份自定义的、禁止商用的源码可用许可。先读来源那一行，再看别的。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | 个人维护者（GitHub `NanmiCoder`；官网 [cchaha.ai](https://cchaha.ai)）。LICENSE 里的版权方是"cc-haha" |
| 路线 | 直接执行（包着自家 Claude Code 衍生内核的桌面 GUI，不是叠在你已装的 Claude Code 之上的一层） |
| 仓库 | [`NanmiCoder/cc-haha`](https://github.com/NanmiCoder/cc-haha)：自定义许可（GitHub 显示为 `NOASSERTION`），TypeScript，截至 2026-12-03 共 15,712 star（仓库创建于 2026-03-31） |
| 来源 | 第一个 commit（2026-03-31）："init: add source code from src.zip"。当天的 README："基于 Claude Code 泄露源码修复的**本地可运行版本**"。2026 年 7 月之前的 LICENSE："based on the Claude Code source code leaked from the Anthropic npm registry on 2026-03-31. All original source code copyrights belong to Anthropic." 现在的文档："cc-haha 的内核就是从 Claude Code 源码修复而来的一份 CLI"。Anthropic 自己的 [`claude-code` LICENSE](https://github.com/anthropics/claude-code/blob/main/LICENSE.md) 写的是"© Anthropic PBC. All rights reserved." |
| 是否开源 | 否。LICENSE 自述是"a custom source-available license, not ... an OSI-approved open-source license"。2026-07-29 以"Copyright (c) 2026 cc-haha"改成 MIT，2026-10-15 又换成 **cc-haha Community Source License 1.0**：非商业和企业内部使用允许；接单、商业交付物、收费定制和商业再分发需要书面授权。现在的 LICENSE 里没有提到 Anthropic |
| 形态 | macOS、Windows、Linux 上的 Electron 桌面应用，内置 CLI（`claude-haha`，别名 `cc-haha`）；Android APK 和 iOS TestFlight 应用；手机浏览器（H5）客户端；可通过 Telegram、飞书、微信、钉钉、WhatsApp、企业微信、QQ 和 Slack 在聊天里操作 |
| 引擎 | 自带的 Claude Code 衍生内核，另外可以通过 ACP 接 Antigravity CLI 作为第二个引擎 |
| 模型与计费 | 用你自己的账号或 key。它"ships without a model"：可以登录 Claude（Pro / Max 或 API 账号）、ChatGPT、Grok 或 DeepSeek；也可以填 DeepSeek、Kimi、智谱 GLM 或其他兼容 Anthropic / OpenAI 协议的服务的 key；或者在本地用 LM Studio、Ollama。README 里挂着第三方 API 中转服务的赞助横幅 |
| 默认模型 | 没有。首次启动时在 **Settings → Providers** 里选 provider 和默认模型 |
| 默认安全姿态 | 新会话默认 **Ask permissions**（桌面端设置 store 里 `permissionMode: 'default'`）："it stops and asks before writing a file or running a risky command." Auto 和 Bypass 模式要先确认一次。例外：源码里，从任务编辑器保存的"每次新开会话"定时任务会带上 `permissionMode: 'bypassPermissions'`。H5 远程访问默认关闭 |
| 最适合 | 想在 GUI 里用 Claude Code 那一套工作流、模型随便换、能在手机和 IM 里审批，并且在个人或内部使用的前提下接受下面这些来源和许可条件的人 |
| 主要代价 | 建立在 Anthropic 的专有源码之上；许可禁止商用；数据和 Claude Code 共用 `~/.claude` 目录；上游运行时的遥测要靠环境变量才关得掉 |
| 文档 | [cchaha.ai](https://cchaha.ai) · [仓库内中文文档](https://github.com/NanmiCoder/cc-haha/tree/main/docs) |

## 它是什么

现在的 README 说它是"**桌面端 Claude Code 工作台**"。入门页对内核讲得更清楚："Claude Code 是 Anthropic 出的命令行编程 Agent，跑在终端里。cc-haha 的内核就是从 Claude Code 源码修复而来的一份 CLI（仓库里叫 `claude-haha`），桌面端是包在它外面的图形界面。" 所以"不用先装 Claude Code"，而权限提示、subagent、Skills、MCP、记忆这些用的都是同一套机制。`src/` 目录还保留着 Claude Code 的结构（`QueryEngine.ts`、`Tool.ts`、`coordinator/`、`memdir/`、一个 `ink/` 终端 UI）。

围绕这个内核，它加了：

- **工作台**：多标签会话、Cmd+K 跨会话搜索、按分支或隔离 worktree 启动、每轮改动的文件列表配语法高亮 diff 和整轮撤销，以及内置浏览器预览。
- **模型自选**：Claude、ChatGPT、Grok 和 DeepSeek 账号登录，国内模型 API 预设，本地 LM Studio 和 Ollama，外加图片生成。
- **多 agent 视图**：可视化的 SubAgent 管理器、**Agent Teams** 工作台（成员、任务、消息流、依赖泳道画布），以及"动态 Workflow 编排"，由模型现写现跑编排脚本。
- **离开工位时**：配对过的手机 App 或手机浏览器可以审批工具调用、回答问题、开新任务、看改动、停止任务，走同一个 Wi-Fi 或 Cloudflare 隧道；八个 IM 里也能做同样的审批。
- **其他**：三个系统上的 Computer Use（Windows 和 Linux 用的是 Vercel Labs 的 Apache-2.0 项目 `agent-desktop`）、ClawHub / SkillHub 技能市场、定时任务、本地模型请求追踪、语音输入、主题和桌面宠物。

## 什么时候选它

- 你想在 GUI 里用 Claude Code 的 agent 循环、工具和记忆，完全不想碰终端。
- 你想让这套循环跑在 Claude 以外的模型上，包括本地模型，又不想自己搭代理。
- 你想在手机上，或者在微信、飞书、钉钉里审批工具调用，而且界面语言对得上（手机 App 目前只有中文）。
- 你的用途是个人、学习、研究或组织内部，并且已经自己掂量过它的来源问题。

## 什么时候不选它

- **你需要干净的来源。** 按它自己的仓库历史，内核来自项目最早的 LICENSE 称为"泄露"、版权归 Anthropic 的 Claude Code 源码，而 Anthropic 给 Claude Code 公布的许可是"All rights reserved"。后来的 MIT 和 Community Source License 都是以"cc-haha"名义授予的，现在的 LICENSE 自己也写着它"grants only rights the Licensor is entitled to grant."。这份地图没法告诉你谁对这些代码享有什么权利；如果这对你或你的雇主要紧，没有法律意见就不要用。
- **你想拿它做有偿的活。** 许可要求"paid client work ... even when the delivered output contains no cc-haha code"、商业交付物、收费定制和托管都要事先取得书面授权。
- 你想要官方的 Claude Code。直接用 [Claude Code](claude-code.md)；cc-haha 是独立项目，不是 Anthropic 的产品。
- 你在同一台机器上还装着官方 Claude Code，想让两者分开。cc-haha 的数据存储"defaults to `~/.claude`"，也就是 Claude Code 自己用的目录；portable 模式可以挪走。
- 你希望定时任务也照样先问。按现在的源码，从任务编辑器建的独立新会话任务以 bypass 权限运行，而且"the working directory is ... not a file-access sandbox"。
- 你想要一个小而稳定的东西。版本发得很勤（v0.9.1 到 v0.9.3 只隔了四天），功能清单铺得很宽。

## 能力形状

| 维度 | 判断 | 说明 |
| --- | --- | --- |
| 工具调用 | 很强 | Claude Code 那一套工具、带 GUI 管理器的 MCP、skills 和技能市场、Computer Use、网页搜索、图片生成 |
| 代码执行 | 很强 | 在选定文件夹或隔离 worktree 里跑 shell 和文件工具，每轮有 diff 和撤销 |
| 交付面 | 很强 | 三个系统的桌面端、内置 CLI、Android、iOS TestFlight、手机浏览器、八个 IM |
| 人工审批 | 强 | 默认先问、五种模式、GUI、手机和 IM 审批；但独立定时任务以 bypass 模式运行 |
| 协同多 agent | 中 | SubAgent、Agent Teams 和模型写的 workflow，继承自内核，加了 GUI |
| 记忆 | 中 | Claude Code 的文件式记忆；"Auto-dream"整理默认关闭 |
| 定时调度 | 中 | cron 或一次性任务，要求应用开着、电脑醒着 |
| 模型覆盖面 | 强 | Claude、ChatGPT、Grok、DeepSeek、国内 API、任意兼容端点、本地模型 |
| 治理 | 弱 | 上游是专有源码，自定义的非商用许可，一个维护者，2026 年 4 月以来改过两次许可 |

## 使用代价

装起来简单：从 Releases 下载安装包，在设置里加一个 provider 和默认模型，选个文件夹就能开始。README 说"Public macOS releases require signing and notarization"，未签名的 Windows 安装包可能触发 SmartScreen。数据留在本地的 `~/.claude` 和系统应用数据目录里，"the project itself does not operate a cloud backend that receives session content"。有两处会走得更远：隐私页说"bundled upstream agent runtime may contact diagnostic, analytics, or feature-flag services"，设 `DISABLE_TELEMETRY=1` 和 `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` 可以减少或关闭；远程访问会让会话内容经过 IM 平台或 Cloudflare。H5 链接"carries the server address and token"，文档要求把它当凭据看待。远程连接开着时，cc-haha 默认会阻止电脑自动休眠。最新版本是 v0.9.3（2026-12-01），手机 App 是 0.1.9。

## 和本地图其他条目的关系

cc-haha 看上去像编排层里那几个桌面工作台（[Orca](orca.md)、[T3 Code](t3-code.md)、[Paseo](paseo.md)、[Paradev](paradev.md)），但构造不同。那四个跑的是你自己装好、登录过的官方 Claude Code 或 Codex；cc-haha 自带一个用 Claude Code 源码做成的内核，再把底下的模型换掉。论功能，它最接近带 GUI、手机和 IM 前端的 [Claude Code](claude-code.md) 本身，也接近 [ZCode](zcode.md)，另一个可以在微信或飞书里查看进度的桌面 agent。如果你只是想让一个 Claude Code 式的 agent 跑在非 Anthropic 模型上，不绑厂商、MIT 许可的 [OpenCode](opencode.md) 是来源干净的路线。

## 结论

cc-haha 是包着 Claude Code 衍生内核的一个功能很全的 GUI，模型随便换，手机和 IM 能审批，交互会话的默认值也偏谨慎。但决定性的不是功能：按它自己的历史，它建立在项目曾经称为"泄露"、版权归 Anthropic 的 Claude Code 源码之上，现在由项目自己重新授权为非商用。最多把它当个人或内部工具，而且要先想清楚自己能不能接受这一点。

## 来源

- [NanmiCoder/cc-haha README](https://github.com/NanmiCoder/cc-haha) · [LICENSE](https://github.com/NanmiCoder/cc-haha/blob/main/LICENSE) · [LICENSING.md](https://github.com/NanmiCoder/cc-haha/blob/main/LICENSING.md) · [NOTICE](https://github.com/NanmiCoder/cc-haha/blob/main/NOTICE) · [THIRD_PARTY_LICENSES.md](https://github.com/NanmiCoder/cc-haha/blob/main/THIRD_PARTY_LICENSES.md) · [Releases（v0.9.3，2026-12-01）](https://github.com/NanmiCoder/cc-haha/releases) · [cchaha.ai](https://cchaha.ai)
- 来源记录：[第一个 commit `f5a40b8`](https://github.com/NanmiCoder/cc-haha/commit/f5a40b86dede580f6543bf8926c9af017eea9409) · [`76d21dd` 时的 README（2026-03-31）](https://github.com/NanmiCoder/cc-haha/blob/76d21ddf33/README.md) · [`8bb3c0e` 时的 LICENSE（2026-04-04）](https://github.com/NanmiCoder/cc-haha/blob/8bb3c0e116/LICENSE) · [改为 MIT 的 `9e9b5ee`（2026-07-29）](https://github.com/NanmiCoder/cc-haha/commit/9e9b5eeeae) · [改为 Community Source License 的 `2447370`（2026-10-15）](https://github.com/NanmiCoder/cc-haha/commit/2447370b57) · [anthropics/claude-code LICENSE.md](https://github.com/anthropics/claude-code/blob/main/LICENSE.md)
- 源码默认值：[`settingsStore.ts`](https://github.com/NanmiCoder/cc-haha/blob/main/desktop/src/stores/settingsStore.ts) · [`NewTaskModal.tsx`](https://github.com/NanmiCoder/cc-haha/blob/main/desktop/src/components/tasks/NewTaskModal.tsx)
- 文档：[cc-haha 是什么](https://github.com/NanmiCoder/cc-haha/blob/main/docs/start/index.md) · [Connect a model](https://github.com/NanmiCoder/cc-haha/blob/main/docs/en/start/models.md) · [Privacy](https://github.com/NanmiCoder/cc-haha/blob/main/docs/en/start/privacy.md) · [Sessions and permission modes](https://github.com/NanmiCoder/cc-haha/blob/main/docs/en/desktop/sessions.md) · [Settings](https://github.com/NanmiCoder/cc-haha/blob/main/docs/en/desktop/settings.md) · [Scheduled tasks](https://github.com/NanmiCoder/cc-haha/blob/main/docs/en/desktop/schedule.md) · [Mobile, H5 and remote](https://github.com/NanmiCoder/cc-haha/blob/main/docs/en/desktop/remote.md) · [IM integrations](https://github.com/NanmiCoder/cc-haha/blob/main/docs/en/im/index.md) · [Multi-agent](https://github.com/NanmiCoder/cc-haha/blob/main/docs/en/internals/agent.md) · [Memory](https://github.com/NanmiCoder/cc-haha/blob/main/docs/en/internals/memory.md)
