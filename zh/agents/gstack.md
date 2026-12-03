# gstack

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](gstack.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/gstack.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：gstack 是一套斜杠命令 skill 加 hook，装进 Claude Code 或 Codex CLI 之后，给它补上审查、QA、破坏性命令拦截，以及一个写明查过什么的 PR。它自己没有 agent 循环。它的特别之处在于：把自家 skill 和同一个模型不装 gstack 时的表现对比测评并公开结果，输掉的 skill 就删掉。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | Garry Tan（README 的说法是"President & CEO of Y Combinator, who uses it every day"）；LICENSE 里的版权方是 Garry Tan |
| 路线 | Agentic skills 框架：运行在宿主 agent 里的 skill 和 hook 层，重点在审查 → QA → 发布这一段 |
| 仓库 | [`garrytan/gstack`](https://github.com/garrytan/gstack)：MIT，TypeScript，截至 2026-12-03 共 143,358 star（仓库创建于 2026-03-11） |
| 是否开源 | 是（MIT）。README 原话："it is free and MIT-licensed" |
| 宿主 | **full** 档只有两个：Claude Code（默认）和 OpenAI Codex CLI。**experimental** 档：OpenCode、Cursor、Factory Droid、Kiro、GitHub Copilot CLI、Antigravity CLI、Gemini CLI、OpenClaw、Hermes。Slate 和 GBrain 只提供说明（instruction-only）。还能注册进 dots、QM 这类 harness。Muse Code 和 Grok Build 直接读 Claude 那份安装 |
| 默认安装 | `./setup` 链接 **Core-10**（`/office-hours`、`/autoplan`、`/plan-ceo-review`、`/plan-eng-review`、`/review`、`/qa`、`/gstack-ship`、`/careful`、`/freeze`、`/unfreeze`）外加 `/gstack-upgrade`。skills 文档把其余 52 个放进可选 pack（`design`、`ios`、`browser`、`release`、`ops`、`dev-tools`、`gbrain`） |
| 模型与计费 | 没有自己的账号和服务。skill 用宿主 agent 的模型跑，走你自己的订阅或 key；第二模型审查用的是"your own Codex or Claude Code login" |
| 默认安全姿态 | setup 不经询问就往 `~/.claude/settings.json` 写三个 hook：破坏性命令拦截（Bash/PowerShell 上的 `PreToolUse`）、skill 契约（`Stop`）和时间线清理（`Stop`）。拦截在 Claude Code 里会真拦，在 Codex 里要你先信任 gstack 的 hook 才生效；其他宿主上是"advisory, not blocked"。无人值守运行时，确认提示会降成警告，只有硬拦截还能让 agent 停下 |
| 出本机的数据 | 遥测要你主动开，默认关闭，首次运行会问一次。更新检查默认开。外部审查也默认开：会把"the relevant code, diff or plan"发给另一家（Claude Code 下发给 Codex，Codex 下发给 Claude Code） |
| 最适合 | 已在用 Claude Code 或 Codex、想把审查和发布这一步做扎实、并且希望主要 skill 背后有公开测评的人，而不是想要一整套方法论的人 |
| 主要代价 | 会改你的全局 agent 配置；一周发好几个版本（四段式版本号；2026-11-30 到 2026-12-02 之间发了 v1.105.4.0、v1.106.1.0 和 v1.106.5.0）；只有 macOS、Linux 加 Claude 或 OpenAI 模型是完整支持 |
| 文档 | [Skills](https://github.com/garrytan/gstack/blob/main/docs/skills.md) · [Other agents](https://github.com/garrytan/gstack/blob/main/docs/hosts.md) · [全部文档](https://github.com/garrytan/gstack/blob/main/docs/README.md)（在仓库里） |

## 它是什么

README 开头写的是：*"gstack: ship agent-written code you can trust."* 它把这些 skill 说成 agent 里的一个小团队："a partner (`/office-hours`) who pushes back on your idea before you write a line, a reviewer who reads your diff for production bugs, a QA lead who opens a real browser, and a release engineer who ships the PR." 用法是斜杠命令，在 Codex CLI 里是 `$` 提及。

它建议先从这四个 skill 开始：

- **`/review`**：读当前 diff，找"bugs that pass CI and break production"，明显的直接修，其余的问你。在 Claude Code 下可以叫 Codex 做第二审，在 Codex 下反过来。
- **`/gstack-ship`**：跑测试、多审查员小组和文档检查，然后开一个"whose body shows what was checked"的 PR。可选的 footer 会在 PR 里加一行绑定 commit 的检查记录。
- **`/qa`**：测试网站、API、CLI、定时任务或 webhook，复现 bug、修根因，能加回归测试就加。浏览器操作走 `/browse`（可选的 `browser` pack），优先驱动你的 Aside 浏览器，没有就用 gstack 自带的 Chromium。
- **`/office-hours`**：对新想法的提法提出质疑，写一份后续 skill 会读的设计文档。之后 `/autoplan` 跑各项计划评审，把"the taste and scope calls"一次性拿来让你批。

提示词背后有 hook 兜底。README 说 hook "enforce checks when models skip written instructions"：在 11 月 4 日的 `/review` 测评里，"42 of 66 sessions ran the specialist reviewers only after the contract hook intervened"。`/careful`（Claude Code 下默认开启）在破坏性命令前发出警告，`/freeze` 和 `/unfreeze` 限定 agent 能改哪些地方。

测评是它最不一样的地方。README 连同自己的附注一起报告：`/gstack-ship` 审查小组在 Claude Opus 5.5 上抓到 90 个预埋 bug 里的 71 个（78.9%），单次普通审查提示词抓到 38 个（42.2%）；拦截器在重放 254,322 条 Bash 命令时拦下了 948 条破坏性命令里的 930 条。它同时写明：预注册的主检验没能证明审查小组胜过"两次普通审查加第二模型审查"；计划评审"have not shown a measured gain yet"；这些数据都是在 12 月 2 日改成 Core-10 默认之前测的。有两个 skill 因测评被删：`/investigate`（没有可测的提升）和 `/cso`（一句普通的安全审计请求做得更好）。所有测评计划和结果都公开在 [gstack-evals](https://github.com/garrytan/gstack-evals)。

## 什么时候选它

- 你用 [Claude Code](claude-code.md) 或 [Codex](codex.md)，短板在审查和发布，不在规划。先拿手上已有的 diff 跑一次 `/review`。README 的建议是："Stop there. You'll know if this is for you."
- 你想让另一家厂商的模型来审第一个模型的活，而且用你已有的登录。
- 你想用 hook 来强制拦截破坏性 shell 命令，而不是靠提示词提醒。
- 你想在采用之前先看这些 skill 是怎么测的，包括对它不利的结果。
- 你在跑并行的 Claude Code 或 Codex worker。`crew/bin/gstack-crew` 在本地 git worktree 里跑它们，`/captain` 在 [Capy](https://capy.ai) 上协调多组 crew。

## 什么时候不选它

- 你想要一个独立的 agent。gstack 是给宿主 agent 用的 skill 和 hook；没有 Claude Code、Codex 或其他支持的宿主，它就没地方跑。
- 你主要用 Claude Code 和 Codex 以外的宿主。在其他宿主上安全类 skill 都是"advisory, not blocked"，experimental 档意味着这个宿主"has no certification run yet"。
- 你在 Windows 上，或者用 Gemini 当宿主模型。两者都是最低限度支持；support-tiers 文档说这意味着"gstack is not totally broken, and nothing more."
- 你的代码不能发给第二家厂商。外部审查默认开启，要运行 `gstack-config set codex_reviews disabled` 才关。
- 你想要一整套内置 TDD 的开发方法论。[Superpowers](superpowers.md) 更接近；[ECC](ecc.md) 还多了记忆和配置扫描。
- 你需要稳定的接口。一周发好几个版本。Core-10 默认和精简前言是 12 月 2 日才改的，README 说新默认"have not been re-measured yet."

## 能力形状

| 维度 | 判断 | 说明 |
| --- | --- | --- |
| 审查与 QA | 很强 | `/review`、`/gstack-ship` 审查小组、用真浏览器的 `/qa`；有公开测评，也有附注 |
| hook 强制执行 | 强 | 破坏性命令拦截和 skill 契约 `Stop` hook，Claude Code 下默认开启；Codex 下信任其 hook 后生效 |
| 跨厂商审查 | 强 | Codex 审 Claude Code 的活，反之亦然，用你自己的登录 |
| 跨 harness 一致性 | 不均衡 | Claude Code 和 Codex CLI 完整支持；其他宿主是 experimental，只能提醒 |
| 记忆 | 弱到中 | 可选的 `/learn`、`/context-save`、`/context-restore`，外加 GBrain 同步；不在默认安装里 |
| 独立运行时 | 不是目标 | 在宿主 agent 里运行 |

## 使用代价

试起来成本低，长期用是中等。安装就是一次 `git clone` 到 `~/.claude/skills/gstack` 再跑 `./setup`。需要 Git 和 Bun（建议 v1.4.2+，低于 1.3.3 时 setup 直接拒绝），Windows 上还要 Node.js。也可以走 Claude Code 插件安装。setup 不经询问就往全局 `~/.claude/settings.json` 写 hook；用 `--no-destructive-guard`、`--no-skill-contracts`、`--no-timeline-stop-hook` 可以关掉，`--team` 会再加一个 `SessionStart` 自动更新 hook。Core-10 每个会话会带进大约 2,185 token 的 skill frontmatter，README 说比装全部 skill 少 74%。`/gstack-ship` 审查小组和第二模型审查每次都要调用好几次模型，消耗你订阅或 key 的额度比一次普通审查多。每次往外发数据都会先在 `~/.gstack/security/egress.jsonl` 写一条哈希链回执，用 `gstack-egress list` 能看到。遥测打开后发送 skill 名、结果、耗时、宿主和模型家族，隐私文档说它从不发送"code, file paths, repo names, branch names, prompts"。

## 和本地图其他条目的关系

gstack 和 [Superpowers](superpowers.md)、[ECC](ecc.md) 在同一条赛道上：装进宿主 agent，而不是自己跑一个循环。区别在范围。Superpowers 规定了从头脑风暴到收尾分支的整个流程；ECC 再加上 subagent、记忆库和配置扫描器；gstack 集中在审查、QA 和发布，并用公开的 A/B 测评和一份删除清单为这些 skill 背书。它的破坏性命令拦截和 ECC 的 GateGuard 是同一个思路。想要独立跑在 CI 里的审查工具、而不是 agent 里的 skill，看 [Open Code Review](open-code-review.md)。想在一个界面里用并行 worktree 跑多个 agent，看 [T3 Code](t3-code.md) 或 [Orca](orca.md)。更大范围的 skill 浪潮见 [agent skills](../comparisons/agent-skills.md) 对比。

## 结论

如果你用 Claude Code 或 Codex，想让 agent 写的改动经第二个模型审查、在真浏览器里测过、带着检查记录发出去，gstack 很合适。它也公开了效果如何，包括没起作用的地方。它不是 agent；离开这两个宿主，它就是一组 experimental、只能提醒的 skill。装之前要清楚：它会改你的全局 Claude 设置，外部审查默认把 diff 发给另一家厂商，而且一周要变好几次。

## 来源

- [garrytan/gstack README](https://github.com/garrytan/gstack) · [LICENSE (MIT)](https://github.com/garrytan/gstack/blob/main/LICENSE) · [Releases（v1.106.5.0，2026-12-02）](https://github.com/garrytan/gstack/releases) · [gstack-evals](https://github.com/garrytan/gstack-evals)
- 文档：[Skills](https://github.com/garrytan/gstack/blob/main/docs/skills.md) · [Other agents（宿主分档）](https://github.com/garrytan/gstack/blob/main/docs/hosts.md) · [Privacy & telemetry](https://github.com/garrytan/gstack/blob/main/docs/privacy.md) · [Support tiers](https://github.com/garrytan/gstack/blob/main/docs/support-tiers.md) · [Model policy](https://github.com/garrytan/gstack/blob/main/docs/model-policy.md) · [Cut list](https://github.com/garrytan/gstack/blob/main/docs/cut-skills.md) · [Context bill](https://github.com/garrytan/gstack/blob/main/docs/context-bill.md) · [Install](https://github.com/garrytan/gstack/blob/main/docs/install.md)
- GitHub API（`gh api repos/garrytan/gstack`），2026-12-03 读取：star、许可证、创建日期、未归档、默认分支 `main`
