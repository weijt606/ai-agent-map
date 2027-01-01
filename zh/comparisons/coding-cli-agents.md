# 终端编码 CLI Agent

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](coding-cli-agents.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../comparisons/coding-cli-agents.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

这一页对比的是一类解决同样形态问题的项目：**终端原生 coding agent**——你在 shell 里跑的单进程循环，读写代码、执行命令、根据反馈迭代。

这个品类在 2026 年爆发。每个主流模型厂商现在都出了自己 Claude Code 形态的 CLI，再加上开源和国产栈的入局者。它们表面几乎一样；真正的差异是为哪些模型调优、谁来维护，以及各自有哪一件事做得比别人好。

## 这里算「coding CLI」的标准

收录范围：前台、单开发者、主要工作是写代码的终端循环。不在此范围、在别处覆盖的：

- **编辑器中心表面** —— [Grok Build 桌面版（原 Cursor）](../agents/cursor.md)、[Devin Desktop](../agents/windsurf.md)、[Continue](../agents/continue.md)（已停止维护）、[TRAE](../agents/trae.md)（编辑器本身是 agent，而不是终端；TRAE CLI 2.0 只开放给国内版企业旗舰版）。
- **云端委派 / 托管执行** —— [Devin](../agents/devin.md)、[Claude Managed Agents](../agents/claude-managed-agents.md)（你交出去再回来查，不是前台循环）。
- **桌面任务表面** —— [ZCode](../agents/zcode.md)（属于直接执行型，但它是图形界面，不是终端循环）。
- **可 fork 自有的 harness 框架** —— [Pi](../agents/pi.md)、[jcode](../agents/jcode.md)、[OpenHands](../agents/openhands.md)、[SWE-agent](../agents/swe-agent.md)、[mini-swe-agent](../agents/mini-swe-agent.md)、[OpenHarness](../agents/openharness.md)、[DeepSeek Harness](../agents/deepseek-harness.md)（见 [agent harness 框架对比](agent-harness-frameworks.md)）。Pi 和 jcode 都是终端优先、能写代码，但它们的价值是拥有循环，而不是采用一个厂商产品。

## 一页对比

| 项目 | 厂商 | 模型（默认） | 语言 / 许可 | 最擅长的一件事 |
| --- | --- | --- | --- | --- |
| [Claude Code](../agents/claude-code.md) | Anthropic | Claude（Opus / Sonnet） | 闭源 | 参考实现——最深的 IDE/桌面/web 触达，最丰富的 skills + 插件生态 |
| [Codex](../agents/codex.md) | OpenAI | GPT-6.3 Astra（`rust-v0.177.3` 起的打包默认，2026-12-11） | CLI 开源 | 在同一产品表面把终端循环和隔离云端委派、并行 agent 结合 |
| [OpenCode](../agents/opencode.md) | Anomaly Co（社区） | 自带 | TypeScript / MIT | 体量最大的厂商中立循环，22.2 万 star（2026-10-28），也是别的 harness 架在上面的那个 |
| [Gemini CLI](../agents/gemini-cli.md) | 谷歌 | Gemini 3 | TypeScript / Apache-2.0 | 开源循环，内置谷歌搜索接地；2026-06-18 起服务 Code Assist 标准版/企业版许可与付费 API key，不再服务免费用户和 Google AI Pro/Ultra 订阅用户 |
| [Antigravity CLI](../agents/antigravity.md)（`agy`） | 谷歌 | Gemini（付费档可用 Claude） | Go / 闭源（CLI 仓库只有文档） | 谷歌在 2026-06-18 把 Gemini CLI 个人用户迁到这里：免费档按周给额度，2026-11-02 起只剩 Gemini，和 Antigravity 应用共用；条款禁止从第三方 agent 驱动它 |
| [Qwen Code](../agents/qwen-code.md) | 阿里 / Qwen | Qwen（可运行时切换） | TypeScript / Apache-2.0 | 客户端与权重*都*开放，能说 OpenAI/Anthropic/Gemini/本地协议 |
| [Aider](../agents/aider.md) | 开源 | 自带模型 | Python / Apache-2.0 | 以 git 为中心、显式 diff、完全的模型自由；2026 年 5 月起没有新提交 |
| [Kimi Code](../agents/kimi-code.md) | Moonshot AI | Kimi | TypeScript / MIT | 第一方 Kimi 循环，通过 ACP + VS Code 插件有强 IDE 触达 |
| [CodeBuddy Code](../agents/codebuddy.md) | 腾讯云 | 跨厂商内置目录（点名混元/Hy3、DeepSeek），或任意 OpenAI 格式端点 | 闭源（压缩打包代码附一份 MIT 文本） | 同一个 CLI 覆盖国际版、国内版、专有云和私有化部署，与插件和 IDE 共用账号 |
| [MiMoCode](../agents/mimocode.md) | 小米 | MiMo（MiMo Auto） | TypeScript / MIT | 可选的项目记忆，存在本地文件里；主分支从 2026-12-26 起默认关闭 |
| [CodeWhale](../agents/codewhale.md) | codewhale-hq（社区） | 任意——40 多条 provider 路线，默认 DeepSeek | Rust / 开源 | Claude Code 形态，自 Hmbown → codewhale-hq 搬家后 provider 中立；起步时只支持 DeepSeek |
| [Grok Build 终端版](../agents/grok-build.md) | SpaceX（SpaceXSI） | Grok、Composer；其他厂商的模型看套餐，或自己配接口 | 2.x 版起不公开源码；旧版 Rust 源码是 Apache-2.0 | 一个命令覆盖终端、headless CI 和 ACP 编辑器，还能交接给云端 agent |

> 厂商官方 CLI（Claude Code、Codex、Gemini CLI、Antigravity CLI、Qwen Code、Kimi Code、MiMoCode、Grok Build）把模型和循环一起调优。第三方/社区 CLI（OpenCode、Aider、CodeWhale）用这点换取可移植性或特定的成本/模型目标。
>
> **这里的"开源"不是一回事。** Aider（Apache-2.0）、Kimi Code 和 MiMoCode（MIT）接受外部贡献。[Grok Build 终端版](../agents/grok-build.md) 有一个公开的 Apache-2.0 仓库，但它是内部仓库的定期副本，**不接受外部贡献**，最后更新于 2026 年 9 月 29 日，早于 2.x 版。能读、能 fork 的只有旧版。

## 怎么选

1. **从你想跑的模型出发。** 如果你绑定某厂商的模型，它的第一方 CLI 通常是调得最好的路径：Claude → [Claude Code](../agents/claude-code.md)，GPT → [Codex](../agents/codex.md)，Gemini → 个人谷歌账号用 [Antigravity CLI](../agents/antigravity.md)，有 Code Assist 标准版/企业版许可或付费 API key 用 [Gemini CLI](../agents/gemini-cli.md)，Kimi → [Kimi Code](../agents/kimi-code.md)，Qwen → [Qwen Code](../agents/qwen-code.md)，MiMo → [MiMoCode](../agents/mimocode.md)，Grok → [Grok Build 终端版](../agents/grok-build.md)，想省钱跑 DeepSeek/MiMo → [CodeWhale](../agents/codewhale.md)。如果你**没有**绑定，[OpenCode](../agents/opencode.md) 是厂商中立的默认。Gemini CLI 的免费档已经不是个人用户的路径：谷歌把这批用户迁到了 [Antigravity CLI](../agents/antigravity.md)，它的免费档按周给额度、不公布具体数字，2026-11-02 起只剩 Gemini 模型。
2. **如果模型自由比调优更重要，** 选 provider 中立的底座：要成品 CLI 就用 [OpenCode](../agents/opencode.md)（Aider 从 2026 年 5 月起没有新提交），想拥有循环就上 [Pi](../agents/pi.md) harness。
3. **如果单仓库长程记忆是痛点，** [MiMoCode](../agents/mimocode.md) 开启记忆后，会把项目记忆存成可以修改的文件；[claude-mem](../agents/claude-mem.md) 能给你已经在用的 CLI 加上记忆；也可以给任意 CLI 配上 [CodeGraph](../agents/codegraph.md) 或 [Graft](../agents/graft.md) 做代码上下文索引。
4. **如果你需要云端委派或后台运行，** 这些前台循环都不合适——去 [Codex](../agents/codex.md)（云端那侧） 或 [Devin](../agents/devin.md)。

## 四个别搞混的点

- **厂商 CLI 不只是一个模型端点。** Claude Code、Kimi Code、MiMoCode 把 agent 循环、工具和 prompt 围绕自家模型调优——这就是它相对于"拿通用 harness 指向同一个 API"的价值。
- **MiMoCode 不是 [CodeWhale](../agents/codewhale.md)。** MiMoCode 是小米第一方 CLI；CodeWhale 是社区维护、provider 中立的 Rust TUI（默认 DeepSeek），起步时是 DeepSeek + MiMo 的包装。它们共享一个模型家族，不共享代码库。
- **Apache-2.0 不等于社区共建。** [Grok Build 终端版](../agents/grok-build.md) 顶着一个真实的开源许可证，但仓库不接受贡献，而且公开源码停在了 2.x 版之前。如果你选开源是为了对路线图有影响力、而不只是读和 fork 的权利，那要看的是贡献政策，不是 LICENSE 文件。
- **coding CLI 不是 harness。** 如果你想端到端 fork、审计、拥有循环，那是 [Pi](../agents/pi.md) / [OpenHands](../agents/openhands.md) 的领地，而不是一个照单全收的厂商产品。

想要更全、覆盖所有路线的视角，看[主流 agent 选型矩阵](mainstream-agent-landscape.md)。想要问题优先的走查，看[编码自动化指南](../use-cases/coding-automation.md)。
