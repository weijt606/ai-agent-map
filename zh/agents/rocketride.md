# RocketRide

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](rocketride.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/rocketride.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话判断：RocketRide 是一个开源引擎，用来运行 AI 流水线和 agent。你在 VS Code 里画出步骤，或者直接写成 JSON；引擎可以跑在你的电脑、你的服务器或厂商的云上，再由你的应用来调用。

> **2027-01-01 核实：** 本档案依据官方文档、安全公告和服务器 3.7.0 的源代码写成，我们没有安装运行。向本图推荐它的人是 RocketRide 的开发者或为其厂商工作。我们没有找到独立测试，所以速度和生产可用性的说法都来自厂商自己。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | Aparavi Software AG（许可证里的署名） |
| 路线 | 运行时 & 工具：带可视化构建器的流水线和 agent 引擎 |
| 仓库 | [`rocketride-org/rocketride-server`](https://github.com/rocketride-org/rocketride-server)：2027-01-01 共 19,761 star，创建于 2026 年 2 月 |
| 是否开源 | 是，引擎、节点和 SDK 都是 MIT。捆绑的第三方组件沿用[各自的许可证](https://github.com/rocketride-org/rocketride-server/blob/develop/NOTICE) |
| 版本 | 最新稳定版是服务器 3.7.0（2026 年 12 月）。4.0.0 还是预发布版 |
| 在哪运行 | Linux（x64）、Apple 芯片的 macOS、Windows（x64）、Docker（只有 amd64 镜像）、Kubernetes，或付费的 RocketRide Cloud |
| 模型 | 有 OpenAI、Anthropic、Google、DeepSeek、Qwen、Mistral 等节点，可通过 Ollama 用本地模型，也可接任何兼容 OpenAI 的 API |
| 最适合 | 想把文档处理、检索和 agent 步骤放进同一个服务，供多个应用调用的开发者 |
| 主要代价 | 要多运行和更新一个引擎。运行中不能暂停等人，引擎停止后也不能接着跑 |
| 官方网站 | https://rocketride.ai |
| GitHub 仓库 | https://github.com/rocketride-org/rocketride-server |

## 什么时候选它

- 你的任务有好几步，比如读文档、从图片里提取文字、去掉个人信息、检索，再去问模型。
- 你想让一个引擎服务多个调用方：webhook、Python 或 TypeScript 应用，或者通过 MCP 连接的编码 agent。
- 你想要可视化构建器，同时希望结果是一个 JSON 文件，能放进 git 里评审。
- 你需要自己运行。本地引擎不用注册账号，官方那个清除文档里个人信息的示例用的是本地模型。

## 什么时候别选

- 只是一个脚本调用一次模型。RocketRide [自己的指南](https://docs.rocketride.ai/guides/when-to-use-rocketride)也建议直接调用模型。
- 运行中必须等人确认，或崩溃后要接着跑。这两点都没有内置：引擎一停，这次运行就丢了。[LangGraph](langgraph.md) 会保存状态，也能暂停。
- 你想保留已经写好的 CrewAI、LangChain 或 LlamaIndex 代码。RocketRide 有这些框架的节点，但你要在节点设置里[重新搭一遍 agent](https://docs.rocketride.ai/guides/framework-agents)，原有代码不会导入。
- 你主要想连接日常业务应用。[n8n](n8n.md) 现成的连接更多。

## 能力侧写

| 维度 | 判断 | 说明 |
| --- | --- | --- |
| 流水线 | 很强 | 有模型、检索数据库、文字识别、去除个人信息等步骤，步骤之间有类型检查。流水线图本身不能循环，循环发生在 agent 内部 |
| Agent | 中等 | 自带的 agent 节点会做计划、并行调用工具，也能调用其他 agent，但项目把它标为实验性。CrewAI、LangChain、LlamaIndex 和 Deep Agents 各有单独的节点 |
| 记忆 | 有限 | 没有内置的对话存储。由你的应用附上历史消息，或接一个 Mem0 之类的记忆工具 |
| 人工审批 | 有限 | 运行中没有审批步骤。你的应用可以在两次运行之间审批，部分模型节点也支持逐个审批工具调用。还可以调用一个会等待的 [n8n](n8n.md) 工作流 |
| 工具与接入 | 强 | 工具节点包括 GitHub、Slack、HTTP 和 MCP。调用方可以用 webhook、SDK、聊天页面或 MCP |
| 代码执行 | 中等 | 一个受限的 Python 工具，默认不能访问文件和网络 |
| 定时 | 中等 | 部署后的流水线可以按 cron 定时运行 |
| 部署控制 | 很强 | 自托管引擎和云端用同一种文件格式。少数节点只能在其中一边使用 |

## 安全

**请使用服务器 3.7.0 或更新版本。** 在 3.7.0 之前，启动时没有设置 API key 的引擎会[把任何 key 都当成最高管理员](https://github.com/rocketride-org/rocketride-server/security/advisories/GHSA-xvjc-5h4m-48v8)。官方 Docker 镜像监听所有网络地址，而附带的 Docker Compose 和 Helm 文件没有设置 key。项目把它评为严重漏洞，已在 3.7.0 修复。设置了 key 或只在本机监听的引擎不受影响，云服务也不受影响。如果你用的是 VS Code 扩展的 Docker 模式，扩展也要一起更新。

**注意 key 的设置名。** 4.0 把引擎上的这个设置从 `ROCKETRIDE_APIKEY` 改名为 `RR_APIKEY`。2027-01-01 的 [Docker 指南](https://docs.rocketride.ai/operate/self-hosting/docker)已经使用新名字，而标签为 `latest` 的镜像仍是 3.7.0，它的源代码只读取旧名字。按代码判断，用指南里的命令启动 3.7.0，它应该会拒绝启动。3.7.0 请设置 `ROCKETRIDE_APIKEY`，4.0 请设置 `RR_APIKEY`。值要足够长、足够随机；如果要通过 MCP 连接，要以 `rr_` 开头。

除非已经设置 key，并在前面加了加密（TLS），否则请让 5565 端口只对本机开放。

## 使用代价

中等。VS Code 扩展可以替你下载并启动本地引擎。放到服务器上，你还要管理 key、更新和存储。有两个未关闭的 issue 值得先看。一是[有几个节点在任务失败时仍报告成功](https://github.com/rocketride-org/rocketride-server/issues/3860)，其中一部分已为 4.0 修复。二是部分节点（包括去除个人信息的节点）[在没有 GPU 的 Linux 机器上也会安装 GPU 软件](https://github.com/rocketride-org/rocketride-server/issues/1697)，厂商在自己的一台云服务器上测得 6.6 GB。

项目更新很快，官网文档写的可能是下一个版本，而不是你装的那个。请固定版本，升级前先看[更新日志](https://github.com/rocketride-org/rocketride-server/blob/develop/CHANGELOG.md)，因为流水线的文件格式可能会变。

## 最后一句

如果文档处理和 agent 应该放在同一个能自己托管的服务里，可以考虑 RocketRide。正式依赖它之前，先用自己的文档测试，并确认失败时会如实报错。需要暂停和接续的任务选 [LangGraph](langgraph.md)，用 Python 做检索流水线选 [Haystack](haystack.md)，连接业务应用选 [n8n](n8n.md)。
