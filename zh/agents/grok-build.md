# Grok Build 终端版

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](grok-build.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/grok-build.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话判断：Grok Build 终端版（Grok Build TUI）是 SpaceX 的终端编码 agent，命令是 `grok`。2026 年 11 月 30 日发布的 2.x 版，把旧 Grok CLI 和 Cursor 的 `agent` 命令合到了一起。想在终端里用 Grok，又想能把活交给云端，可以选它。

> **两个产品共用一个名字。** 本页说的是 `grok` 命令。带编辑器的桌面应用是[原来的 Cursor](cursor.md)，要另外安装，设置和权限也是独立的。

> **公开的源码不是 2.x 版。** `xai-org/grok-build` 是 Apache-2.0，但最后一次更新是 2026 年 9 月 29 日，比 2.x 版早两个月。它是内部仓库的定期副本，不接受外部贡献。在新源码出现之前，请把 2.x 当成闭源产品看。

## 速读

| 项目 | 结论 |
| --- | --- |
| 厂商 | SpaceX，品牌名 SpaceXSI（之前叫 xAI，后来叫 SpaceXAI） |
| 路线 | 直接执行：厂商自己的终端编码 agent |
| 开源 | 只有旧版：Rust，Apache-2.0，不接受外部贡献 |
| 模型 | Grok 和 Composer。`/model` 里还会列出其他厂商的模型和开放模型，取决于套餐。也可以在 `config.toml` 里用自己的 key 添加兼容接口 |
| 适合 | 想在终端、脚本或支持 ACP 的编辑器里用 Grok 模型的开发者 |
| 主要代价 | 绑定 SpaceXSI 账号或 API key；当前版本无法从公开源码阅读或构建 |
| 当前版本（2026-12-28） | 稳定更新渠道是 2.0.25（2026-12-18）；更新日志里最新的一条是 2.0.13（2026-12-05） |
| 平台 | macOS，glibc 2.28+ 的 Linux，Windows 通过 PowerShell 或 WSL |
| 文档 | https://docs.grok.com/build/overview |
| GitHub 仓库 | https://github.com/xai-org/grok-build |

## 2.x 版变了什么

| 旧 Grok CLI | 2.x 版 |
| --- | --- |
| 用自己的 agent，与 Cursor 的 `agent` 命令各管各的 | 一个 `grok` 命令：Grok 的界面，底层换成更新后的 Cursor agent |
| 默认只有 Grok，其他模型要自己配接口 | 模型列表里还有其他厂商的模型和开放模型，前提是套餐包含 |
| 不能交接给云端（Cursor 的 `agent` 当时已经可以） | Cloud send 可以把会话交给云端 agent，Remote Control 可以用手机跟进本地会话 |
| 子 agent 只向主 agent 汇报 | agent 之间也能互发消息，还可以用 JavaScript workflow 调度多个子 agent |

升级方法：旧 Grok CLI 运行 `grok update --channel unified`，旧 `agent` 命令运行 `cursor-agent update --channel grok`。`grok --version` 以 `2.` 开头就是新版。从 Grok CLI 升级的，可以用 `grok update --legacy-stable` 退回。

## 什么时候选它

- 你在用 Grok 模型，希望 agent 和模型出自同一家。
- 你想用一个命令覆盖交互使用、脚本和 CI（`grok -p`），以及支持 ACP 的编辑器。
- 你在终端里开始工作，想在云端做完，或者用手机跟进。
- 你从别的工具迁移过来。`/import-claude`、`/resume-claude` 和 `/resume-codex` 可以带来设置或会话。

## 什么时候别选它

- 你想阅读、修改或自己构建正在运行的程序。看 [OpenCode](opencode.md)、[Pi](pi.md)、[jcode](jcode.md) 或 [Codex](codex.md)。
- 你想要不偏向任何厂商的工具。这里也能加自己的接口，但账号、套餐和默认设置都是 SpaceX 的。[OpenCode](opencode.md) 和 [Pi](pi.md) 本来就是为接多家厂商设计的。
- 你用的是免费版或 Plus，却想要云端或手机功能。云端 agent 和手机应用需要 Premium 及以上，或旧的 Cursor 付费套餐。
- 你需要稳定下来的工具。2.x 才发布一个月，安装脚本和更新渠道都是单独的。

## 能力形态

| 维度 | 评估 | 说明 |
| --- | --- | --- |
| 终端工作流 | 很强 | 全屏界面，有计划模式和问答模式 |
| 代码执行 | 很强 | shell、文件编辑和搜索，沙箱可选 |
| 多个 agent | 强 | 内置子 agent、agent 间消息和 workflow |
| 交互面 | 强 | 终端、headless、ACP 编辑器、cloud send 和 Remote Control |
| 记忆 | 中 | 跨会话记忆默认开启 |
| 扩展性 | 强 | MCP、skills、插件和 hooks |
| 模型选择 | 中 | 内置列表取决于套餐，自己的接口要手动配置 |
| 社区共建 | 非目标 | 不接受外部贡献 |

## 先检查这几项安全设置

- **沙箱默认关闭。** 用 `grok --sandbox workspace` 打开，不信任的代码用 `strict`。在 macOS 上，`strict` 和 `read-only` 不会拦截它所运行命令的网络访问。
- **默认的权限模式是 Auto。** 分类器会直接放行它认为安全的调用；Auto 不可用时，Grok 会问你。`deny` 规则在所有模式下都有效。
- **Cloud send 会上传你的改动。** 它会把改动推到 `origin` 的一个新分支，包括没提交的文件；这个分支要你自己删除。git 忽略的文件和 `.env` 之类的常见凭据文件会跳过，其他文件里的密钥则会一起上传。会话内容也会随之发送。

## 血缘说明

公开源码的第三方声明写明，它包含从 [Codex](codex.md) 和 [OpenCode](opencode.md) 移植来的工具代码。2.x 版是否仍然如此，外部无法核实。

## 使用成本

复杂度低到中。安装是一条命令（`curl -fsSL https://x.ai/cli/unified/install.sh | bash`，Windows 有 PowerShell 版），第一次启动会打开浏览器登录。注意 `x.ai/cli/install.sh` 装的是旧版。更大的成本是账号、套餐和更新渠道都依赖同一家厂商。

## 结论

2.x 版比本页以前描述的 Grok CLI 宽得多：模型更多，能跑多个 agent，还能接到云端。它也没以前那么开放，因为公开源码停在了它之前。其他厂商的对应产品，看 [Codex](codex.md)、[Claude Code](claude-code.md) 和 [Kimi Code](kimi-code.md)。放在一起比较，看[终端编码 CLI 对比](../comparisons/coding-cli-agents.md)。

## 来源

2026-12-28 按厂商页面和仓库核对。本页依据文档写成，没有实际运行 2.x 版。[新版说明](https://docs.grok.com/build/whats-new) · [概览](https://docs.grok.com/build/overview) · [权限](https://docs.grok.com/build/features/permissions) · [沙箱](https://docs.grok.com/build/features/sandbox) · [设置](https://docs.grok.com/build/settings/reference) · [改名公告](https://forum.cursor.com/t/cursor-is-now-grok-build/179623) · [更新日志](https://grok.com/product/build/changelog) · [仓库](https://github.com/xai-org/grok-build)
