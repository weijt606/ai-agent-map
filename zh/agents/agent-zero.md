# Agent Zero

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](agent-zero.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/agent-zero.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：Agent Zero 是一个自托管的通用 agent，有自己的 Linux 工作环境，靠终端、浏览器和桌面应用完成任务。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | Jan Tomasek / agent0ai |
| 路线 | 通用自主 agent 框架 |
| 是否开源 | 是，[MIT](https://github.com/agent0ai/agent-zero/blob/HEAD/LICENSE) |
| 最适合 | 想要一个自带完整 Linux 工作环境、模型可以自己选的自主 agent 的开发者 |
| 主要代价 | 只能自托管，无企业支持，需要调优才能得到精确输出 |
| 官网 | https://www.agent-zero.ai |
| GitHub 仓库 | https://github.com/agent0ai/agent-zero |

## 什么时候选它

- 你想让 agent 在自己的 Linux 环境里干活：写代码并运行、上网、编辑文档，你可以旁观，也可以随时接手。
- 你需要模型灵活性——OpenAI、Anthropic、Groq、Ollama 等，通过 LiteLLM 接入。
- 你想要多 agent 协作，agent 能生成子 agent 分担任务。
- 你想要能跨对话保留、还能按项目分开的记忆，并且愿意定期检查和清理。
- 你能接受自托管和自己调优。

## 什么时候别选

- 你需要生产级企业支持和 SLA。
- 你想要零配置的托管 SaaS。
- 你的硬件资源有限——本地模型需要 8GB+ RAM。
- 你想要打磨和可预测性，而不是自主性和灵活性。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| 工具与工作环境 | 很强 | 同一个 Linux 环境里有终端、浏览器和桌面应用；可通过插件或 MCP 添加更多工具 |
| 自主执行 | 强 | 多步、自我纠正 |
| 多 agent | 强 | 生成子 agent 分担任务 |
| 持久记忆 | 中 | 默认自动保存和召回，但项目的[记忆指南](https://github.com/agent0ai/agent-zero/blob/main/docs/guides/memory.md)提醒需要人工整理 |
| 模型无关 | 很强 | 通过 LiteLLM 支持任意 provider |
| 插件生态 | 中 | 近期版本加入了 Plugin Hub |
| 企业就绪 | 弱 | 无商业支持或 SLA |

## 使用代价

复杂度 Medium 到 High。用 Docker + Ollama 大约 10 分钟就能跑起来，但后续的模型选择和 prompt 调优靠你自己。成本来自 LLM API token 或 VPS 费用。

## 最后一句

Agent Zero 适合想让自主 agent 用上一整套 Linux 环境、也愿意自己部署的开发者。代价是：没有企业支持、没有托管选项，调优归你。
