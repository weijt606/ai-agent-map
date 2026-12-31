# Claude Code

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](claude-code.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/claude-code.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：Claude Code 是 Anthropic 的编程 agent，主要在终端和 IDE 里用，也有桌面版和网页版，能直接读写你的代码、执行命令。适合想边聊边改代码的人；它不开源，权限和运行环境要自己管。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | Anthropic |
| 路线 | 本地和 IDE 优先的直接执行型 coding agent |
| 是否开源 | 否 |
| 最适合 | 高频本地 coding 协作 |
| 主要代价 | 权限、环境和操作节奏仍然要自己管 |
| 官网 | https://code.claude.com/docs/en/overview |

## 什么时候选它

- 你想在本地仓库里边聊边改、边跑命令边修问题。
- 你希望 instructions、MCP、subagents 能在一条工作流里配合使用。
- 你不想把整个开发流程搬到另一个平台上。

## 什么时候别选

- 你只想把任务扔给云端后台，自己回来收结果。
- 你需要完全开源、自托管的整套方案。
- 你不想自己管理权限、工具接入和本地环境。
- 你希望不改设置就能逐项确认。从 v2.1.283 起，终端和 VS Code 会话[默认以 auto 模式启动](https://code.claude.com/docs/en/permission-modes)，由分类器模型代替你审查操作；Manual 模式才会先问你。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| Tool use | 强 | 读写代码、执行命令、接开发工具是核心体验 |
| Code execution | 强 | 终端 loop 是产品主轴之一 |
| MCP | 强 | 很适合把专用工具接进本地工作流 |
| Subagents | 强 | 适合做分工和上下文隔离 |
| Scheduling | 中 | 有后台和定时路径，但不是主要心智模型 |

## 2026 年模型与产品动态

2026 年年中，Claude Code 底下的模型层变动很大，选型逻辑里现在多了一个"额度预算"问题：

- **2026-05-28 —— Opus 4.8**：修复了 Opus 4.7 的注释啰嗦和 tool-calling 问题，并推出 **Dynamic workflows**（研究预览）——Claude 先规划工作，然后在单个 Claude Code 会话里并行跑数百个 subagent。
- **2026-06-09 —— [Claude Fable 5](claude-fable-5.md)**：Anthropic 首个 Mythos 级模型（位于 Opus 之上的新等级）成为 Claude Code 中 Pro / Max 订阅的默认模型。
- **2026-06-12 → 07-01**：Fable 5 因短暂的美国出口管制全球下架，7 月 1 日在更严格的安全分类器后面恢复——被拦截的请求会自动回退到 Opus 4.8。
- **2026-07-07 起**：Fable 5 不再包含在订阅内，改为按量计费的 usage credits——Claude Code 的实际能力上限现在取决于你的额度预算。
- **2026-07-24 —— [Claude Opus 5](claude-opus-5.md)**：接替 Opus 4.8 成为按量天花板之下的可靠默认档——1M 上下文既是默认也是上限，并成为 Claude Max 的默认模型。被安全分类器拦下的请求仍然回退到 Opus 4.8。
- **2026-08-06 —— 自托管环境（公开 beta）**：会话可以跑在你自己的基础设施上，在你自己的网络里、紧挨内部服务与工具链，而不是 Anthropic 托管的算力。仅限 Team 与 Enterprise 计划，**默认关闭**，使用零数据保留（ZDR）的组织不可用。这缩小了"什么时候不要选它"里点出的那道口子，但没有填平：执行可以是你的了，模型和客户端仍然不是。
- **2026-09-01 —— [Fable 5.1](claude-fable-5.md)**：网安类误报少约 60%。
- **2026-09-22 Opus 5.5**：Claude Code `v2.1.280` 把 Opus 5.5 设为默认 Opus 模型，1M 上下文。Anthropic 的说法是它在多数工作上达到 Fable 5.1 的水平。见[基准与计费](../comparisons/benchmarks-and-billing.md)。
- **2026-09-28 Sonnet 5.5**：`2.1.284` 把 Sonnet 5.5 设为默认 Sonnet 模型（1M 上下文）；它在 Terminal-Bench 4.0 上的 70.6% 还高过 Opus 5.5 的 66.4%。
- **2026-10-07 Haiku 5.5**：`v2.1.293` 加入 Haiku 5.5，Opus 和 Sonnet 的默认不变。
- **2026-11-09 [Fable 5.2](claude-fable-5.md)**：`2.1.321` 把 Fable 5.2 设为默认 Fable 模型（1M 上下文），并把已保存的 Fable 5.1 选择迁到 `fable` 别名：Pro、Max 立即生效，Team、Enterprise 在组织允许后生效；用 `/model claude-fable-5-1` 可切回。Opus 和 Sonnet 的默认没变。
- **2026-12-21 Opus 5.6 与 Sonnet 5.6**：`v2.1.354` 在 "most plans and providers" 上把它们设为默认 Opus 和 Sonnet（1M 上下文），并把保存在账号里的 5.5 选择迁过去；设置里写死的模型 id 不动。两者都从 medium 推理强度开始。Enterprise 方案的默认暂时仍是 Opus 5.5，5.6 要管理员开启后才能选。Opus 5.6 要求数据保留，除非你的组织已获准零数据保留；想留在 Opus 5.5，可设 `ANTHROPIC_DEFAULT_OPUS_MODEL` 或用 `/model claude-opus-5-5`。

## 使用代价

复杂度是 Medium。上手不算难，真正的门槛在于怎么写好项目指令、怎么限制权限、怎么把 MCP 和 subagents 用得不混乱。2026 年 7 月起，"花 [Fable](claude-fable-5.md) 额度（11 月 9 日起为 5.2） vs 留在默认的 Opus"（12 月 21 日起多数方案是 5.6）也是使用成本决策的一部分。

## 最后一句

Claude Code 更像“长期可用的开发增强层”，不是一次性任务投递箱——而且 2026 年年中之后，它的能力上限变成了按任务做的模型选择（花额度用 [Fable 5.2](claude-fable-5.md)，多数方案的默认 Opus 是 5.6、默认 Sonnet 是 5.6），不再是固定属性。