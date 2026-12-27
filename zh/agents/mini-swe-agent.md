# mini-swe-agent

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](mini-swe-agent.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/mini-swe-agent.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话定位：mini-swe-agent 是一个故意做得很小的 Python coding agent。它已经取代 [SWE-agent](swe-agent.md)，同一团队默认推荐用它。

## 快速看点

| 项目 | 结论 |
| --- | --- |
| 厂商 | Princeton + Stanford NLP（和 [SWE-agent](swe-agent.md) 同一团队） |
| 路线 | Agent harness 框架——极简参考 |
| 开源 | 是（MIT，Python） |
| 适合谁 | 想要最小可信 harness——一坐能读完、一下午能改完 |
| 主要代价 | "没有大 config、没有大型 monorepo"是设计立场——要打磨或要全功能就不是这个项目 |
| GitHub 仓库 | https://github.com/SWE-agent/mini-swe-agent |

## 什么时候选它

- 你想一次读完核心 agent loop。项目自称 agent 类约 100 行，另有几个小的模型和环境模块。
- 你想要一个简单的 SWE-bench 基线：SWE-bench Verified >74% 是项目自报的数字，取决于所用模型。
- 你想要上游推荐的 SWE-agent 接班版本——SWE-agent 自己的 README 写得很清楚：「主要开发精力」在这里。
- 你的工作流是 fork 改而不是 config 调——半天就能把整个东西重写。

## 什么时候不选

- 你要的 CLI 要自带工具、插件、skills——[OpenHarness](openharness.md)、[Pi](pi.md)、[OpenHands](openhands.md) 更厚但更完整。
- 你想开箱即用对接 anthropics/skills 或 MCP——mini-swe-agent 故意省掉了这一层。

## 能力轮廓

| 维度 | 评估 | 说明 |
| --- | --- | --- |
| 可读性 | 非常强 | 整个 agent loop 就是一个短文件 |
| SWE-bench Verified 分数 | 强 | >74%，项目自报，取决于所用模型 |
| 可 fork 性 | 非常强 | "radically simple"就是它的设计哲学 |
| 工具 / skill 生态 | 故意很轻 | 这是设计——其他部分由你自己补 |
| 维护 | 强 | 3.0 和 3.1 版都在 2026 年 12 月发布 |

## 使用成本

复杂度：低。整个代码库小到可以审计一遍。代价是"没有的那些东西"——没有插件系统、没有 MCP 或 skills、没有图形界面应用。要生产辅助就自己写，或选别的 harness。

## 底线

SWE-agent 团队说 mini-swe-agent 已经取代 [SWE-agent](swe-agent.md)，并默认推荐用它。`mini` 命令行默认每条命令都先问你，可以关闭；不选容器环境时，它直接在你的机器上运行。想要 MCP、skills 和工具生态，看 [OpenHarness](openharness.md) 或 [Pi](pi.md)。
