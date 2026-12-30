# 怎样同时运行多个编码 agent

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](parallel-coding-agents.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../comparisons/parallel-coding-agents.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

只要每个 agent 都有自己的一份文件，几个 agent 就能同时在一个仓库里干活。这一页讲怎么搭起来，以及开几个终端窗口已经不够用时，该加哪个工具。还没选好 agent 的话，先看[怎么选编码 agent](../use-cases/coding-automation.md)。

内容于 2026-12-28 对照各项目的官方文档和代码仓库核实，Alma 于 2026-12-30 核实。下面的 git 命令我们实际跑过；六个工具没有逐个跑起来对比。

## 先看结论

| 你的情况 | 从它开始 | 理由 |
| --- | --- | --- |
| 同时开两三个 Claude Code 会话 | [Claude Code](../agents/claude-code.md) 自带功能 | `claude --worktree <名字>` 会给每个会话一份独立的文件，不用装别的 |
| 在 ChatGPT 桌面应用里用 Codex | [Codex](../agents/codex.md) 自带功能 | 新建对话时选 **Worktree** |
| 用几家不同的 agent，想在一个窗口里比较 | [Orca](../agents/orca.md) | 桌面应用，每个任务一个 worktree，带 diff 评审和手机应用 |
| 想让一个 agent 把活交给另一个 | [T3 Code](../agents/t3-code.md) 或 [Paseo](../agents/paseo.md) | 两者都能让 agent 启动另一家的 agent |
| 不想默认关掉权限检查 | [Paseo](../agents/paseo.md) 或 [Herdr TUI](../agents/herdr.md) | Paseo 启动 Claude Code 和 Codex 时，由模型审核有风险的操作；Herdr TUI 不改动每个 agent 自己的设置。[Alma](../agents/alma.md) 默认也不改，但它还很新 |
| 习惯待在终端里，或常用 SSH 连远程机器 | [Herdr TUI](../agents/herdr.md) | 用起来像 tmux，还能看出哪个 agent 在等你 |
| 用 Mac，想在一个应用里评审和合并 | [Paradev](../agents/paradev.md) | diff 评审、PR 检查和合并都在同一个窗口 |

先用 agent 自带的功能。等你开始分不清哪个会话在等你，再加工具。

## 基本做法

[git worktree](https://git-scm.com/docs/git-worktree) 是同一个仓库的另一个文件夹，有自己的分支。两个 agent 各在一个 worktree 里，就不会互相覆盖文件。

**用 Claude Code**：每个终端运行一条命令（[文档](https://code.claude.com/docs/en/worktrees)）：

```bash
claude --worktree login-fix
claude --worktree search-page
```

**用其他终端 agent**：自己建文件夹：

```bash
git worktree add ../app-login -b login-fix
git worktree add ../app-search -b search-page
```

在每个文件夹里各开一个终端，启动 agent。合并之后用 `git worktree remove ../app-login` 清理。文件夹里还有没提交的改动时，git 会拒绝删除。

**在 ChatGPT 桌面应用里用 Codex**：在输入框下方选 **Worktree**，再选起始分支（[文档](https://learn.chatgpt.com/docs/environments/git-worktrees)）。

有三点容易踩坑：

- **被忽略的文件不会带过去。** 新的 worktree 里没有 `.env`，也没有装好的依赖。把要带的文件写进 `.worktreeinclude`，Claude Code、ChatGPT 桌面应用里的 Codex、Orca 和 Paseo 都会照着复制；直接用 git 命令则不会。
- **一个分支只能在一个 worktree 里打开。** 每个任务用自己的分支。
- **清理时会删掉被忽略的文件。** `git worktree remove` 和 Claude Code 都不会把 `.env` 这类文件算作需要保留的内容。有用的先复制出来。

## 六个工具对比

六个都是开源的，运行的是你已经装好并登录的 agent，自己都不带模型。Alma 还自带一个 agent，需要你自己添加模型服务商。

| 工具 | 运行平台 | 手机上能用吗 | 执行命令前会不会问你 | 许可证 |
| --- | --- | --- | --- | --- |
| [Orca](../agents/orca.md) | macOS、Windows、Linux | iOS 和 Android 应用，测试版 | [不问](https://orca.dev/docs/agents/supported)：启动 agent 时关掉了权限确认，改成 **Manual** 才会问 | MIT |
| [T3 Code](../agents/t3-code.md) | macOS、Windows、Linux | iOS 和 Android 应用 | [不问](https://github.com/pingdotgg/t3code/blob/main/docs/user/permission-modes.md)：新对话默认是 **Full access**（完全放行） | MIT |
| [Paseo](../agents/paseo.md) | macOS、Windows、Linux | iOS 和 Android 应用 | 通常由[模型审核](https://github.com/getpaseo/paseo/blob/main/packages/server/src/server/agent/providers/codex-app-server-agent.ts)，不会问你：Claude Code 以自动模式启动，Codex 以 Auto-review 启动。想自己确认，Claude Code 选 **Always Ask**，Codex 选 **Default Permissions** | Apache-2.0 |
| [Herdr TUI](../agents/herdr.md) | macOS、Windows、Linux 的终端 | 用 SSH 应用连接 | 看每个 agent 自己的设置，它不加规则 | Apache-2.0 |
| [Paradev](../agents/paradev.md) | macOS；Linux 为实验版 | iOS 和 Android 应用，需付费套餐 | [不问](https://github.com/ParadevAI/Paradev/blob/main/apps/docs/content/docs/agents/claude-code.mdx)：启动 Claude Code 和 Codex 时关掉了权限确认 | MIT |
| [Alma](../agents/alma.md) | macOS、Windows、Linux | Android 应用；iPhone 应用在测试 | 看每个 agent 自己的设置；有一个开关能让它们不再询问，默认关闭。Alma 自己的 agent 在桌面端[执行有风险的命令前会问](https://github.com/yetone/alma/blob/main/website/docs-src/zh/features/tools.md)，[在 Alma Server 上默认不问](https://github.com/yetone/alma/blob/main/website/docs-src/zh/guide/server.md) | MIT |

Herdr TUI 是 herdr 最早的终端版，本页说的就是它。另有一款独立的 [Herdr 桌面应用](https://github.com/herdrdev/herdr-app)，可以查看 diff；它的[手机应用](https://herdr.dev/mobile/)只配合桌面版使用，不支持终端版。

Alma 是六个里最新的，公开仓库创建于 2026-12-24。它让 agent 运行在 [Herdr Core](https://github.com/herdrdev/herdr-core) 里，也能显示 Herdr TUI 里的 agent；需要时可以给每个对话单独一个 worktree。

**worktree 不是沙箱。** 它只把文件分开。这些 agent 仍然共用你的电脑、网络和上面所有的登录状态。关掉权限确认后，你能运行的命令，agent 都能运行。先改掉默认设置，或者放到一台没有敏感内容的机器上跑。

## 大家常比的几组

### Orca 还是 T3 Code？

想盯着看，选 Orca：一个窗口里，每个任务一个 worktree，agent 旁边就是浏览器，还能在 diff 上写批注。想指挥调度，选 T3 Code：桌面、网页和手机上是同一批对话，agent 还能[把任务交给另一个 agent](https://github.com/pingdotgg/t3code/blob/main/docs/user/subagents.md)。Orca 也有类似的协调功能，但还在[实验阶段](https://orca.dev/docs/cli/orchestration)，面板目前暂停使用。

### T3 Code 还是 Paseo？

两者很接近，都是在你的机器上跑一个服务，再用各端应用连接。Paseo 启动 Claude Code 和 Codex 时用的模式更谨慎，并称自己没有遥测。T3 Code 会发送[使用数据](https://github.com/pingdotgg/t3code/blob/main/docs/user/telemetry.md)，不含提示词和文件内容，可以关闭；手机应用要另外关。在 Paseo 里，agent [默认就能启动其他 agent](https://github.com/getpaseo/paseo/blob/main/public-docs/mcp.md)，也可以关掉。

### Orca 还是 Herdr TUI？

Orca 是自带评审的桌面应用。Herdr TUI 就在你现有的终端里运行，SSH 断线后 agent 也会继续跑。它能建 worktree，但没有内置的 diff 评审。

### 只用 Claude Code 行不行？

对很多人来说够了。它的 [agent view](https://code.claude.com/docs/en/agent-view)（研究预览版）会列出后台会话，并标出哪些在等你。每个会话改文件之前，会先换到自己的 worktree。[子 agent](https://code.claude.com/docs/en/sub-agents) 则在一个会话内部分工。它的限制是[干活的都是 Claude](https://code.claude.com/docs/en/agents)。想混用 Codex 或 OpenCode，可以自己给它们各开一个 worktree，也可以用上面的工具放在一起看。

## 怎么分配任务

- **从两个开始。** 两个的结果都能及时评审，再加第三个。瓶颈通常是评审，不是 agent。
- **按文件分，不要按步骤分。** “修登录表单”和“加搜索”可以同时做；“改数据库”和“用上新数据库”不行。
- **先让它们做只读的事。** OpenAI 的 [Codex 文档](https://learn.chatgpt.com/docs/agent-configuration/subagents)建议，并行的 agent 先用来查代码、跑测试和整理 issue；几个 agent 同时改代码要更小心。
- **难题可以让 agent 比赛。** 把同一个任务交给两个 agent，留下更好的结果。T3 Code 可以把同一个提示词[一次发给几个模型](https://github.com/pingdotgg/t3code/blob/main/docs/user/thread-sidebar.md)；Orca、Paseo、Paradev 和 [Alma](https://github.com/yetone/alma/blob/main/website/docs-src/zh/features/legion.md) 的文档里有具体做法。每跑一份，都会消耗你的套餐额度。
- **一次只合并一个分支。** 每次合并后跑一遍测试。worktree 只是把冲突推迟到合并时，不会让冲突消失。

## 开始之前

- **检查权限模式**，工具和每个 agent 都要看。
- **额度会用得更快。** Anthropic 说明，同时运行几个会话会让 [token 用量成倍增加](https://code.claude.com/docs/en/agents)。
- **端口和数据库要分开。** 两份应用不能同时占用 3000 端口；共用一个数据库的测试会互相干扰。
- **别让电脑睡眠。** 笔记本一睡眠，上面的 agent 就停了。要跑很久，就放到服务器上。
- **保护好远程访问。** 谁拿到配对链接或配对码，谁就能控制你机器上的 agent。把它当密码保管。

## 下一步

挑两个改动不同文件的小任务，用你现在的 agent 在两个 worktree 里跑一次。如果找窗口的时间比评审还多，再试上面的工具。想用目标、预算和审批来管理 agent，看 [Paperclip](../agents/paperclip.md) 和 [Omnigent](../agents/omnigent.md)。想选 agent 本身，看[终端编码 agent 对比](coding-cli-agents.md)。
