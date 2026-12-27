# SWE-agent

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](swe-agent.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/swe-agent.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话定位：SWE-agent 是 SWE-bench 团队 2024 年的研究型 agent，现已被 [mini-swe-agent](mini-swe-agent.md) 取代，团队推荐改用后者。

## 快速看点

| 项目 | 结论 |
| --- | --- |
| 厂商 | Princeton + Stanford NLP（John Yang、Carlos Jimenez、Kilian Lieret 等） |
| 路线 | Agent harness 框架——研究参考 |
| 开源 | 是（MIT，Python） |
| 适合谁 | 做 SWE-bench / SWE-bench-Verified 研究、想要 single-YAML 配置可改的研究者和工程师 |
| 主要代价 | 已被取代：最后一个版本是 v1.1.0（2025 年 5 月），之后只有小修 |
| GitHub 仓库 | https://github.com/SWE-agent/SWE-agent |

## 什么时候选它

- 你要复现或扩展已发表的 SWE-agent 结果。
- 你想要一份可 hack 的 single-YAML 配置，prompting 策略、工具集和命令表面都在同一个文件里。
- 你需要 EnIGMA，也就是它做安全（CTF）任务的模式。它只能用旧的 v0.7，1.x 不支持。

## 什么时候不选

- 你要的是最精简的 harness——同一个团队的 [mini-swe-agent](mini-swe-agent.md) 已经是接班产品，上游 README 自己写了"大部分当前开发精力在 mini-swe-agent"。
- 你想要打磨过的成品 UI——SWE-agent 是研究工具，不是开发者产品。
- 你要的是开箱即用、provider 覆盖广、工具生态丰富——[OpenHarness](openharness.md) 和 [Pi](pi.md) 在日常使用上更顺手。

## 能力轮廓

| 维度 | 评估 | 说明 |
| --- | --- | --- |
| 研究可复现 | 强 | 已发表的 SWE-agent 结果以它为准 |
| 配置表面 | 非常强 | 一份 YAML 控制 prompting、tools、agent 行为 |
| 多用途 | 中 | GitHub issue 和编程竞赛；CTF 只支持 v0.7 |
| 模型 provider 灵活度 | 强 | 支持任意 LM provider |
| 上游维护 | 弱 | 已被取代，团队推荐 mini-swe-agent |

## 使用成本

复杂度：中。single-YAML 设计让做实验/改 prompt 都很便宜，但代码比 mini-swe-agent 重，文档也是研究级。你得到的是研究代码，不是打磨过的产品。

## 底线

只在复现旧结果，或要试验自定义工具和历史处理器时选它。新项目请按团队自己的建议，用 [mini-swe-agent](mini-swe-agent.md)。
