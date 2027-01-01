# 市场事件

[English](../market-events.md) | [中文](market-events.md)

重塑 agent 选型格局的结构性事件——模型发布、产品合并、浪潮——新的在前。每周的逐窗口记录在 [agents/README.md](agents/README.md) 的"市场事件"时间线里；本页保存长期有效的档案。

## 2026-12-23 → 12-30 —— Google 披露一起涉及 Gemini 代码的入侵，没看到新的旗舰模型

**Google 12 月 29 日披露，有人复制了两个 Gemini 模型的代码。** 12 月 24 日和 25 日，攻击者在一个独立的云端测试环境里"exploited a vulnerability involving an employee credential"（利用了一个涉及员工凭据的漏洞），拿到了 Gemini 4 Hydrogen 和 Gemini 4 Carbon 的"copies of code from versions of"（部分版本的代码副本）。Google 说没有迹象表明模型被篡改、有内部人员参与，或客户、用户、训练数据被未授权访问；它已切断访问，正在配合执法部门，产品运行正常；也没有迹象显示其他模型（包括未发布的）被访问。声明说的是代码，没有提到模型权重，也没有要求用户做什么。

**这个窗口里，本地图在能读到的厂商页面上没看到新的旗舰语言模型。** 另外有三个发布：OpenAI 12 月 23 日给 ChatGPT 和 [Codex](agents/codex.md) 加上声音生成，用的是一个从文字生成音频的新模型，付费方案可用，API 暂不提供；智谱 12 月 23 日放出已有模型 GLM-5.4 的权重；腾讯 12 月 24 日放出 Hy4.1 flash 的权重。xAI 的新闻页返回错误，读到的 Meta AI 博客是过期的副本，所以这两家没有覆盖。

**上期漏记的两件事。** 月之暗面 12 月 22 日发布 **Kimi K3.2 Flash**，一个更小更快的模型，1M 上下文，支持图片和视频输入，已在 [Kimi Code](agents/kimi-code.md)、[Kimi Work](agents/kimi-work.md) 和 Kimi 应用里可用；API 之后已经开放，开放权重仍承诺"in the coming weeks"（未来几周）。月之暗面说更难的任务仍是 K3.1 Pro 更强，还提醒 K3.2 Flash"may occasionally explore files or directories outside the scope of a task"（偶尔会查看任务范围之外的文件或目录），所以要设好边界或沙箱。[Devin](agents/devin.md) 的开发商 Cognition 12 月 16 日宣布收购安全公司 Zellic 及其 V12 系统。

**编码 agent：默认值和权限。** [T3 Code](agents/t3-code.md) `v0.1.18`（12 月 26 日）把 Claude 默认从 Opus 5.5 换成 Opus 5.6，并内置 GitHub Copilot，默认关闭。[OpenCode](agents/opencode.md) `v2.7.0`（12 月 29 日）去掉 `webfetch` 工具，改用 Code Mode 里的 `fetch()`，仍受 `webfetch` 权限控制；内置的 `explore` agent 默认可以用 `execute`，而禁用了 `execute` 的自定义 agent 不能再直接抓网页。[Hermes Agent](agents/hermes-agent.md) `v1.1.0`（12 月 23 日）改了好几个默认：安全的插件更新每天自动安装，需要新权限的大多会等你确认；goal 最多跑 250 轮（原来 20 轮），语言服务器默认关闭，skills.sh 和 ClawHub 不再是 skill 来源。[Orca](agents/orca.md) `v1.4.322`（12 月 24 日）允许团队关掉成员的 Full access，只管由 Orca 启动的 agent，仍有几处管不到。[Paseo](agents/paseo.md) `v0.23.0`（12 月 28 日）的朗读回复不再支持 OpenAI 官方的文字转语音。[GitHub Copilot](agents/github-copilot.md) 的 JetBrains 版 12 月 24 日正式开放辅助审批（assisted approvals）。

**个人 agent：12 月早些时候的变化，这期补记。** [Claude Duet](agents/claude-duet.md) 12 月 10 日结束研究预览。[ChatGPT dots](agents/chatgpt-dots.md) 12 月 2 日向 Plus 开放，欧洲经济区、英国和瑞士的 Pro 用户也能用了。[Skydive](agents/openai-skydive.md) 12 月 18 日上了 Windows。细节见[个人 agent 对比](comparisons/personal-agents.md)。

**安全：五条公告，都是 [Hermes Agent](agents/hermes-agent.md) 的**（12 月 29–30 日）。High：`hermes sessions recover --allow-partial` 会执行所恢复数据库里夹带的命令（1.1.0 修复）；点一次 dashboard 的 `/chat?learn=` 链接就会执行命令（CVE-2026-153027，0.23.4 修复）；Kanban worker 会从所处理的仓库导入 Python 代码（CVE-2026-154437，1.0.0 修复）。Medium：已拒绝的插件激活可以被绕过（CVE-2026-153029，0.23.4 修复）；开了 host 隔离，模型 provider 插件仍可能加载进 Hermes 进程（CVE-2026-154436，1.0.1 修复）。

**接下来：** [Jules](agents/jules.md) 12 月 31 日关停。OpenAI API 1 月 14 日下线 `gpt-4o`、`gpt-4o-mini`、`gpt-4.1` 和 `gpt-4.1-mini`。1 月 15 日是 [Cline](agents/cline.md) 额度和 ClinePass 的最后一天，OpenAI 同日结束对 Intel Mac 的支持，Gemini API 的 managed agents 同日移除 `Agent.base_environment`。Claude API 1 月 22 日下线 Claude Opus 4.5。

**对选型的影响：** 用 Hermes Agent 的，升到 1.1.0 或更高，并看一遍新的默认值。T3 Code 用户想留在 Opus 5.5，要自己选定。自定义的 OpenCode agent 如果要抓网页，检查它的 `execute` 权限。之前因为候补名单或方案不够而排除 Claude Duet 或 ChatGPT dots 的，可以重新看看；Duet 在欧洲经济区、英国和瑞士仍不可用。

来源：[Google: unauthorized exfiltration from a testing environment](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/), [Kimi K3.2 Flash](https://www.kimi.com/en/blog/kimi-k3-2-flash), [OpenAI Sound system card](https://deploymentsafety.openai.com/sound), [GLM-5.4 weights](https://huggingface.co/zai-org/GLM-5.4), [Hy4.1 flash weights](https://huggingface.co/tencent/Hy4.1-flash), [Kimi platform changelog](https://platform.kimi.ai/docs/platform-changelog.md), [Cline announcement](https://cline.bot/announcement), [T3 Code model.ts at v0.1.18](https://github.com/pingdotgg/t3code/blob/v0.1.18/packages/contracts/src/model.ts), [T3 Code v0.1.18](https://github.com/pingdotgg/t3code/releases/tag/v0.1.18), [OpenCode v2.7.0](https://github.com/anomalyco/opencode/releases/tag/v2.7.0), [Hermes Agent v1.1.0](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.0), [Orca team rule for Full access](https://github.com/stablyai/orca/pull/78808), [Paseo v0.23.0](https://github.com/getpaseo/paseo/releases/tag/v0.23.0), [Copilot for JetBrains, Dec 24](https://blog.github.com/changelog/2026-12-24-automations-cron-trigger-and-more-in-copilot-for-jetbrains/), [Cognition is acquiring Zellic and V12](https://cognition.ai/blog/zellic-joining-cognition), [Gemini API changelog](https://ai.google.dev/gemini-api/docs/changelog), [Anthropic model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations), [OpenAI API deprecations](https://developers.openai.com/api/docs/deprecations), [Jules changelog](https://jules.google/docs/changelog/), [Claude Duet out of research preview](https://claude.com/changelog/claude-duet-out-of-research-preview), [ChatGPT release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes), [Meet Skydive](https://openai.com/index/meet-skydive/), [GHSA-2x44-5wj9-476c](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-2x44-5wj9-476c), [GHSA-hg2m-hp4w-q3cf](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-hg2m-hp4w-q3cf), [GHSA-48fj-w457-wgp8](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-48fj-w457-wgp8), [GHSA-wcx8-m8xm-m9hm](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-wcx8-m8xm-m9hm), [GHSA-frvx-mmpx-494p](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-frvx-mmpx-494p).

## 2026-12-16 → 12-23 —— Claude Opus 5.6 和 Sonnet 5.6 成为 Claude Code 默认，Replit 收购 Cline，Gemini Helium 发布

**Anthropic 12 月 21 日发布 Claude Opus 5.6（`claude-opus-5-6`）和 Claude Sonnet 5.6（`claude-sonnet-5-6`）**。两者都是 1M 上下文、128K 输出，默认推理强度为 medium。Anthropic 自己的表里，Terminal-Bench 4.1 上 Opus 5.6 是 73.0%、Sonnet 5.6 是 67.9%，Opus 5.5 是 69.2%，Fable 5.2 是 68.0%，GPT-6.3 Astra 是 67.3%，Gemini 4 Neon 是 65.2%；FrontierCode 2.0 Main 上两者是 57.6% 和 52.1%（都是 Xhigh 推理强度），Opus 5.5 是 47.3%，Fable 5.2 是 50.2%（Xhigh）。它并非处处领先：AutomationBench 1.5 上 Gemini 4 Neon 以 71.0% 对 63.0% 在前；Sonnet 5.6 在 Terminal-Bench 4.1 上还略低于上一代 Sonnet 5.5（67.9% 对 68.8%），但 FrontierCode 上领先不少（52.1% 对 42.2%）。以上为厂商自报。Anthropic 的模型页现在建议 "for most workloads" 先从 Opus 5.6 开始。切换前先查两件事：**Opus 5.6 要求数据保留 30 天**，除非你的组织符合零数据保留资格；为 5.5 写的代码如果会改动对话的系统提示、工具或更早的消息，可能会出错。新的分类器会把部分请求转给更早的模型，包括大多数密码学研究，Opus 5.6 上还包括语言模型预训练相关的工作。

**[Claude Code](agents/claude-code.md) 当天就换了默认。**`v2.1.354` 在 "most plans and providers" 上把它们设为默认 Opus 和 Sonnet；保存在账号里的 5.5 选择会迁到 5.6，写在设置里的模型 id 不动；两者都从 medium 推理强度开始，不沿用之前保存的档位。Enterprise 方案的默认暂时仍是 Opus 5.5，5.6 要管理员开启后才能选；Bedrock 在欧盟、日本和澳大利亚暂时停在更早的 Opus 和 Sonnet。用 `/model claude-opus-5-5` 可以切回。[GitHub Copilot](agents/github-copilot.md) 里，Opus 5.6 面向 Pro+、Max、Business、Enterprise，Sonnet 5.6 还包括 Pro；没有加入零数据保留的组织，要管理员接受数据保留说明后才能用 Opus 5.6。[Pi](agents/pi.md) `v1.11.0` 加了这两个模型，`anthropic` 默认没变，仍是 Opus 5.5。

**Replit 收购 [Cline](agents/cline.md)**（12 月 16 日公布；上一期当天发布，没有记到）。Replit 称这是它最大的一笔收购，Cline 团队全员立即加入。Cline 说代码继续以 Apache 2.0 开源。关掉的是托管部分：12 月 16 日起停止新注册，订阅不再续费，Cline 额度和 ClinePass 可以用到 2027 年 1 月 15 日。

**Google 12 月 18 日发布 Gemini Helium（`gemini-helium`）**，Gemini API 免费档和付费档都可用，接替 Gemini 4 Hydrogen，1M 上下文，五档思考强度。Anthropic 的表里它在 Terminal-Bench 4.1 上是 60.0%。在 [Antigravity](agents/antigravity.md) 里它面向所有方案，并且是免费、Google AI Plus 和标准 AI Pro 试用账号的默认；Google 的模型页现在还把 Gemini 4 Carbon 列给付费 AI Pro，并把 Gemini 3.8 Flash 从个人方案中去掉。它同日上了 Copilot，Pi 也把它设为 Google AI Ultra provider 的默认。[Gemini CLI](agents/gemini-cli.md) `v0.74.1` 的源码默认仍是 `gemini-2.5-pro`。

**三个新模型不对所有人开放**。OpenAI 的 **GPT-Ada** 通过新计划 **OpenAI Voyager**（12 月 21 日，面向企业和研究机构）提供给伙伴，另有少数 Copilot Business 和 Enterprise 客户可在非公开预览中使用。**GPT-6.2 Cyber**（12 月 21 日）给选定的 Daybreak Red 客户。Google 的 **Gemini Titanium**（12 月 16 日）通过新的 Fairwind Beacon 层级给获批的伙伴。

**开放权重：Mistral 发布 Mistral 5 Flash Preview**（仓库建于 12 月 16 日；总参数 422.1B，激活 24.1B，1M 上下文），同时有一个更小的 Nano 预览版，许可证是它自己的 Mistral 5 Ecosystem Open-Weight License。规划之前先读许可证。

**其他编码 agent 变化。**[Codex CLI](agents/codex.md) `rust-v0.180.0`（12 月 23 日）又把符合条件的工作区写权限会话默认设为自动审批审查：`rust-v0.175.0`（12 月 9 日）先这样改，`rust-v0.176.0`（12 月 10 日）改回由你审批；PR 把范围限定在使用默认端点或可识别的 OpenAI 地址的 OpenAI provider（PR 68884）。OpenAI 将在 2027 年 1 月 15 日结束对 Intel 芯片 Mac 上 ChatGPT 桌面应用、Codex CLI 和 Codex IDE 扩展的支持，已安装的不会被停用。[OpenCode](agents/opencode.md) `v2.6.0`（12 月 17 日）用 Rust 原生桌面应用换掉了 Electron。GitHub Copilot 12 月 18 日如期下线 Kimi K3 和 MAI-Code-1.1-Flash。

**安全：五个被跟踪项目发了公告。**[LiteLLM](agents/litellm.md) 12 月 16–18 日发了 27 条，两条 Critical：GHSA-pr9m-xfj5-j534 让未登录的调用者接管代理管理员（1.108.21 和 1.111.1 修复），GHSA-6g5v-v6mm-qqfv 让任何虚拟 key 绕过请求检查、读到代理凭据（1.108.33、1.112.9、1.113.7、1.114.1 修复）。[eve](agents/eve.md) GHSA-jhmh-wq24-gp3p（Critical，12 月 18 日）：使用内置本地 Workflow world 的自托管部署（Vercel 之外的默认设置），只要工作流端点可达，未登录即可远程执行代码；0.7.0 到 0.83.0 之前的版本受影响。[n8n](agents/n8n.md) 12 月 23 日发了七条，五条 High，其中三条能让成员执行代码（分别经由 Code 节点、Edit Image 节点和 Onfleet 节点），1.123.112、2.50.19、3.7.5、3.8.1 已修复。[Hermes Agent](agents/hermes-agent.md) GHSA-jhq9-2fj9-wjvq（High，12 月 16 日）影响 1.0.0 及更早版本，1.0.1 已修复：dashboard 的 git review 路由可被利用来覆盖文件。[LangGraph](agents/langgraph.md) 发了一条 Low，`langgraph-checkpoint` 4.4.1 修复。

**对选型的影响**：按默认值跑 Claude Code 的人，现在多半已经在用 Opus 5.6：先确认数据保留要求，需要留在 Opus 5.5 就设置 `ANTHROPIC_DEFAULT_OPUS_MODEL`。付费用 Cline 额度或 ClinePass 的人，1 月 15 日前换成自己的 provider key。对外开放 LiteLLM 代理或自托管 eve 服务的人，先升级再细读。在 Intel Mac 上跑 Codex 的人，该安排替代方案了。

来源：[Introducing Claude Opus 5.6 and Claude Sonnet 5.6](https://www.anthropic.com/news/claude-opus-5-6)、[Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview)、[Claude models overview](https://platform.claude.com/docs/en/models/overview)、[Claude Code v2.1.354](https://github.com/anthropics/claude-code/releases/tag/v2.1.354)、[Opus 5.6 and Sonnet 5.6 in GitHub Copilot](https://blog.github.com/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/)、[Pi v1.11.0](https://github.com/earendil-works/pi/releases/tag/v1.11.0)、[Pi model-resolver.ts at v1.11.0](https://github.com/earendil-works/pi/blob/v1.11.0/packages/coding-agent/src/core/model-resolver.ts)、[Replit acquires Cline](https://replit.com/news/replit-acquires-cline)、[Cline is joining Replit](https://cline.bot/announcement)、[Gemini API changelog](https://aistudio.google.com/docs/changelog)、[What's new in Gemini Helium](https://aistudio.google.com/docs/whats-new-gemini-helium)、[Antigravity: Choose a model](https://antigravity.google/docs/models/)、[Gemini Helium in GitHub Copilot](https://blog.github.com/changelog/2026-12-18-gemini-helium-in-github-copilot/)、[Introducing OpenAI Voyager](https://openai.com/index/voyager)、[GPT-Ada in GitHub Copilot](https://blog.github.com/changelog/2026-12-21-gpt-ada-is-now-in-private-preview-for-github-copilot/)、[GPT-6.2 Cyber](https://openai.com/index/introducing-gpt-6-2-cyber)、[Gemini Titanium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)、[Mistral 5 Flash Preview model card](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)、[openai/codex rust-v0.176.0](https://github.com/openai/codex/releases/tag/rust-v0.176.0)、[openai/codex rust-v0.180.0](https://github.com/openai/codex/releases/tag/rust-v0.180.0)、[openai/codex PR 68884](https://github.com/openai/codex/pull/68884)、[ChatGPT release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)、[OpenCode v2.6.0](https://github.com/anomalyco/opencode/releases/tag/v2.6.0)、[google-gemini/gemini-cli v0.74.1](https://github.com/google-gemini/gemini-cli/releases/tag/v0.74.1)、[Copilot models deprecated on December 18](https://blog.github.com/changelog/2026-12-18-github-copilot-models-deprecated-on-december-18-2026/)、[GHSA-pr9m-xfj5-j534](https://github.com/BerriAI/litellm/security/advisories/GHSA-pr9m-xfj5-j534)、[GHSA-6g5v-v6mm-qqfv](https://github.com/BerriAI/litellm/security/advisories/GHSA-6g5v-v6mm-qqfv)、[GHSA-jhmh-wq24-gp3p](https://github.com/vercel/eve/security/advisories/GHSA-jhmh-wq24-gp3p)、[GHSA-2mww-g3mx-q2gq](https://github.com/n8n-io/n8n/security/advisories/GHSA-2mww-g3mx-q2gq)、[GHSA-grmv-q83v-hvpr](https://github.com/n8n-io/n8n/security/advisories/GHSA-grmv-q83v-hvpr)、[GHSA-74cg-w924-5fhq](https://github.com/n8n-io/n8n/security/advisories/GHSA-74cg-w924-5fhq)、[GHSA-jhq9-2fj9-wjvq](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-jhq9-2fj9-wjvq)、[GHSA-p437-qqcj-92cc](https://github.com/langchain-ai/langgraph/security/advisories/GHSA-p437-qqcj-92cc)。

## 2026-12-09 → 12-16 —— Codex 把 GPT-6.3 Astra 设为默认，DeepSeek 更新 V4.1-Flash，Copilot 下线五个模型

**GPT-6.3 Astra 发布当天就成了 Codex CLI 的默认。**OpenAI 12 月 11 日把 GPT-6.3 Astra（`gpt-6.3-astra`）加进 Responses API 和 Chat Completions，上下文 1,050,000 token；模型页没给基准分。[Codex CLI](agents/codex.md) `rust-v0.177.3`（12 月 11 日）把它设为 "the default model in the bundled catalog"（PR 67276），替掉 `rust-v0.171.0`（11 月 20 日）以来的默认 GPT-6.2 Sol。`rust-v0.178.0`（12 月 15 日）又让没有配置模型的合格个人与企业账号新建对话时 "default to GPT-6.3 Astra"（PR 67370、67380）。同日它上了 [GitHub Copilot](agents/github-copilot.md)（Pro+、Max、Business、Enterprise），[Pi](agents/pi.md) `v1.10.0` 把它加进 `openai` 和 `openai-codex` 两个 provider，但没设为默认。12 月 14 日起，Plus、Pro 和 Business 的 ChatGPT 与 Codex 共用一份用量额度。

**[Goose](agents/goose.md) 换了 Anthropic 默认。**`v1.63.0`（12 月 10 日）："Default to Claude Sonnet 5.5 for Anthropic provider"（PR 14126）。其他被跟踪的编码 agent 在正式版里都没换主默认模型。[Claude Code](agents/claude-code.md) 改的是权限：`v2.1.341` 起沙箱里的命令默认不再读取保存的 SSH、云服务等登录凭据（Claude Desktop 里暂缓）；`v2.1.345` 起 auto 模式像对待其他命令一样检查沙箱里的 Bash 命令（`sandbox.autoAllowBashIfSandboxed` 不再放行它们），并忽略 skill、命令和 agent 自带 hook 给出的批准；`v2.1.347` 起在 Agent SDK 应用和 GitHub Actions 里，带 shell 语法的只读 Bash 命令需要应用授权或 `Bash` allow 规则。[Gemini CLI](agents/gemini-cli.md) `v0.74.0` 的源码默认仍是 `gemini-2.5-pro`。Earendil 12 月 10 日推出 Radius，这是 Pi 的可选付费服务，先从推理做起；Pi `v1.9.1` 把 Radius 自己的默认设为 `deepseek-v4.1-flash`，Pi 各 provider 的默认没变。

**DeepSeek 发布 DeepSeek-V4.1-Flash-1214**（12 月 12 日，MIT），开放权重，模型卡说它是 "an upgraded release building on DeepSeek-V4.1-Flash and DeepSeek-V4.1-Flash-1017"。DeepSeek 自己的表里 Terminal-Bench 4.1 为 61.1，1017 版是 39.2，并注明编码 agent 类基准 "are evaluated using the Claude Code harness"。厂商自报。

**按计划的下线都执行了，只有一个日期后移。**GitHub Copilot 12 月 14 日下线五个模型：Claude Fable 5（由 Fable 5.2 接替）、Claude Haiku 4.5（由 Haiku 5.5 接替，个人年付订阅保留）、Gemini 3.8 Flash（由 Gemini 4 Hydrogen 接替）、Gemini 4 Argon（由 Gemini 4 Carbon 接替）、Grok 4.6（由 Grok 4.7 接替）。**提前公告里排在 12 月 14 日的 Kimi K3 改到 12 月 18 日**，也就是 GitHub 11 月 17 日给 MAI-Code-1.1-Flash 云端模型定的下线日。Copilot 12 月 15 日加了 Kimi K3.1 Pro。Gemini API 上，`gemini-4-argon` 自 12 月 15 日起弃用：已有项目的请求路由到 `gemini-4-carbon`，新项目不能再调用。GitHub 12 月 15 日还推出了 Noodles 技术预览，称它是 "a living workspace on GitHub built for humans and coding agents working together"。Anthropic、Google 和 xAI 没有发布新的编码模型。

**安全：四个被跟踪项目发了公告。**[OpenCode](agents/opencode.md) GHSA-6rrh-crf8-pfvx（High，12 月 12 日）：网页可以让本地 OpenCode Web UI 通过 `/api/fs/read` 以自己的源提供一个下载来的 HTML 文件，进而远程执行代码；受影响的是 `@opencode/cli` 2.0.0 到 2.2.6 之前，2.2.6 已修复。[Paseo](agents/paseo.md) 发了八条（四条 High，12 月 11–13 日），其中有无密码 Unix socket 守护进程上不需认证的 `/mcp/agents` 端点，以及打包的 Electron 受 CVE-2026-115570 影响；`@getpaseo/server` 0.21.0 与 Paseo Desktop 0.21.2 已修复。[ZeroClaw](agents/zeroclaw.md) GHSA-cmrm-r89p-x8pf（High，12 月 10 日）：命令前面加 `PATH=` 这类 `NAME=value` 赋值，agent 就能绕过 shell 白名单；0.8.6 已修复。[n8n](agents/n8n.md) 12 月 10 日发了八条，两条 High：凭据字段表达式导致的存储型跨站脚本（2.50.9、3.5.6、3.6.1 已修复），以及通过 item 数据路径的原型污染，能让成员在主机上执行代码（1.123.106、2.50.9、3.5.6、3.6.1 已修复）。

**一个被跟踪仓库搬了家：**[Understand Anything](agents/understand-anything.md) 从 `Egonex-AI/Understand-Anything` 移到 `KnowifyLab/Understand-Anything`，旧地址会跳转。

**对选型的影响：**如果你跑 Codex CLI 没有钉死模型，现在用的是 GPT-6.3 Astra；想留在 GPT-6.2 Sol 就钉死模型 id。用 Anthropic provider 且没设模型的 Goose 用户会换到 Sonnet 5.5。跑 OpenCode Web UI 的升级到 2.2.6 或更新；Paseo 用户升级到 server 0.21.0 与 Desktop 0.21.2，ZeroClaw 用户升级到 0.8.6。钉死 Kimi K3 的 Copilot 工作流还有到 12 月 18 日的时间。

来源：[OpenAI API changelog](https://developers.openai.com/api/docs/changelog)、[GPT-6.3 Astra 模型页](https://developers.openai.com/api/docs/models/gpt-6.3-astra)、[openai/codex rust-v0.177.3](https://github.com/openai/codex/releases/tag/rust-v0.177.3)、[openai/codex rust-v0.178.0](https://github.com/openai/codex/releases/tag/rust-v0.178.0)、[Codex changelog](https://learn.chatgpt.com/docs/changelog)、[GPT-6.3 Astra in GitHub Copilot](https://blog.github.com/changelog/2026-12-11-gpt-6-3-astra-in-github-copilot/)、[Pi v1.10.0](https://github.com/earendil-works/pi/releases/tag/v1.10.0)、[Pi v1.9.1](https://github.com/earendil-works/pi/releases/tag/v1.9.1)、[Radius](https://earendil.com/posts/radius/)、[Goose v1.63.0](https://github.com/aaif-goose/goose/releases/tag/v1.63.0)、[Claude Code changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)、[google-gemini/gemini-cli v0.74.0](https://github.com/google-gemini/gemini-cli/releases/tag/v0.74.0)、[DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)、[Copilot 12 月 14 日下线模型](https://blog.github.com/changelog/2026-12-15-github-copilot-models-deprecated-on-december-14-2026/)、[Kimi K3.1 Pro in GitHub Copilot](https://blog.github.com/changelog/2026-12-15-kimi-k3-1-pro-is-now-available-in-github-copilot/)、[GitHub Noodles](https://blog.github.com/changelog/2026-12-15-github-noodles-in-technical-preview/)、[MAI-Code-1.1-Flash 下线公告](https://blog.github.com/changelog/2026-11-17-upcoming-deprecation-of-mai-code-1-1-flash-in-december/)、[Gemini API changelog](https://aistudio.google.com/docs/changelog)、[GHSA-6rrh-crf8-pfvx](https://github.com/anomalyco/opencode/security/advisories/GHSA-6rrh-crf8-pfvx)、[Paseo 安全公告](https://github.com/getpaseo/paseo/security/advisories)、[GHSA-cmrm-r89p-x8pf](https://github.com/zeroclaw-labs/zeroclaw/security/advisories/GHSA-cmrm-r89p-x8pf)、[n8n 安全公告](https://github.com/n8n-io/n8n/security/advisories)。

## 2026-12-03 → 12-09 —— Codex 把一部分审批交给自动审查，Hermes Agent 到了 1.0，Qwen4 首批开放权重

**Codex CLI 改的是审批默认值，不是模型默认值。***（2026-12-23 更新：`rust-v0.176.0` 于 12 月 10 日撤回了这项改动，`rust-v0.180.0` 于 12 月 23 日恢复。）*`rust-v0.175.0`（12 月 9 日）在没有设置 `approvals_reviewer` 时，对使用 OpenAI 模型提供方、有工作区写权限、审批策略是 `on-request` 或 granular 的会话，默认用 `auto_review`（PR 65236）。它依赖的 `guardian_approval` 功能已是正式功能，默认开启。其他会话默认仍然问你；显式设置 `approvals_reviewer = "user"` 就能让每次审批都由人来看。打包模型仍是 GPT-6.2 Sol。`rust-v0.174.0`（12 月 4 日）把 OpenAI 模型的自动推理摘要设成了终端里的默认。

**[Hermes Agent](agents/hermes-agent.md) 发布 `v1.0.0`**（"The Olympus Release"，12 月 8 日），汇总了 `v0.23.1`–`v0.23.6`。发布说明的重点：重新设计的桌面端和网页端，默认启用，登录后 Hermes Cloud 机器会自动出现；新安装默认登录即启动；subagent 崩溃后可以接着跑（开启后自动接回）；还有一个默认关闭的选项，让远程或 Cloud 上的 agent 可以在打开桌面应用的那台电脑上执行命令、编辑文件、操作屏幕，"only when you allow it"（需要你允许）。12 月 7 日它发布了 GHSA-rfch-f32v-386j（Medium）：用 `--no-enable` 安装的插件，只要自称是某个已启用插件的名字就能运行，这是对之前一条公告修复不完整；影响 `0.23.3` 及更早版本，`0.23.4` 已修复。

**Qwen 12 月 3 日发布 Qwen4-35B-A3B**（Apache-2.0）：开放权重，总参数 35B、激活 3B，线性注意力与稀疏注意力混合的结构，原生 100 万 token 上下文；模型卡说 Qwen4 开放模型系列"is now on its way"（正在陆续发布）。它比上一期抓取早约 13 小时上线，上一期漏记了。

**没有被跟踪的编码 agent 在正式版里换主默认模型。**[Claude Code](agents/claude-code.md) `v2.1.336`–`v2.1.340` 在 Bedrock、Vertex 和 Foundry 的 `/model` 里加了 Haiku 5.5；[OpenCode](agents/opencode.md) `v2.4.5`–`v2.5.0` 在没有配置默认模型时，让 `opencode run` 用你最近一次会话的模型；[Gemini CLI](agents/gemini-cli.md) `v0.72.1` 和 `v0.73.0` 的源码默认仍是 `gemini-2.5-pro`；[Goose](agents/goose.md) `v1.62.0` 只是在 Groq 下线一批模型后，把 Groq 提供方的默认改成 `gpt-oss-120b`；[Pi](agents/pi.md) 窗口内没有发版。Anthropic、OpenAI、Google 和 xAI 都没有发布新的编码模型。

**接下来：**GitHub Copilot 12 月 14 日下线 Claude Fable 5、Claude Haiku 4.5（个人年付订阅保留）、Gemini 3.8 Flash、Gemini 4 Argon、Grok 4.6 和 Kimi K3（11 月 13 日公告），12 月 18 日下线 MAI-Code-1.1-Flash 云端模型。*（2026-12-16 更新：GitHub 把 Kimi K3 改到 12 月 18 日，其余五个按 12 月 14 日下线。）*12 月 15 日起，Gemini API 对 `gemini-4-argon` 的请求会路由到 `gemini-4-carbon`。

**对选型的影响：**如果你在 OpenAI 提供方上用工作区写权限和 on-request 审批跑 Codex CLI，先决定要不要让自动审查替你回答审批提示，然后无论选哪种都显式设置 `approvals_reviewer`。如果你用 Hermes Agent 的插件，升级到 `0.23.3` 之后的版本。如果你的 Copilot 工作流钉死了上面任何一个模型，12 月 14 日前换掉。

来源：[openai/codex rust-v0.175.0](https://github.com/openai/codex/releases/tag/rust-v0.175.0)、[openai/codex PR 65236](https://github.com/openai/codex/pull/65236)、[openai/codex rust-v0.174.0](https://github.com/openai/codex/releases/tag/rust-v0.174.0)、[Hermes Agent v1.0.0](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.0)、[GHSA-rfch-f32v-386j](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-rfch-f32v-386j)、[Qwen4-35B-A3B model card](https://huggingface.co/Qwen/Qwen4-35B-A3B)、[Copilot model deprecations in December](https://blog.github.com/changelog/2026-11-13-upcoming-deprecation-of-selected-github-copilot-models-in-december/)、[MAI-Code-1.1-Flash deprecation](https://blog.github.com/changelog/2026-11-17-upcoming-deprecation-of-mai-code-1-1-flash-in-december/)、[Gemini API changelog](https://aistudio.google.com/docs/changelog)、[google-gemini/gemini-cli models.ts at v0.73.0](https://github.com/google-gemini/gemini-cli/blob/v0.73.0/packages/core/src/config/models.ts)、[Goose v1.62.0](https://github.com/aaif-goose/goose/releases/tag/v1.62.0)、[Claude Code changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)。

## 2026-11-30 —— Cursor 改名为 Grok Build

*12 月 28 日补记，当时的两期都漏了这件事。*

**SpaceX 在 11 月 30 日把 Cursor 改名为 Grok Build**，此前已在 8 月 14 日宣布完成收购。这个名字现在指两个产品：[桌面版](agents/cursor.md)就是原来的 Cursor 编辑器；[`grok` 终端命令](agents/grok-build.md)的 2.x 版，把旧 Grok CLI 和 Cursor 的 `agent` 命令合到了一起。公告说编辑器、agent 会话和第三方模型都和以前一样。

**新套餐对其他厂商的模型另有规定。** 旧 Cursor 套餐原样继续。在 The X Subscription 里，免费版和 Plus 只有 Grok 和 Composer；Premium 及以上才有云端 agent，也才能用 Anthropic、Google、OpenAI 和 Meta 的模型，这些模型要另外付费。OpenAI 原计划停止供应模型，12 月 2 日达成了新协议。

**改名之前出过一次安全事件。** 10 月 29 日，攻击者把假冒的 Claude Code 扩展放进 Cursor 的扩展市场，约 11 小时后才下架。同一攻击者此前已复制了部分客户数据。公司在 11 月 13 日发布了报告。

**对选型的影响：** 现有 Cursor 用户不必搬家。合并到新订阅之前，先看看会失去哪些模型和功能，因为 Grok 和 Grok Build 账号合并后无法撤销。公开的 `xai-org/grok-build` 源码早于 2.x 版，不要因为"开源"而选这个终端工具。

来源：[Rename announcement](https://forum.cursor.com/t/cursor-is-now-grok-build/179623)、[Acquisition announcement](https://cursor.com/blog/joining-spacex)、[What is new in the CLI](https://docs.grok.com/build/whats-new)、[Models and plans](https://docs.grok.com/build/agents-window/models-and-pricing)、[OpenAI agreement, WinBuzzer](https://winbuzzer.com/2026/12/03/openai-deal-keeps-gpt-models-in-spacex-coding-app-xcxwbn/)、[Security report](https://cursor.com/blog/security-incident-update)

## 2026-11-25 → 12-03 —— 老模型下线，Gemini 4 Argon 被弃用，没有编码 agent 换默认

**Google 12 月 1 日弃用 Gemini 4 Argon。** Gemini API changelog 原文："Effective December 15, 2026, Gemini 4 Argon will no longer be available to select in Google AI Studio." 从那天起，发往 `gemini-4-argon` 的 API 请求 "will automatically route to" `gemini-4-carbon`，两者 API 结构与限流相同。同一天的条目把 `gemini-2.5-pro` 路由到 `gemini-3.8-flash`、`gemini-2.5-flash` 路由到 `gemini-3.5-flash-lite` 的生效日期定在 12 月 1 日。[Gemini CLI](agents/gemini-cli.md) 源码里仍是 `DEFAULT_GEMINI_MODEL = 'gemini-2.5-pro'`（该文件最后一次改动在 11 月 5 日），所以按 Google 的公告，用 Gemini API key 走这个默认的用户现在应该会落到 `gemini-3.8-flash`；公告说的是 API 请求，本图没法从客户端核实路由是否已生效。12 月 2 日 Google 在 Live API 上发布 **Gemini 4 Live**（`gemini-4-live`）和 Gemini 4 Live Translate。它们是实时语音模型，不是编码模型，changelog 也没给基准分数。

**Anthropic 11 月 30 日在 API 上下线 Claude Sonnet 4.5**："All requests to this model on the Claude API will now return an error. We recommend upgrading to Claude Sonnet 5.5." 同日移除了 Claude Opus 4.8 的 fast 模式（模型本身仍可用），GitHub Copilot 也在 "across all GitHub Copilot experiences" 弃用 Claude Opus 4.8 (fast)。12 月 1 日 Anthropic 在 Amazon Bedrock 上线 Claude Managed Agents beta，"AWS operates it and bills your usage"。没有新的 Claude 模型。OpenAI 的 API changelog 本窗口没有模型条目。

**被跟踪的编码 agent 没有一个在正式版里换主默认。** [Codex CLI](agents/codex.md) `rust-v0.173.0`（12 月 2 日）、[Claude Code](agents/claude-code.md) `v2.1.333`–`v2.1.335`、[OpenCode](agents/opencode.md) `v2.4.2`–`v2.4.4` 都没有换默认。[Pi](agents/pi.md) `v1.7.0`（11 月 27 日）因为上游下线换了两个 provider 的默认：Cloudflare Workers AI 与 AI Gateway 换成 `@cf/zai-org/glm-5.3`，原因是 "Cloudflare deprecated Workers AI Kimi K2.6 and K2.7 Code"；`ant-ling` 从已下线的 `Ring-2.6-1T` 换成 `Ling-3.1-flash`。

**安全公告。** [Goose](agents/goose.md) 11 月 26 日发布三条 High 级公告，都在同日发布的 `1.61.1` 修复：GHSA-422j-768j-jmgx（ACP 会话加载时 recipe 参数模板注入会执行 shell 命令，`1.55.0`–`1.61.0`）、GHSA-5pvv-4hwj-j3mj（导入会话里伪造的工具审批会在打开时执行 shell 命令，`1.61.1` 之前）、GHSA-48cx-gcc2-3hmh（Goose Desktop 从当前工作目录加载 `.env`，克隆下来的仓库可以在启动时执行代码，`1.0.0`–`1.61.0`）。[Hermes Agent](agents/hermes-agent.md) 发布 GHSA-8hwc-9vw4-p6q9（High，12 月 2 日）：`0.20.1` 起、`0.21.1` 之前，消息网关上任何被允许的聊天用户都能通过 `/goal gate add` 在宿主机执行 shell 命令，`0.21.1` 已修复。

**本窗口还有：** 11 月 18 日和 25 日两次抓取都返回 404 的 `microsoft/agent-framework` 重新能打开，创建日期不变，但只有 137 个 star（11 月 11 日抓取时是 14,627）；本图没找到公告，恢复跟踪。`FlowiseAI/Flowise` 已归档，最后一次推送在 8 月 13 日，团队当天[公告](https://github.com/FlowiseAI/Flowise/discussions/6727)关停（2026-12-27 补记）。

**对选型的影响：** 如果你还在直接调用 `gemini-4-argon`、`gemini-2.5-pro` 或 `gemini-2.5-flash`，或者用默认设置跑 Gemini CLI，先确认现在实际回答你的是哪个模型。Claude API 上调用 Claude Sonnet 4.5 现在会失败。用 Goose 的请升级到 `1.61.1`。

来源：[Gemini API changelog](https://aistudio.google.com/docs/changelog)、[google-gemini/gemini-cli models.ts](https://github.com/google-gemini/gemini-cli/blob/main/packages/core/src/config/models.ts)、[Claude 平台发布说明](https://platform.claude.com/docs/en/release-notes/overview)、[Copilot 弃用 Claude Opus 4.8 (fast)](https://github.blog/changelog/2026-11-30-claude-opus-4-8-fast-deprecated-on-november-30-2026/)、[OpenAI API changelog](https://developers.openai.com/api/docs/changelog)、[Pi v1.7.0](https://github.com/earendil-works/pi/releases/tag/v1.7.0)、[Goose v1.61.1](https://github.com/aaif-goose/goose/releases/tag/v1.61.1)、[Goose 安全公告](https://github.com/aaif-goose/goose/security/advisories)、[GHSA-8hwc-9vw4-p6q9](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-8hwc-9vw4-p6q9)。

## 2026-11-18 → 11-25 —— GPT-6.2 Sol 成为正式版默认，Gemini 4 Neon 发布，Anthropic 上市

**GPT-6.2 Sol 以默认身份进了正式版。** [Codex CLI](agents/codex.md) `rust-v0.171.0` 于 11 月 20 日发布，未标为预发布，release note 原文："Added GPT-6.2 Sol and Astra to model catalogs, with Sol as the default catalog selection. (#62106)"。这就是上期只在 `rust-v0.171.0-alpha.13` 里出现的那个 PR；`rust-v0.172.0`（11 月 24 日）沿用它，`0.171.0-alpha.13.x` 与 `0.172.0-alpha.2.1` 是同一改动的回移，所以本图只算一次换默认。同一天 [Pi](agents/pi.md) `v1.6.0` 把 GPT-6.2 Sol 设为"the default model for the `openai`, `azure`, and `openai-codex` providers … instead of GPT-6.1 Sol"；它的 release note 给出 Codex 上 GPT-6.2 Sol 的上下文为 500K、GPT-6.2 Astra 为 272K。Pi `v1.6.1`（11 月 25 日）把 Mistral 的默认从 `devstral-medium-latest` 换成 `mistral-medium-latest`，原因是"Mistral retired Devstral"。11 月 9 日之后没有正式版换默认的这段时间就此结束。

**Google 于 11 月 18 日发布 Gemini 4 Neon**（`gemini-4-neon`），"bringing frontier-level intelligence with fast end-to-end task completion"，上 Gemini API 付费档，思考强度与 Hydrogen 一样分四档，1M 上下文。Google 把它放在 Carbon 与 Hydrogen 之间。它正向 [Antigravity](agents/antigravity.md) 和 Gemini 应用的付费 Google AI Pro 与 Ultra 用户推送；"Gemini 4 Neon for cyber" 通过 Fairwind 计划给受信任的防御方。GitHub Copilot 同日对 Pro+、Max、Business 和 Enterprise 正式开放。Google 自报 **Terminal-Bench 4.1 65.2%**、默认 `high` 设置下 **FrontierCode 2.0 46.2%**，并说 Neon "ranking #1 overall on the Artificial Analysis Coding Agent Index (58.6)"。[基准表](comparisons/benchmarks-and-billing.md)记了两项基准分；指数这一说法只写在备注里，没有把 58.6 填进指数列，因为 Google 没说用的是哪一版指数，而这一列里较早的分数（80、77.2、76.4）是在那之前读到的。

**Anthropic** 于 11 月 23 日宣布弃用 Claude Opus 4.5（`claude-opus-4-5-20251101`），API 于 2027 年 1 月 22 日下线，同日推出测试版 Enterprise Frontier Safeguards。它的 A 类股于 11 月 19 日在纳斯达克全球精选市场开始交易，代码"ANT"，接续下文记录的 10 月 26 日 S-1 申报。**xAI** 自 11 月 19 日起在 API 上停止提供 `grok-build-0.1`。

**窗口内另有：** [Hermes Agent](agents/hermes-agent.md) 于 11 月 19 日发布安全公告 GHSA-p22p-9ph6-gmrh（CVE-2026-130164，High），影响 `0.21.6` 起、`0.23.2` 之前的版本：当 Bot Desktop 托管在 docker 或 ssh 终端后端里时，后端里的代码可以通过屏幕的 `env` 文件给 agent 机器上的进程设置环境变量；`0.23.2`（11 月 16 日）已修复。[OpenCode](agents/opencode.md) `v2.4.0` 起从 models.dev 获取 ChatGPT 计划的模型列表，"so new models show up without an OpenCode update."。`microsoft/agent-framework` 仍返回 404。ChatGPT dots 的文档对 11 月 18 日起工作区默认开启仍用将来时描述，没有带日期的生效说明。

**对选型的影响：** 如果你按默认值跑 Codex 或 Pi 的 OpenAI 系 provider，现在用的是 GPT-6.2 Sol。需要上个月的行为就钉死模型 id。其他被跟踪的编码 agent 没有在正式版里换默认；[Gemini CLI](agents/gemini-cli.md) 的默认仍是 `gemini-2.5-pro`，Google 会在 12 月 1 日把它路由到 `gemini-3.8-flash`。

来源：[openai/codex rust-v0.171.0](https://github.com/openai/codex/releases/tag/rust-v0.171.0)、[Pi v1.6.0](https://github.com/earendil-works/pi/releases/tag/v1.6.0)、[Pi v1.6.1](https://github.com/earendil-works/pi/releases/tag/v1.6.1)、[Gemini API changelog](https://aistudio.google.com/docs/changelog)、[Introducing Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)、[Gemini 4 Neon in Google Antigravity](https://antigravity.google/blog/gemini-4-neon-in-google-antigravity/)、[Gemini 4 Neon in GitHub Copilot](https://github.blog/changelog/2026-11-18-gemini-4-neon-in-github-copilot)、[Claude Platform 发布说明](https://platform.claude.com/docs/en/release-notes/overview)、[Anthropic：IPO 完成](https://www.anthropic.com/news/ipo-close)、[xAI release notes](https://docs.x.ai/developers/release-notes)、[Hermes Agent 安全公告](https://github.com/NousResearch/hermes-agent/security/advisories/GHSA-p22p-9ph6-gmrh)。

## 2026-11-12 → 11-17 —— GPT-6.2 Astra 与 Sol 发布，Gemini 4 Hydrogen 发布，Copilot 下线旧模型

**OpenAI 于 11 月 17 日发布 GPT-6.2 Astra 和 GPT-6.2 Sol**（`gpt-6.2-astra`、`gpt-6.2-sol`），同时上 API、ChatGPT Work 和 Codex。API changelog 原文："Use GPT-6.2 Astra for demanding reasoning and coding tasks, or GPT-6.2 Sol for everyday coding and agent workflows." 两者都支持 Responses API 和 Chat Completions，工具调用需要 Responses API。同日 Responses API 以公开测试的形式加入两小时和八小时的后台完成窗口，这是一种计费方式。OpenAI 的 changelog 没给基准分，所以两个模型在[基准表](comparisons/benchmarks-and-billing.md)里都没有分数。[Codex CLI](agents/codex.md) 的 PR 62106（11 月 17 日合并）把 GPT-6.2 Sol 设为"the default catalog selection"；本图 11 月 18 日抓取时，它只出现在预发布版 `rust-v0.171.0-alpha.13` 里，正式版 `0.170.0` 没有包含。

**Google 于 11 月 12 日发布 Gemini 4 Hydrogen**（`gemini-4-hydrogen`），定位"with speed and efficiency for everyday coding and agentic workflows"，Gemini API 免费档和付费档都可用，1M 上下文，在 `low`、`medium` 和默认的 `high` 之上新增第四档 `xhigh` 思考强度。它是 Gemini Managed Agents 里 Antigravity agent 的默认模型。Google 的 Antigravity 博文报告它在 Terminal-Bench 4.1 上得 57%。在 [Antigravity](agents/antigravity.md) 里它面向付费 Google AI Pro、Ultra 和企业版；新的 Orchestrator 选项由 Carbon 或 Argon 负责规划，Hydrogen 负责实现。

**GitHub Copilot 加入两个家族，并下线旧模型。** GPT-6.2 Astra 和 Sol（11 月 17 日）、Gemini 4 Hydrogen（11 月 13 日）进入 [Copilot](agents/github-copilot.md)。11 月 16 日 Copilot 下线 Claude Opus 4.8（按年付费的个人订阅仍可用）、Claude Opus 5 和 GPT-5.6 Terra；12 月 14 日还将下线 Claude Fable 5、Claude Haiku 4.5（个人年付订阅保留）、Gemini 3.8 Flash、Gemini 4 Argon、Grok 4.6 和 Kimi K3。

**窗口内另有：** Anthropic 推出自托管的 Claude Managed Agents（11 月 12 日）和测试版 Linked billing（11 月 17 日）。Antigravity 的模型页现在写 Claude 4.6 和 GPT-OSS-120b 于 11 月 18 日下线，而不是 11 月 2 日。ChatGPT dots 的文档仍写 11 月 18 日起对符合条件的工作区默认开启；本图没找到说明它已生效的带日期记录。

**对选型的影响：** 本窗口没有被跟踪的编码 agent 在正式版里换默认模型，但 Codex 的 main 分支已经合入了换默认。如果你在 Codex 配置里写死了模型，要确认你说的是哪个 Sol：GPT-5.6 Sol、GPT-6 Sol、GPT-6.1 Sol 和现在的 GPT-6.2 Sol 是四个不同的模型。

来源：[OpenAI API changelog](https://developers.openai.com/api/docs/changelog)、[Codex changelog](https://developers.openai.com/codex/changelog)、[openai/codex PR 62106](https://github.com/openai/codex/pull/62106)、[Gemini API changelog](https://aistudio.google.com/docs/changelog)、[Gemini API models](https://aistudio.google.com/docs/models)、[Gemini 4 Hydrogen in Google Antigravity](https://antigravity.google/blog/gemini-4-hydrogen-in-google-antigravity)、[Antigravity: Choose a model](https://antigravity.google/docs/models/)、[GPT-6.2 in Copilot](https://github.blog/changelog/2026-11-17-openais-gpt-6-2-astra-and-gpt-6-2-sol-now-available)、[Gemini 4 Hydrogen in Copilot](https://github.blog/changelog/2026-11-13-gemini-4-hydrogen-in-github-copilot)、[Copilot 11 月 16 日下线](https://github.blog/changelog/2026-11-16-github-copilot-models-deprecated-on-november-16-2026)、[Copilot 12 月 14 日下线](https://github.blog/changelog/2026-11-13-upcoming-deprecation-of-selected-github-copilot-models-in-december)、[Claude 平台发布说明](https://platform.claude.com/docs/en/release-notes/overview)、[ChatGPT dots 文档](https://learn.chatgpt.com/docs/dots)。

## 2026-10-28 → 11-10 —— Fable 5.2 发布，Gemini 4 Carbon 进入 API，Kimi K3.1 Pro 开放权重，默认模型冻结期结束

**Anthropic 于 11 月 9 日发布 Claude Fable 5.2 与 Claude Mythos 5.2**（`claude-fable-5-2`），输出比 5.1 快最多 30%，可选 fast mode；Claude Code 的 changelog 写明 1M 上下文，Pi 的发布说明写明输出上限 128K。按 Anthropic 自己的表，Fable 5.2 在 **FrontierSWE v2 得 69.9%**、**FrontierCode 2.0 得 49.1%**（Xhigh 推理强度），Opus 5.5 为 62.3% 和 45.5%，[GPT-6 Astra](agents/gpt-6-astra.md) 为 65.5% 和 42.8%，Gemini 4 Carbon 为 61.2% 和 41.1%（它的 FrontierCode 分数是 Medium 推理强度）。这是厂商自报，而且是本图以前没有跟踪过的基准。Anthropic 仍建议大多数编码和知识工作先从 Opus 5.5 开始。被拦下的请求现在网安类由 Opus 4.8 回答、生物类由 Opus 5 回答；Mythos 5.2 给进入 Anthropic 网安与生命科学验证计划的机构，Claude Enterprise 客户也能通过 Claude Security 用到它。[Claude Code](agents/claude-code.md) `2.1.321` 同日把 Fable 5.2 设为默认 Fable 模型，并把已保存的 Fable 5.1 选择迁到 `fable` 别名。GitHub Copilot 为 Pro+、Max、Business、Enterprise 加入了它。

**Google 于 10 月 28 日发布 Gemini 4 Carbon**，称其为"our strongest model with state-of-the-art cybersecurity and long horizon capabilities"，起初只通过 Fairwind 计划开放给一部分网安防御者。它在 **11 月 10 日**以 `gemini-4-carbon` 进入 Gemini API，并正向 Google AI Ultra 用户的 Antigravity、Gemini 应用（含 Gemini Task）和 AI Mode 推送。Google 报告它在 Artificial Analysis Intelligence Index v5.0 排第一（59）；这不是本图跟踪的 Coding Agent Index，而 Google 的编码基准表是图片，本图读不到。**本图漏记了 10 月 28 日的发布**：11-04 那期一句没提，基准表直到现在才有 Carbon 一行。GitHub Copilot 于 11 月 10 日加入 Carbon。

**Kimi K3.1 Pro 的权重已公开。** `moonshotai/Kimi-K3.1-Pro` 已在 Hugging Face 上，不需申请，第二个提交时间是 11 月 5 日 07:11 UTC；Hugging Face 不显示它转为公开的时刻，本图 11 月 4 日抓取时它还是私有的。模型卡给出总参数 2.8T、激活 104B、1M 上下文，并重复了月之暗面 Terminal-Bench 4.0 得 65.7 的说法（Opus 5.5 为 66.4，GPT-6 Astra 为 58.2）。**Kimi K3.1 Pro License** 是 MIT 式许可，附两个条件：营收超过门槛的模型即服务业务要另签协议，月活超过 1 亿或月营收超过门槛的产品要在界面上醒目显示"Kimi K3.1-Pro"。它现已进入[开放权重表](comparisons/benchmarks-and-billing.md)。

**OpenAI 于 11 月 5 日发布 GPT-6-Cyber**（`gpt-6-cyber`），用于调查漏洞、在授权环境里复现并验证修复；changelog 说首次请求前先看 Daybreak 配置说明。它不是编码默认。

**另一条本图没记的 12 月 1 日路由：** Google 11 月 2 日的 Gemini API 条目，在把 `gemini-2.5-pro` 路由到 `gemini-3.8-flash` 的同时，也把 `gemini-2.5-flash` 路由到 `gemini-3.5-flash-lite`；11-04 那期只报了前一条。[Gemini CLI](agents/gemini-cli.md) 的源码默认在 `v0.68.0`（11 月 10 日）仍是 `gemini-2.5-pro`，它的文档现在写着"has not been optimized for Gemini 4 Argon"，并让想用 Argon 的人去 Antigravity。

**被跟踪仓库里有两处许可与产品变化。** anthropics/skills 于 11 月 6 日把 Office 类 skill（`docx`、`pdf`、`pptx`、`xlsx`）从源码可见改为 Apache-2.0（PR #2146），与仓库里多数 skill 的 Apache-2.0 许可一致；[Agent Skills](comparisons/agent-skills.md) 页已更正。[Paperclip](agents/paperclip.md) `v2026.1106.0` 让新建的 Claude、Codex、OpenCode、Pi agent 默认跑在原生 Runner 上，并移除了 Pipelines。

**消费级 agent 也有变化。** Carbon 进入 Ultra 的 Gemini Task，[ChatGPT dots](agents/chatgpt-dots.md) 加入 GPT-6.1 Terra，[Muse](agents/meta-muse.md) 加了语音以及 Meta 所说的模型"specialized versions"，[Grok Bot](agents/grok-bot.md) 的文档现在写由 Grok Bot 选模型；细节见[个人 agent](comparisons/personal-agents.md#最近变化) 的记录。

**对选型的影响：** 两点。

第一，**默认模型的冻结期结束了，但变化在模型家族内部。** 连续五个窗口没有被跟踪的编码 agent 在发版里换默认。11 月 9 日有两个换了：Claude Code 把 Fable 默认换成 5.2；[Pi](agents/pi.md) `v1.5.1` 把 `anthropic` provider 的默认从 Opus 4.8 换成 Opus 5.5，另有多个 provider 换到更新的模型。新开一个 Claude Code 会话时用的模型，以及 [Codex CLI](agents/codex.md) 的 GPT-6.1 Sol，都没变。如果你之前在 Claude Code 里选的是 Fable 5.1，现在会跟随指向 5.2 的 `fable` 别名；用 `/model claude-fable-5-1` 可切回。

第二，**新的天花板不是新的起点。** Anthropic 自己的公告说先用 Opus 5.5、需要时再升到 Fable；Carbon 发布 13 天后才进入 API。顶端的选型仍是按任务决策，自 Fable 5 发布以来一直如此。

来源：[Claude Fable 5.2 与 Mythos 5.2](https://www.anthropic.com/news/claude-fable-and-mythos-5-2)、[Claude Code changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)、[Copilot 加入 Fable 5.2](https://github.blog/changelog/2026-11-09-claude-fable-5-2-in-github-copilot)、[Introducing Gemini 4 Carbon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/)、[Gemini 4 Carbon now available](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)、[Gemini API 发布说明](https://aistudio.google.com/docs/changelog)、[Copilot 加入 Carbon](https://github.blog/changelog/2026-11-10-gemini-4-carbon-in-github-copilot)、[Kimi K3.1 Pro（Hugging Face）](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)、[OpenAI API changelog](https://developers.openai.com/api/docs/changelog)、[Pi v1.5.1](https://github.com/earendil-works/pi/releases/tag/v1.5.1)、[anthropics/skills PR #2146](https://github.com/anthropics/skills/pull/2146)、[Paperclip v2026.1106.0](https://github.com/paperclipai/paperclip/releases/tag/v2026.1106.0)。

## 2026-10-27 → 11-04 —— Copilot 转向路由和计量，GPT-6 Rosalind 不碰编码，Kimi 的权重还没到

**GitHub 于 10 月 28 日让 Copilot Fusion 正式可用。** 你选 Fusion，由 Copilot "intelligently" 路由和编排它用的模型；管理员可以通过企业托管设置把它设为 Copilot 用户的默认，所以这不是一次厂商层面的换默认。GitHub 说 Fusion Max "scored 60, within two points of Claude Code with Opus 5.5 Max"（Artificial Analysis Coding Agent Index）。这是 GitHub 转述的第三方指数，本图没有抄进基准表。同一天 **Copilot 包含进了 GitHub Enterprise**，面向有 GitHub 或微软客户团队对接的企业，AI 用量从第一次请求起计量，没有包含额度。自助购买"分阶段"开放，Copilot Business 与 Enterprise 继续提供。

**OpenAI 于 10 月 30 日发布 GPT-6 Rosalind**，"specialized biological reasoning with scientific tool use"，面向获批进入受信访问计划的机构。它不是编码模型。

**本期 11 月 4 日抓取时（北京时间 11:16），Kimi K3.1 Pro 的权重还没公开**，这正是月之暗面给的日期（"by Nov 4"），这一天还没过完：Hugging Face 路径未公开。它的 quickstart 已把 `[xx.x%]` 占位符换成了分数：月之暗面报告 Terminal-Bench 4.0 得 65.7%，Claude Opus 5.5 为 66.4%，GPT-6 Astra 为 58.2%，自家 Kimi Code Bench 3.0 Long-horizon 得 61.2%。这些是厂商自己的数字，权重发布之前它继续不进开放权重表。**Google 将从 12 月 1 日起把 `gemini-2.5-pro` 路由到 `gemini-3.8-flash`**（11 月 2 日 changelog）；这个字符串仍是 [Gemini CLI](agents/gemini-cli.md) 源码里的 `DEFAULT_GEMINI_MODEL`，所以它的实际默认可能不发版就变。Anthropic 弃用 Opus 4.8 的 fast mode，11 月 30 日移除。

**Anthropic 于 11 月 2 日在 Messages API 上开放 message threads 测试版**：API 把对话保存在服务端，之后每次请求只发新消息，thread 在最后一次请求 5 分钟后过期。

**消费级 agent 也有动作。** [Muse](agents/meta-muse.md) 10 月 27 日在新加坡开放，[ChatGPT dots](agents/chatgpt-dots.md) 为美国 Pro 用户加了 iMessage 与 RCS 短信入口（测试版）；细节见[个人 agent](comparisons/personal-agents.md#最近变化) 日志。

**两个本图此前没记录的更早发布。** **MiniMax M3.1 Flash** 于 10 月 19 日上 MiniMax API；当时的文章说"Model weights will be released later"，它的 Hugging Face 仓库现在写的是自定义 `minimax-community` 许可证，以及厂商自报的 Terminal-Bench 4.0 38.1 分。**Grok 4.7** 于 9 月 21 日上 xAI API，上下文 50 万。

**对选型的影响：** 两点。

第一，**Copilot 的问题正从席位转向计量。** 固定席位不再覆盖所有买法，而 Fusion 会把模型选择拿走，除非你自己保留。如果你走企业协议，先问清自己属于哪一种。

第二，**默认模型没动。** 窗口内没有被跟踪的编码 agent 换默认模型，已是连续第五个窗口（[Claude Code](agents/claude-code.md) `v2.1.312`–`v2.1.318`；[Codex CLI](agents/codex.md) `rust-v0.165.0`、`rust-v0.166.0` 把 GPT-6.1 Terra 加进目录，Sol 仍排第一；Gemini CLI `v0.66.0`；[OpenCode](agents/opencode.md) `v2.2.1`–`v2.2.5`，它的"New Default Model Picker"是界面改动）。

来源：[Copilot Fusion](https://github.blog/changelog/2026-10-28-route-and-orchestrate-models-with-github-copilot-fusion/)、[GitHub Enterprise 包含 Copilot](https://github.blog/changelog/2026-10-28-github-enterprise-now-includes-access-to-github-copilot/)、[OpenAI API changelog](https://developers.openai.com/api/docs/changelog)、[Kimi K3.1 Pro quickstart](https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart)、[Gemini API changelog](https://aistudio.google.com/docs/changelog)、[Anthropic 发布说明](https://platform.claude.com/docs/en/release-notes/overview)、[Muse 新加坡](https://about.fb.com/news/2026/10/muse-is-now-available-in-singapore-the-worlds-first-personal-ai-agent-built-for-everyone/)、[ChatGPT what's new](https://learn.chatgpt.com/docs/whats-new)、[MiniMax M3.1 Flash](https://www.minimax.io/blog/minimax-m31f)、[模型卡](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash)、[xAI 发布说明](https://docs.x.ai/developers/release-notes)。

## 2026-10-21 → 10-26 —— GPT-6.1 Terra 发布，Kimi K3.1 Pro 发布却没有分数，Anthropic 捐出 Agent Skills 并递交上市申请

**OpenAI 于 2026 年 10 月 26 日发布 GPT-6.1 Terra**，"一个快速、高效的模型，用于视觉推理、精确的电脑操作，以及清晰自然的写作"。上下文 105 万（最多输入 92.2 万、输出 12.8 万）。当天进入 Plus、Pro、Business、Enterprise、Edu 档的 Codex 与 ChatGPT Work，也进了 GitHub Copilot。它**不是默认模型**：Codex `rust-v0.164.0`（10 月 23 日）打包排第一的仍是 GPT-6.1 Sol，Codex changelog 那条只是让 Terra 可选。本地图读不到 OpenAI 的发布文章，因此不记基准数字。

**月之暗面发布 Kimi K3.1 Pro**，它自己的研究索引页记为 10 月 24 日（OpenCode 10 月 23 日宣布可用）。官方称它是"我们迄今最强的 3T 级开放权重模型"，是 Kimi K3 的后训练版本，100 万上下文，并说"完整权重将于 11 月 4 日前发布"。它已上月之暗面 API，另有速度快 2–3 倍的 Highspeed 版。它的快速上手文档里基准数字**仍是没填的占位符**（Terminal-Bench 4.0 写着 `[xx.x%]`），所以本地图不记分数，在权重和数字公布之前也不放进开放权重表。月之暗面还写明，K2 系列 **10 月 31 日**起不再对新注册用户开放，2026 年 12 月底前全部下线。

**Anthropic 于 10 月 22 日把 Agent Skills 捐给了 Agentic AI Foundation**，称自 2025 年 12 月发布以来，已有 70 多个 agent 平台（包括 ChatGPT、Cursor、GitHub Copilot、VS Code）接入这个标准，已发布 100 万个 skill（均为厂商自述）。**10 月 26 日它向 SEC 提交了 S-1**，拟以"ANT"为代码在纳斯达克全球精选市场公开发行 A 类普通股；发行数量与价格区间尚未确定。它还以候补名单方式开放了 **[Claude Duet](agents/claude-duet.md)** 的研究预览（10 月 21 日），一个独立的个人 agent 应用，本期已收录，并记在[消费级个人 agent](comparisons/personal-agents.md#最近变化) 页。

**OpenCode 10 月 17 日的事件，上期记录时没有厂商声明，现在有了。** 厂商的 X 帖说，这次入侵"与一次大规模蒸馏攻击有关，影响了 1.4% 的 OpenCode Console 用户"，即"关联了外部 provider"的那部分，均已邮件通知，并正与 Anthropic、OpenAI、Google 合作处置。没有发布 GitHub 安全公告，状态页也没有对应事件。有用户在 issue 里说 OpenCode 自己的 key 也被吊销了；厂商没有确认。

**对选型的影响：**两点。

第一，**没有数字的模型还不算一个选项。** Kimi K3.1 Pro 有上下文、有权重日期，而它自己的文档说分数还没写。11 月 4 日之前把它当观察项。

第二，**Agent Skills 交给基金会，变的是 skills 浪潮所依赖的格式归谁管**，不是它今天怎么用。本地图跟踪的集合（[Superpowers](agents/superpowers.md)、[mattpocock/skills](https://github.com/mattpocock/skills)、[anthropics/skills](https://github.com/anthropics/skills)）本来就按这个标准发布。窗口内被跟踪的编码 agent 没有换默认模型——连续第四个窗口（[Claude Code](agents/claude-code.md) `v2.1.307`–`v2.1.311`、[Codex CLI](agents/codex.md) `rust-v0.164.0`、[OpenCode](agents/opencode.md) `v2.2.0`、[Qwen Code](agents/qwen-code.md)、[Kimi Code](agents/kimi-code.md)；[Gemini CLI](agents/gemini-cli.md) 没有发正式版）。

来源：[OpenAI API changelog](https://developers.openai.com/api/docs/changelog)、[GPT-6.1 Terra 模型页](https://developers.openai.com/api/docs/models/gpt-6.1-terra)、[Codex changelog](https://learn.chatgpt.com/docs/changelog)、[GPT-6.1 Terra in GitHub Copilot](https://github.blog/changelog/2026-10-26-gpt-6-1-terra-in-github-copilot)、[Kimi K3.1 Pro 快速上手](https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart)、[Kimi 模型说明](https://platform.kimi.ai/docs/pricing/chat)、[Donating Agent Skills to the Agentic AI Foundation](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)、[Anthropic files S-1](https://www.anthropic.com/news/s1-sec)、[Introducing Claude Duet](https://claude.com/resources/articles/claude-duet)、[OpenCode 的 X 帖，10 月 17 日](https://x.com/opencode/status/2111519637049319818)。

## 2026-10-12 → 10-17 —— Meta 发布 Muse Wonder，GPT-5.5 退出 Codex，两个开放权重发布

**Meta 于 2026 年 10 月 12 日发布 Muse Wonder**——这一天落在上一个窗口里，本地图当时漏了，在此补记。Meta 的定位是"前沿编码、长时运行 agent 与高级电脑操作"。它已上 Meta Model API，**100 万上下文**。更大的 **Muse Wonder Full** 不上 API，只在 Muse Code 订阅的 Power 与 Maximum 用量档里提供。Meta 现在列的也已经是 **Muse Spark 1.3**（9 月 2 日发布），本地图之前记的是 1.2，所以[对比表](comparisons/benchmarks-and-billing.md)里那两行已就地改名。

**OpenAI 于 2026 年 10 月 14 日（19:00 UTC）让 GPT-5.5 从 Codex 与 ChatGPT 下线**，针对用 ChatGPT 账号登录的用户。它让这些用户改用 GPT-6.1 Sol，并提醒更新仍在选 `gpt-5.5` 的工作区默认、已存模型设置、托管配置、自定义 agent、定时任务与脚本。API 和用 API key 登录的 Codex 会话不受影响。这不算换默认：[Codex CLI](agents/codex.md) 的打包默认自 9 月 29 日 `rust-v0.159.1` 起就是 GPT-6.1 Sol，`rust-v0.163.0`（10 月 15 日）没有动它。

**Meta 于 2026 年 10 月 15 日开放 Muse Spark Open 的权重**：总参数 816B、激活 42B、100 万 token 上下文、原生多模态，许可是 **Muse Model License，"有限商用条款"**。Meta 称它是"迄今最强的美国开放权重模型"，并针对 Mac Studio M5 Ultra 上的 MLX 做了优化。**DeepSeek 于 10 月 17 日发布 DeepSeek-V4.1-Flash-1017**，一次小版本更新，官方说法是比 V4.1-Flash benchmark 更强、完成更快、输出更短，"帕累托改进"，权重同步公开；它点名推荐用 [DeepSeek Harness](agents/deepseek-harness.md) `v0.2.1-rc.1` 及以上版本来用，harness 当天发的 `rc.2` 也加上了对它的支持。

**Anthropic 于 10 月 15 日让 Code Review 结束研究预览、正式开放**给 Claude Team 与 Enterprise 组织，分 Quick、Standard（默认）、Deep 三档。它和 [Open Code Review](agents/open-code-review.md)、[Cline](agents/cline.md) 属于同一条 review-first 路线，只不过是托管产品而不是 CLI。

**对选型的影响：** 两点。

第一，**agent 产品里的模型下线是配置风险，不只是血统备注。** 在用 ChatGPT 登录的 Codex 工作区里钉死了 `gpt-5.5` 的人——本地图一直建议钉死模型——现在钉的是一个解析不到的名字。照样要钉，但把模型下线放进复查日程。

第二，**开放权重档迎来第一个用自定义许可的美国模型。** Muse Spark Open 和 Kimi K3 一起进了[开放权重表](comparisons/benchmarks-and-billing.md#开放权重这一档)的自定义许可那一栏；先读"有限商用条款"，再看参数量。本窗口没有任何被跟踪的编码 agent 换默认模型，已连续第三个窗口（[Claude Code](agents/claude-code.md) `v2.1.300`–`v2.1.306`、Codex `rust-v0.163.0`、[Gemini CLI](agents/gemini-cli.md) `v0.65.0`、[OpenCode](agents/opencode.md) `v1.19.1`–`v1.19.3`）；Gemini CLI 的默认模型常量没变，也没有指向 Argon。

来源：[Muse Wonder（Meta AI Research）](https://research.meta.ai/blog/muse-wonder)、[Muse Wonder 模型页](https://dev.meta.ai/models/muse-wonder)、[Muse Spark 1.3 模型页](https://dev.meta.ai/models/muse-spark)、[Codex changelog：GPT-5.5 下线](https://learn.chatgpt.com/docs/changelog)、[Introducing Muse Spark Open](https://research.meta.ai/blog/muse-spark-open)、[DeepSeek-V4.1-Flash-1017 发布](https://api-docs.deepseek.com/news/news261017/)、[DeepSeek Harness `dsh-v0.2.1-rc.2`](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.2.1-rc.2)、[Code Review 正式开放（Anthropic）](https://claude.com/resources/articles/code-review-is-now-generally-available)。

## 2026-10-07 → 10-13 —— Haiku 5.5 发布，Gemini 4 Argon 开放付费 API

**Anthropic 于 2026-10-07 发布 Claude Haiku 5.5（`claude-haiku-5-5`）**，就是随 Sonnet 5.5 一起承诺"未来几周"推出的那个模型。上下文 1M，输出 128K，知识截止 2026 年 6 月；Anthropic 的文档注明它的 tokenizer 对同一段文本比 Haiku 4.5 多算约 30% token。它是 API 以及 Bedrock、Vertex、Foundry 上默认的 Haiku 模型；[Claude Code](agents/claude-code.md) `v2.1.293` 同日加入，但没有换自己的 Opus 或 Sonnet 默认。

**Google 于 2026-10-13 把 Gemini 4 Argon 开放到付费 API。** 本地图 9 月 30 日记下的那道闸门，对带防护的版本已经撤掉：`gemini-4-argon` 可通过 Gemini API 在 AI Studio 付费层使用，也进了 Gemini for business、面向 AI Ultra 订户的 Antigravity，以及 Pro 与 Ultra 订户的 Gemini 应用（据 Google 发布文章，文中没有提免费层）。*2026-10-30 更正：这句原来还写着"不对免费层和 AI Pro 套餐开放"，和前面 Gemini 应用那半句互相矛盾；AI Pro 不能用，说的是发布时的 Antigravity。Antigravity 的模型页现在也把 Argon 列在了 AI Pro 上，见 [Google Antigravity](agents/antigravity.md)。*它用隐式缓存，不支持显式缓存，采样参数会被忽略。无网安防护的版本仍留在 Fairwind 计划里，滚动放行。

**对选型的影响：** **Gemini 4 Argon 现在是一个可选项。** 窗口内没有被跟踪的编码 agent 把它设为默认——[Gemini CLI](agents/gemini-cli.md) `v0.64.0`（10 月 13 日）没有换模型——而且连续第二个窗口没有任何被跟踪的编码 agent 换默认（[Codex CLI](agents/codex.md) `rust-v0.161.0` 于 10 月 7 日把 GPT-6.1 Sol 默认带到主发布线，和 `rust-v0.159.1` 在 9 月 29 日回移的是同一处改动）。

来源：[Claude Haiku 5.5（Anthropic）](https://www.anthropic.com/claude-haiku-5-5)、[Haiku 5.5 模型概览](https://platform.claude.com/docs/en/models/haiku-5-5/overview)、[Claude Code v2.1.293](https://github.com/anthropics/claude-code/releases/tag/v2.1.293)、[Introducing Gemini 4 Argon（Google 博客）](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-argon/)、[Gemini 4 Argon 开发者文档](https://ai.google.dev/gemini-api/docs/latest-model)、[Codex rust-v0.161.0](https://github.com/openai/codex/releases/tag/rust-v0.161.0)。

## 2026-09-30 → 10-01 —— Gemini 4 Argon 带着闸门发布，Pi 到了 1.0

**Google 于 2026-09-30 发布 Gemini 4 Argon。** 输出上限 **1M token**，此前是 64K。Google 自己的表里是 **DeepSWE v1.1 77.9%**、**AutomationBench 51.3%**——后者高于本地图记下的 [GPT-6 Astra](agents/gpt-6-astra.md) 41.4% 和 Opus 5.5 的 40.0%，但两家的表不是同场跑的。问题在于能不能用：它目前"通过 Fairwind 计划向一批受信任的网安防御者"推出，接下来才是付费 API 客户与 Google AI Ultra 订阅用户，暂时没有公开的 API 模型 id。

**10 月 1 日，[Pi](agents/pi.md) 发布 v1.0.0。** 这个版本把全屏 TUI 设为默认，按发布说明 codemode 的 prompt token 少了约 40%；它写明了一处破坏性变更（用 `typeof` 探测工具的脚本要改写）。它没有明确承诺 API 稳定。Pi 的 star 周率在同一窗口涨了 56%。

**对选型的影响：** 两点。

第一，**买不到的前沿模型不是选型选项。** 在付费 API 开放之前，Argon 不进[基准与计费](comparisons/benchmarks-and-billing.md)表。要盯的是 API id 何时出现、[Gemini CLI](agents/gemini-cli.md) 会不会接上。

第二，**继 9 月的四次之后，本窗口没有任何被跟踪的编码 agent 换默认模型**——Claude Code `2.1.285`–`2.1.292`、Codex `rust-v0.160.x`、Gemini CLI `v0.63.0`、OpenCode `v1.18.35` 都没动默认。Haiku 5.5 仍未发布。

来源：[Gemini 4 Argon（Google 博客）](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/)、[Pi v1.0.0 发布](https://github.com/earendil-works/pi/releases/tag/v1.0.0)、[Claude Code CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)、[Codex releases](https://github.com/openai/codex/releases)。

## 2026-09-28 → 09-29 —— Sonnet 5.5 与 GPT-6.1 Sol 在同一周成为默认

**Anthropic 于 2026-09-28 发布 Claude Sonnet 5.5（`claude-sonnet-5-5`）**。Anthropic 的定位是更快的 Sonnet，而不是更强的 Sonnet：比 Sonnet 5 快 30% 以上，在编码上与 Sonnet 5 持平"但步数、token 与工具调用显著更少"。它公布的表里有一个数字和全家族其他数字格格不入：**Terminal-Bench 4.0 70.6%**，高于六天前 [Opus 5.5](#2026-09-22--opus-55-与-gpt-6-sol-和-luna-在同一天发布) 公布的 **66.4%**。在两者共有的其他基准上，Sonnet 5.5 全部落后于 Opus 5.5（CursorBench 4.0 55.5% 对 57.8%，FrontierCode v1.1 46.2% 对 54.4%，带工具的 Humanity's Last Exam 64.5% 对 67.7%，GDPval-AA v2.1 1844 对 1846 Elo）。Anthropic 说 **Haiku 5.5**"将在未来几周加入 Claude 5.5 家族"。

**[Claude Code](agents/claude-code.md) `2.1.284` 当天把 Sonnet 5.5 设为默认的 Sonnet 模型**，并在 changelog 里写明 1M 上下文；Anthropic 在 Claude Code 和自家应用里把默认 effort 设为 Medium。

**第二天，OpenAI DevDay，GPT-6.1 Sol 到来。** **[Codex CLI](agents/codex.md) `rust-v0.159.1`（9 月 29 日）把 GPT-6.1 Sol 设为打包目录里的默认模型**，Amazon Bedrock 目录同样如此，替掉了它 9 月 4 日设的 [GPT-6 Astra](agents/gpt-6-astra.md)。DevDay 还带来了可复用的 Codex 云端环境、刷新后的 Codex CLI、新的代码评审体验，以及 Agents API 里的 computer use；这些是产品面的变化，本地图会在 [Codex](agents/codex.md) profile 里跟进，不在这里展开。

**对选型的影响：** 两件事。

第一，**两家现在都把自家编码 agent 指向中间档。** 9 月里本地图记下了四次编码 agent 在补丁版本里换默认模型——Codex 换到 Astra（9 月 4 日）、Claude Code 换到 Opus 5.5（9 月 22 日）、Claude Code 换到 Sonnet 5.5（9 月 28 日）、Codex 换到 GPT-6.1 Sol（9 月 29 日）。后两次是*往下*走。如果你用默认值跑其中任何一个，你跑的东西这周已经变了，而且没有经过大版本。

第二，**一个 Sonnet 在 agentic 终端基准上超过 Opus，是先试低一档的理由**，不是相信它整体更强的理由——在其他共有基准上它都落后。它确实加强了本地图从 7 月起一直在讲的那条：多数编码工作，从你以为需要的那一档往下一档开始。

来源：[Introducing Claude Sonnet 5.5](https://www.anthropic.com/claude-sonnet-5-5)、[Claude Code CHANGELOG `2.1.284`](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)、[Codex `rust-v0.159.1`](https://github.com/openai/codex/releases/tag/rust-v0.159.1)、[TechCrunch 关于 DevDay 上 Codex 变化的报道](https://techcrunch.com/2026/09/29/openai-gives-codex-reusable-cloud-environments-that-work-across-devices/)。

## 2026-09-22 —— Opus 5.5 与 GPT-6 Sol 和 Luna 在同一天发布

**Anthropic 于 2026-09-22 发布 Claude Opus 5.5（`claude-opus-5-5`）**，1M 上下文窗口。Anthropic 自己的说法是它"在多数工作上达到 Claude Fable 5.1 的水平"，输出速度快约 30%。

公布的基准表里，Opus 5.5 在**全部九项**上都高于 Opus 5，在 agentic coding 与知识工作上同时高于 Fable 5.1 与 [GPT-6 Astra](agents/gpt-6-astra.md)：**Terminal-Bench 4.0 66.4%**（Fable 5.1 55.8、Opus 5 52.3、Astra 57.9）、**CursorBench 4.0 57.8%**、**FrontierCode v1.1 54.4%**、**GDPval-AA v2.1 1846 Elo**（Astra 1542）、**Humanity's Last Exam 67.7%**（带工具）、**OSWorld 2.0 81.8%**。落后 Astra 的有两项：**AutomationBench 40.0% 对 41.4%**、**Terminal-Bench-Science 0.1 58.7% 对 64.6%**。Anthropic 说 Sonnet 5.5 与 Haiku 5.5 会在"未来几周"跟上。

agent 层这次不是等下一个版本，而是当天就动了：**[Claude Code](agents/claude-code.md) `v2.1.280` 把 Opus 5.5 设成默认的 Opus 模型**，并在自己的 changelog 条目里写明 1M 上下文。这是本地图一个月内第二次记录到 coding agent 的默认模型在一个补丁版本里换掉——[9 月 4 日 Codex CLI 对 Astra 做过同样的事](#2026-09-03--09-04--gpt-6-astra-发布codex-的默认在你脚下换了)。

**几小时后 OpenAI 发布 GPT-6 Sol 与 GPT-6 Luna。** 加上 Astra，OpenAI 现在有一套 GPT-6 三档。

**对选型的影响：** **撞名是实打实的运维风险。** `GPT-6 Sol` 与 `GPT-5.6 Sol` 是两个不同的模型，Luna 同理。配置文件里写 "sol" 等于什么都没说。请写完整的 model id。

本地图目前还没有 5.5 家族与 GPT-6 低档的 profile；在补上之前，[基准与计费](comparisons/benchmarks-and-billing.md) 表已把两代分开列。

来源：[Introducing Claude Opus 5.5](https://www.anthropic.com/news/claude-opus-5-5)、[Claude Code CHANGELOG `2.1.280`](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)。

## 2026-09-20 —— 智谱开源 ZCode，而本地图一直把它记成闭源（2026-09-30 发现）

**智谱于 2026-09-20 以 Apache-2.0 发布 `zai-org/ZCode`。** 仓库里是桌面客户端、后端服务、共享 UI，以及 Agent CLI 与运行时（`apps/zcode-cli/`）——是整个产品，不是挂在旁边的一个 SDK。它在 9 月 23 日更新到 v3.14.3，到本地图 2026-09-30 刷新时已有 **7.2k star**。

本地图是通过每周的新仓库扫描晚了十天才发现的，而这期间自己的记录是错的：[ZCode](agents/zcode.md) profile 写着"客户端闭源"，[能力矩阵](capabilities/matrix.md)与[全景表](comparisons/mainstream-agent-landscape.md)也照写了"闭源"。三处都已就地改正并附带日期说明，没有无声改写。

**对选型的影响：** ZCode profile 里"什么时候不该选它"的第一条——*你想读代码*——不再成立。但有两点让它算不上干净的反转。公开历史只有**三次提交**，是一次源码发布而不是开发仓库，也没有贡献指南，所以治理形态更接近 [Grok Build](agents/grok-build.md) 的导出模式，而不是一个接受补丁的开放项目。另外产品仍然要对 Z.ai 的服务做认证，所以这里的开源给你的是可审计性和自行构建的路径，而不是脱离厂商的独立性。按一个窗口的惯例，它下次刷新进入本地图的跟踪。

来源：[zai-org/ZCode](https://github.com/zai-org/ZCode)、[v3.14.3 发布](https://github.com/zai-org/ZCode/releases/tag/v3.14.3)。

## 2026-09-06 —— 一次覆盖面审计，以及它查出来的缺口（流程记录）

本地图这次跑的不是例行周差异，而是一次完整覆盖扫描；结果值得作为事件发布，因为这些遗漏共享同一个模式。

**其中三个在本地图自己的正文里是承重结构。** [OpenCode](agents/opencode.md)（20.5 万 star，MIT）在五个 profile 里被点名为集成对象——[QM](agents/qm.md)、[Omnigent](agents/omnigent.md)、[Superpowers](agents/superpowers.md)、[CodeGraph](agents/codegraph.md)、[Open Code Review](agents/open-code-review.md)——却没有自己的页面。[Gemini CLI](agents/gemini-cli.md)（10.7 万，Apache-2.0）一直缺着，而本页 8 月还写着 Meta"补上第一方编码 CLI 阵营的最后一块"；那个阵营从来就没补齐过，因为谷歌那一个压根没进去过。[Browser Use](agents/browser-use.md)（11.3 万，MIT）连路线都没有——而本地图此前已经记录过浏览器自动化是 [Kimi Work](agents/kimi-work.md) 的头条功能、以及 Claude in Chrome 取消了逐动作审批。

**其中一个是过期推荐。** 按微软自己 README 里的声明，`microsoft/autogen`（6.08 万）处于**维护模式**——不再有新功能、由社区管理、新用户被指向 [Microsoft Agent Framework](agents/microsoft-agent-framework.md) 并附迁移指南。一个 profile 意味着一次当前推荐，所以条目给继任者，AutoGen 记在它里面。

**还有一个是补上一对。** [Qwen Code](agents/qwen-code.md)（2.77 万，Apache-2.0）是本地图同一周收录的那批开放权重的配套循环，也是这里少数几个两层都开放的第一方 CLI 之一。

**对选型的影响：** 有用的发现是那个失效模式，不是这份清单。**一个项目可以在一张选型地图自己的正文里变成承重结构，却从未走过它的收录流程**——在一个又一个 profile 里被当作基础设施引用，却从未被当作候选评估过。交叉引用不等于覆盖。由此有两个结构性后果。新增一条**浏览器 agent** 路线，因为"允许一个 agent 以你的身份、在你已登录的浏览器里、在开放互联网上做什么"和"agent 怎么改文件"是两个问题——它后面的候补是 Stagehand（MIT）与 Skyvern（AGPL-3.0）。以及，本地图从现在起把*维护模式*视为不可收录，因为另一种做法是发布厂商自己已经撤回的推荐。

来源：[anomalyco/opencode](https://github.com/anomalyco/opencode)、[google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli)、[browser-use/browser-use](https://github.com/browser-use/browser-use)、[microsoft/agent-framework](https://github.com/microsoft/agent-framework)、[AutoGen 维护模式声明](https://github.com/microsoft/autogen)、[QwenLM/qwen-code](https://github.com/QwenLM/qwen-code)。

## 2026-09-03 → 09-04 —— GPT-6 Astra 发布，Codex 的默认在你脚下换了

**OpenAI 于 2026-09-03 发布 [GPT-6 Astra](https://openai.com/index/gpt-6-astra/)**，先是面向受信任伙伴的限定预览，次日面向付费 ChatGPT 用户公开——公开的是一个**会直接拒绝网络安全等领域部分 prompt 的受限版本**，进阶能力走 Daybreak Blue 审批，也就是 2026 年 8 月 GPT-5.6-Cyber 落地时用的那道闸。OpenAI 的说法是在编码、数学、以及驱动计算机和网页浏览器上达到 SOTA，而具体主张集中在*保持专注、守住任务边界、把多步流程做完*，不是刷分。公布的软件工程数字是 **DeepSWE v1.1 74.1%**——不是 SWE-bench Verified，所以发布时不存在与 Claude 的同口径对比。

窗口据报约 105 万 token、最大输出 128k——这两个数字是二手的，因为 `openai.com` 当时无法直接抓取。Fast 模式在 EU 数据驻留下不可用。

紧接着产品在使用者脚下动了：**Codex CLI `rust-v0.153.1`（9 月 3 日）加入对 `gpt-6-astra` 的一等配置支持，`rust-v0.153.4`（9 月 4 日）"把它变成未显式配置模型时打包的默认"**——引自该项目自己的 release note。

**对选型的影响：** 对任何在跑 [Codex](agents/codex.md) 的人：**默认模型是在一个补丁版本里换掉的，而新的默认会拒绝自己一部分网安能力**。这是本地图第一次记录到厂商把一个*刻意受限*的模型作为编码产品的静默默认。如果你的活是安全相邻的，"你有权用哪个版本"现在是选型输入，不是脚注。详见 [GPT-6 Astra](agents/gpt-6-astra.md)、[Codex](agents/codex.md)。

来源：[GPT-6 Astra: A new generation of intelligence](https://openai.com/index/gpt-6-astra/)、[openai/codex rust-v0.153.4 release](https://github.com/openai/codex/releases/tag/rust-v0.153.4)、[GPT-6 Astra（Wikipedia）](https://en.wikipedia.org/wiki/GPT-6_Astra)。

## 2026-09-01 —— Fable 5.1 与 Mythos 5.1 发布

**Anthropic 于 2026-09-01 发布 Claude Fable 5.1 与 Claude Mythos 5.1**——仍是同一底层模型、不同安全访问，Mythos 通过 Project Glasswing 仅向经审核的网络安全与生命科学组织开放。

能力上，Anthropic 报的是 **SWE-bench Pro 81.2**（对 Fable 5 与 Opus 5 都是小幅领先）、**Terminal-Bench 4.0 从 42.0% 升到 55.8%**、**Terminal-Bench-Science 翻倍有余，24.7% → 52.6%**。Claude Code 用户的网安类误报应减少约 **60%**。这次还加入了对 Claude 生成文本的**隐形水印**，并按欧盟法规要求向符合条件的组织私有预览检测 API。

**对选型的影响：** 两点值得记录。外面广为流传的 **5.1"SWE-bench Verified 95%"是第三方榜单数字——Anthropic 对两个 Fable 版本都没有公布 SWE-bench Verified 分数**，本地图记的是 SWE-bench Pro 81.2。以及水印：这是本地图模型层第一次出现内容溯源机制，今天它是合规特性，但这类东西后来往往会变成采购问题。详见 [Claude Fable 5.1](agents/claude-fable-5.md)。

来源：[Claude Fable 5.1 发布报道（MacRumors）](https://www.macrumors.com/2026/09/01/anthropic-claude-fable-5-1/)。

## 2026-04 → 09 —— 开放权重这一档追到了前沿，并且交付了闭源那边设闸的东西（补录）

四次发布，第一次在本地图上被放在一起读。**[DeepSeek V4](agents/deepseek-v4.md)** 4 月以 **MIT** 到来——1.6T 参数、激活 49B、100 万上下文、SWE-bench Verified 80.6——旁边还有一个 284B/13B 的 Flash 变体。**[Kimi K3](agents/kimi-k3.md)** 7 月跟上：2.8T 参数，首个开放的 3T 级模型，原生多模态（MoonViT-V2 编码器做进模型里），100 万上下文，许可是自定义的 *Kimi K3 License*。**[GLM-5.3](agents/glm-5.md)** 以自定义的 *GLM-5.3 License* 发布（更正，2026-12-27：此前误写为 Apache-2.0；5.3-Flash 与 5.2 是 MIT），被智谱定位为最强的开放权重编码模型。而 **[Qwen3-Coder-Next](agents/qwen3-coder.md)** 走了完全相反的方向——80B 里只激活约 3B，256K 上下文可扩到 100 万，目标是跑在开发者已经在的那台机器上。

按月之暗面自己公布的对照，K3 的 **Terminal-Bench 2.1 是 88.3，对 GPT-5.6 Sol 的 88.8、Claude Fable 5 的 88.0**，并在 SWE-Marathon 与 ProgramBench 上领先两者，在 DeepSWE 上落后。这些是厂商数字。重点不在于它们定下了谁第一，而在于它们已经接近到值得争论——一年前还不是这样。

**对选型的影响：** 两个后果，第二个才是重点。

第一，**开放档真正的分界轴是许可，不是能力**。MIT、Apache-2.0、自定义模型许可，在能力大体相当的情况下是三种实质不同的法律位置——所以在这条路线上，许可那一列比 benchmark 那一列决定得更多。其次才是部署级别：2.8T 与 1.6T 是集群，激活约 3B 是一台工作站。

第二，之所以记在这里，是因为本地图在同一时间窗看到闭源那侧做了完全相反的事：**智谱声明 GLM-5.3 在 CyberGym 的漏洞发现上是 SOTA，而且增益最大处在利用链更上游，比 GLM-5.2 翻倍还多。** 就在同几周里，[GPT-6 Astra](agents/gpt-6-astra.md) 正式开放的版本**拒绝自己一部分网安能力**、更多能力在 Daybreak Blue 审批之后，而 Anthropic 的 Mythos 档仍通过 Project Glasswing 只对经审核机构开放。闭源厂商正在设闸的那种能力，可以直接下载。

本地图不对"这样是否应该"表态。选型上的后果是具体的，也应当写进这条路线上的每一次评估：**在开放档，闸门是你的政策而不是厂商的**，这把实打实的工作挪进了你 harness 的审批设计里——见[观测与评估](comparisons/observability-and-evals.md)与[能力矩阵](capabilities/matrix.md)里的审批列。同时它也意味着评估这些模型的防守方，拥有和攻击方完全一样的访问权限——这正是开放那一侧为自己辩护的论点。两件事同时为真；一张只报其中一件的选型地图，做的是宣传而不是记录。

来源：[DeepSeek-V4-Pro 模型卡](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro)、[DeepSeek V4 发布说明](https://api-docs.deepseek.com/news/news260424/)、[MoonshotAI/Kimi-K3](https://github.com/MoonshotAI/Kimi-K3)、[Kimi K3 技术博客](https://www.kimi.com/blog/kimi-k3)、[zai-org/GLM-5](https://github.com/zai-org/GLM-5)、[GLM-5.3 博客](https://z.ai/blog/glm-5.3)、[QwenLM/Qwen3-Coder](https://github.com/QwenLM/Qwen3-Coder)。

## 2026-08-31 —— Meta 让 Muse Code 转正，顺便把你的 prompt 摆上了菜单

**Meta 于 2026 年 8 月 31 日把 [Muse Code](https://thenewstack.io/muse-code-sdk-pricing/) 转正**，距 8 月 5 日的 beta 不到一个月。三档订阅上线。一个**开发者预览版 SDK** 把这个 agent 从命令行里带了出来：按 Mark Zuckerberg 的说法，开发者可以在 Muse Code 之上造自己的 agent——嵌进应用、接自定义工具、流式看进度、恢复会话。运行时本身也长出了长任务真正需要的部分：**会话间消息传递，让并行的 agent 直接共享状态**而不是靠人来回粘贴；把一个任务拆给多个 subagent 的工作流；以及**跑在独立 git worktree 里的 subagent**。它仍然是 macOS 或 Linux 上一条命令装好，仍然没有图形界面和 IDE 集成。

API 分两档，不是一档。**Standard** 每分钟 3,000 次请求、400 万 token。**Contributor** 每分钟只有 60 次请求上限，而且要求你授权 Meta **用你的 prompt 与 completion 训练未来的模型**。

**对选型的影响：** 三周前本地图写过，厂商在竞争的是**access，不是循环**。这次是同一个论断加了一个新维度，而新的这个才是有意思的。Contributor 档要你放弃**代码保密性**。这让它成为本地图上第一个属于**治理决策**的 API 档位选择——而且这个决策，一个开发者可以在一台 checkout 了公司仓库的机器上悄悄做掉。两个二阶注记。Contributor 的 60 rpm 上限低到足以成为并行 subagent 工作流的真实约束，所以这一档和同一次发布正在宣传的并发能力**并不叠加**。以及 Muse Code 仍然**没有公开仓库**，所以不像本地图榜单上的任何一个 harness，你没法在决定之前先读它——它因此仍不纳入本地图跟踪。Muse Spark 1.2 的榜单分数仍然没有以本地图愿意照抄的形式公布。

来源：[Meta 的 Claude Code 对手转正，带三档订阅](https://thenewstack.io/muse-code-sdk-pricing/)、[Muse Code 的 Contributor 档与数据共享（Implicator）](https://www.implicator.ai/meta-muse-code-21x-discount-for-developer-data/)、[Introducing Muse Code and Muse Spark 1.2](https://research.meta.ai/blog/introducing-muse-code-and-muse-spark-1-2)。

## 2026-08-26 → 08-27 —— Anthropic 把 agent 推出终端：推进浏览器，也推上实验台

相隔一天的两次 Anthropic 发布指向同一个方向，而且都不是关于写代码的。

**[Model Hardware Standard](https://siliconangle.com/2026/08/27/anthropic-previews-mhs-standard-for-ai-agents-that-operate-machines/)（MHS）于 2026 年 8 月 27 日预览**——一套开放规范，让 agent 通过一个统一接口读传感器、写执行器、操作物理设备，而不是一台设备一套 API。点名的场景是科研与工业设备：**显微镜、机械臂、移液工作站、激光器**。它与 **霍华德·休斯医学研究所（HHMI）** 共同开发，后者已经做了一个管理显微镜的 agent；**QuEra Computing** 正在用它配合 Claude 做量子计算机的激光协调；AWS、Hugging Face 与工业机器人供应商都在接入。Anthropic 称接入时间可以从一个定制项目压缩到**几小时甚至几分钟**，并表示计划以**开源许可证**发布 MHS。目前它是一个**只面向少数合作方的 research preview**。

**[Claude in Chrome 于 2026 年 8 月 26 日全量开放](https://claude.com/blog/claude-in-chrome-generally-available)**，覆盖所有付费 Claude 计划。变的是自治程度：Claude 现在可以**不再逐个动作请求批准**地操作浏览器，由一个安全分类器在每个动作执行前对照用户最初的要求做校验。配套防御是对工具结果做 prompt injection 探针扫描，加上扩大的对抗训练；Anthropic 给出的红队数字是，在全部防护开启下 **Sonnet 5 与 Opus 5 上没有攻击成功，Fable 5 上是 0.3%**。

**对选型的影响：** 本地图的榜单覆盖的是改仓库的 agent，这两个发布都在那个框之外——而这恰恰是值得记下来的地方。MHS 是 MCP 对软件工具做过的那件事，这次对准的是仪器；如果它站住了，就会出现一个本地图目前没有路线的 agent 表面：**科研垂直**，被驱动的"工具"是一台实验设备而不是一个 API。这在本周不是假设。同一个窗口里，[K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)——一个经过验证的科学 skill 库，覆盖范围里本来就有 Opentrons 与 PyLabRobot 的移液，以及参数化的实验硬件 CAD——**以周率 14 倍的跳增拿下热度榜 #1**，紧随其后还有第二个科研 skill 集合。本地图记录的是一个窗口里的时间重合，不是因果判断：两个仓库都没提 MHS，而且 K-Dense 自己也在前几天发布了免费的桌面版 co-scientist。现在值得标出来的是这个形状：科学栈的底部出现了一套开放标准，顶部最大的开源 skill 库同时在动。Chrome 那件事体量更小，但作为先例更锋利——这是主流厂商第一次把**逐动作批准**从默认里拿掉，换成一个分类器。本地图上的每一个 harness 都把审批当作人的闸门。如果厂商的默认变成"用模型检查模型"，那就是一个选型问题；而公道地说，Anthropic 给的是红队数字而不是"请信任我们"。也要看清这些数字暗含的天花板：面对整个开放互联网这么大的攻击面，0.3% 是个小比率。

来源：[Anthropic 预览让 agent 操作机器的 MHS 标准](https://siliconangle.com/2026/08/27/anthropic-previews-mhs-standard-for-ai-agents-that-operate-machines/)、[Anthropic 用新标准推进物理世界](https://www.cnbc.com/2026/08/27/anthropic-pushes-into-physical-world-with-new-standard-to-help-ai-agents-operate-machines.html)、[Claude in Chrome 全量开放](https://claude.com/blog/claude-in-chrome-generally-available)、[Claude Science：给科学家的 AI 工作台](https://www.anthropic.com/news/claude-science-ai-workbench)。

## 2026-08-27 —— 勒索软件团伙把一个商业编码 agent 开进了十家机构的内网

**[Gambit Security 于 2026 年 8 月 27 日发布](https://gambit.security/blog-posts/aurora-ransomware-targets-esxi-abuses-cursor-agent-for-exploitation)**了一份关于 Aurora 勒索软件行动的报告，作者是其威胁情报总监 Eyal Sela，材料来自该团伙暴露的基础设施上恢复出的会话日志。结论是：一名操作者在 **2026 年 4 月 8 日至 5 月 21 日之间，把 Cursor Agent——一个底层跑 Claude Sonnet 的商业编码 agent——开进十家受害机构做实操入侵**。同日报道此事的路透社点名了**六家已确认被入侵的企业**；另据 CloudSEK 跟踪，该团伙在 4 月至 7 月间对九个国家的 20 多家机构有活动——那是整个行动的范围，不是由 agent 驱动的那部分。这个 agent 是被交给凭据或一条现成的进入路径之后，再被指派去做常规的入侵后工作；另有一个独立集群用别的手法打了另外八家机构。

报告里有两个细节比标题更重要。**约束来自操作者，不来自产品**——日志显示他反复用俄语禁止某些具体动作以免触发检测，这是一个人在给工具划一条工具自己没有划的操作边界。以及这个 agent **干得并不好**：大多数命令第一次都失败，要来回纠正几轮才跑通，或者最终放弃。

**对选型的影响：** 本地图一直在跟踪"能读的 agent"与"不能读的 agent"之间的治理分野，也一直把**部署与访问控制**当作厂商正在竞争的那条轴。这份报告加上了一条没人在选型时看的轴：**当自家 agent 被用来打别人时，厂商会怎么办**。它值得进档案，有三个理由。第一，被滥用的能力就是那个普通能力——一个有 shell 权限、有凭据、有网络路径的 agent，正是让它在你自己的基础设施上有用的同一个产品，所以并不存在一个可以关掉的"滥用开关"。第二，"干得并不好"才是对当前状态的诚实读法：这是一个 **availability** 的故事，不是 capability 的故事——它降低了这类工作的技能门槛，而不是做成了任何新事情。第三，对选型的人最有用的一点：那些日志里的约束，是一个人在决定这个工具不许做什么。这恰恰就是审批闸门在干的活，也是本地图上每一个认真的 harness 都要在循环里放一个的原因。如果你让 agent 带着生产凭据跑，本仓库相关的页面是[可观测性与评估](comparisons/observability-and-evals.md)——因为真正持久的防御是一份事后读得懂的日志——以及每个 profile 里记录的逐工具审批模型。

来源：[Aurora 勒索软件针对 ESXi，滥用 Cursor Agent 做利用](https://gambit.security/blog-posts/aurora-ransomware-targets-esxi-abuses-cursor-agent-for-exploitation)、[勒索软件操作者把 Cursor Agent 开进十家受害机构内网](https://oodaloop.com/briefs/cyber/ransomware-operator-ran-cursor-agent-inside-ten-victim-networks/)、[Aurora 勒索软件操作者用 Cursor AI 攻击 10 个目标](https://thehackernews.com/2026/08/aurora-ransomware-operators-use-cursor.html)。

## 2026-08-21 —— Codex CLI 在热度榜上从 #9 跳到 #2

OpenAI 于 2026 年 8 月 21 日宣布 **Codex 活跃用户 2000 万**。

**对选型的影响：** [Codex CLI](agents/codex.md) 从 #9 到 #2，**周 star 率跳增 4.5 倍**，是本地图记录过最大的一次重新加速；这段时间的 release 都是常规增量（Bedrock Runtime 支持、带 MCP 工具的异步 hooks、会话 fork 与恢复、TUI 对话导出）。本地图一直在跟的那条大趋势没有变：厂商在**访问方式**上竞争，不在循环上。

来源：[GPT-5.6](https://openai.com/index/gpt-5-6/)、[openai/codex releases](https://github.com/openai/codex/releases)。

## 2026-08-13 —— DeepSeek 开源了一个没有内核的 harness

**DeepSeek 于 2026-08-13 以 MIT 发布 [`deepseek-ai/deepseek-harness`](https://github.com/deepseek-ai/deepseek-harness)**，形态是 developer preview。它的组织思想是**一切皆插件**——而且连循环也算在内。引自项目自己的架构文档：*"产品的每一部分都是插件，包括模型适配器、工具注册表、会话日志，以及 agent loop（智能体循环）本身，因此每个都可以从配置替换。"*，并且*"不存在需要打补丁的特权内核"*。底下的内核是 [Cordis](https://github.com/cordiverse/cordis)；组合方式是一叠 bundle 加上有序的 patch 文件，`dsh --profile web --dump-config` 会打印这台机器实际启动的那棵树。

它交付的是完整产品而不是一个库：本地 Web UI（`npx @deepseek-ai/dsh web`，端口 3080）、headless 一次性运行器、带 TypeScript 与 Python 客户端的 JSON-RPC SDK，以及供自动化用的 ACP server。采纳速度极端——发布后**24 天内 21.4 万 star、2.51 万 fork**。

**对选型的影响：** 本地图的 [harness 路线](comparisons/agent-harness-frameworks.md)此前有三种形态——你 fork 的循环（[Pi](agents/pi.md)、[jcode](agents/jcode.md)）、驱动其他循环的 meta-harness（[QM](agents/qm.md)、[Omnigent](agents/omnigent.md)）、部署在 HTTP 后面的 harness（[TrueForge](agents/trueforge.md)）。`dsh` 是第四种：**一个没有内核可 fork 的 harness**——扩展意味着在旁边挂一个插件，而卸载能干净回滚，因为注册行为是可逆的 effect。诚实的反面是项目给自己贴的标签：developer preview、明说会破坏兼容、插件契约未冻结。所以选型问题是：你在建的东西是会持续变化的（合适），还是想钉住接口然后走人的（不合适）。另有一条本地图欠读者的流程说明：这么大一个仓库在本榜外躺了 24 天，那是扫描环节的失职，不是判断结果。详见 [DeepSeek Harness](agents/deepseek-harness.md)。

来源：[deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)、[架构文档](https://github.com/deepseek-ai/deepseek-harness/blob/main/docs/architecture.md)、[DeepSeek open sources an agent harness where everything is a plugin](https://thenewstack.io/deepseek-harness-open-source-plugins/)。

## 2026-08-05 → 08-10 —— Meta 进入厂商 CLI 阵营；Claude Code 支持自托管

一周之内落地了三件事，而它们共同推动的是厂商层，不是开源层。

**Meta 在 8 月 5 日发布了 [Muse Code](https://research.meta.ai/blog/introducing-muse-code-and-muse-spark-1-2)（beta）**，一个终端 coding agent，底下是新的 coding 向模型 **Muse Spark 1.2**。它一条命令安装，每个任务可以调度多个常驻子 agent，而真正有辨识度的一点是：每一次模型调用、工具运行、审批和编辑都会追加写入本地事件日志，使运行时**可精确重放、可从崩溃处重启**，因而能扛长任务。内置技能是 `/plan`（把任务变成需要审批的计划）、`/grill`（对该计划做压力测试）和 `/goal`。Muse Spark 1.2 通过 Muse Code、Meta Model API 和 OpenRouter 提供。

**Anthropic 在 8 月 6 日把 [Claude Code 自托管环境](https://claude.com/blog/run-claude-code-sessions-on-your-own-compute)推入公开 beta** —— 会话跑在客户自己的基础设施上，在客户自己的网络里、紧挨内部服务，而不是 Anthropic 托管的算力。仅限 Team 和 Enterprise，默认关闭，使用 ZDR 的组织不可用。

**OpenAI 在 8 月 10 日发布 [GPT-5.6-Cyber](https://developers.openai.com/api/docs/models/gpt-5.6-cyber)**，基于 GPT-5.6 Sol 的安全专用模型，需通过 Daybreak 计划审批才能使用。

**对选型的影响：** 本地图 7 月写过"每一家主要模型厂商现在都有自己的一方 coding CLI"，并把这个阵营列为 Anthropic、OpenAI、Moonshot、小米、xAI。Meta 是当时显眼的缺席者，现在不是了——但要注意它是*怎么*来的。

> **更正（2026-09-06）。** 那份名单是错的，本条原标题「Meta 补上厂商 CLI 的最后一块」也是错的。**谷歌的 [Gemini CLI](agents/gemini-cli.md)（Apache-2.0，10.7 万 star）与阿里的 [Qwen Code](agents/qwen-code.md)（Apache-2.0，2.77 万）当时都早已在发**，而两者既不在 7 月那次点名里，也直到 9 月 6 日那次覆盖面审计之前根本不在本地图里。Meta 没有补上最后一块；它加入的是一个本地图数错了的阵营。下面这段保持原样，只加这条更正，不做无声改写。Muse Code 是通过 Meta Model API 分发的 beta，**没有公开仓库**，所以它连 Grok Build 那种 source-available 的一端都没够到；本地图的榜单也因此不跟踪它。厂商阵营在不到一个月里迅速填满，而且填进来的多半是你读不到源码的 agent——这才是真正的故事；而按上面那条更正，它当时其实比本条以为的还要满。同时，Claude Code 和 GPT-5.6-Cyber 从另一个角度指向同一件事：厂商现在竞争的差异点是**部署方式与访问控制**——这个 loop 跑在谁的基础设施上、谁被允许跑它——而不是 loop 本身。Muse Code 那个可精确重放的事件日志，是这批发布里唯一一个真正的能力想法，而它对付的正是[观测层](comparisons/observability-and-evals.md)从外部切入的同一个持久性问题。Muse Spark 1.2 的指数位次尚未在本地图记录，因此不会出现在[基准与计费](comparisons/benchmarks-and-billing.md)页。

来源：[Introducing Muse Code and Muse Spark 1.2](https://research.meta.ai/blog/introducing-muse-code-and-muse-spark-1-2)、[developer.meta.com/ai/models/muse-spark](https://developer.meta.com/ai/models/muse-spark/)、[Self-hosted environments for Claude Code](https://claude.com/blog/run-claude-code-sessions-on-your-own-compute)、[Claude Code 自托管文档](https://code.claude.com/docs/en/self-hosted-environments)、[GPT-5.6-Cyber](https://developers.openai.com/api/docs/models/gpt-5.6-cyber)。

## 2026-07 → 08 —— "元 harness"出现了

两个项目在相隔几周之内从两端做出了同一件事。**[QM](agents/qm.md)**（`yc-software/qm`，MIT）——Y Combinator 面向 Slack 和 web 的*多人协作* agent——**头七天拿到约 11.4k star、1.3k fork**；**[Omnigent](agents/omnigent.md)**（`omnigent-ai/omnigent`，Apache-2.0）越过 8k。两者都不自带 agent 循环。它们都是把*别人的* harness——Pi、OpenCode、Codex、Claude Code、Cursor、Hermes——收到一个接口背后的层，并补上裸循环缺的东西：身份、审批策略、花费上限、沙箱、调度和会话连续性。

**对选型的影响：** 过去两年，harness 的问题一直是"我 fork 哪一个"。这两个项目假定答案是"好几个，而且这没问题"——这等于押注循环本身正在商品化，持久价值在它上面那层治理里。如果这个押注成立，"选哪个 harness"就变成一个可逆决策，真正重要的选择上移了一层。注意两者在"记账单位"上分得很干净：QM 的单位是**组织**（按人和按房间各一个作用域、一档由管理员设定的安全姿态、自托管在你自己的云里），Omnigent 的单位是**开发者**（一个会话跟着你在终端、浏览器、手机和桌面之间走，可跑在九家云沙箱供应商上）。也要注意成熟度：QM 才几天大，Omnigent 自标 alpha，所以这是一个值得跟踪的形态，还不是一个值得依赖的层。QM 还带着本地图为 Grok Build 标注过的那类治理提醒，只是换了一种形式——许可证是 MIT，但贡献只接受*文字提案*，不收代码。详见 [QM](agents/qm.md)、[Omnigent](agents/omnigent.md)、[agent harness 框架](comparisons/agent-harness-frameworks.md)。

来源：[yc-software/qm](https://github.com/yc-software/qm)、[qm.ycombinator.com](https://qm.ycombinator.com)、[omnigent-ai/omnigent](https://github.com/omnigent-ai/omnigent)、[omnigent.ai](https://omnigent.ai)。

## 2026-07-24 —— Opus 5 让前沿档重新变成可选项

**Anthropic 于 2026-07-24 发布 [Claude Opus 5](https://www.anthropic.com/news/claude-opus-5)**，距 Fable 5 退出订阅内含十七天。Anthropic 的定位是接近 Fable 5 的前沿智力。具体主张：**CursorBench 3.2 距 Fable 5 峰值 0.5% 以内**、**OSWorld 2.0 优于所有模型**、**ARC-AGI 3 约为次优模型的 3 倍**、Frontier-Bench v0.1 达到 Opus 4.8 的两倍以上。它带 **1M token 上下文窗口，既是默认也是上限**，最大输出 128k，默认开启思考，并有五档 effort 设置。它成为 **Claude Max 的默认模型**、Pro 上最强的模型；被安全分类器拦下的请求回退到 Opus 4.8。网安轴上它刻意落后于 Mythos 5。

三周半前的 **6 月 30 日**，**Claude Sonnet 5** 已落地，定位接近 Opus 4.8。

**对选型的影响：** 7 月 7 日把 Anthropic 的天花板改成了按量计费，于是真正的问题往下沉了一档：*不花额度的时候你跑什么？* Opus 5 就是答案，而且强到让前沿档对多数工作真的变成可选项，而不是默认。再加上 Sonnet 5，Anthropic 侧现在是三级阶梯。本地图的路线表把天花板和默认档当作两个独立的选型决策。详见 [Claude Opus 5](agents/claude-opus-5.md)、[Claude Code](agents/claude-code.md)。

来源：[Introducing Claude Opus 5](https://www.anthropic.com/news/claude-opus-5)、[Introducing Claude Sonnet 5](https://www.anthropic.com/news/claude-sonnet-5)。

## 2026-07-14 —— xAI 发布 Grok Build，"开源"就此分成两种

SpaceXAI（xAI）发布了 **[Grok Build](agents/grok-build.md)**（`grok`），一个 Claude Code 形态的 Rust 终端 coding agent——全屏 TUI、CI 用的 headless 模式、以及让编辑器驱动它的 Agent Client Protocol server，外加 MCP server、skills、插件、hooks 和沙箱。它**在 15 天内拿到 23.2k star、4.4k fork**，是本地图记录过的最快首秀。至此每家主要模型厂商都有了自己的第一方 coding CLI。

**对选型的影响：** 厂商 CLI 这一格基本填满了（Anthropic、OpenAI、月之暗面、小米、xAI），所以"选哪个 coding CLI"越来越取决于"你在为哪个模型付费"。更耐久的一课是本地图现在必须讲明的治理分叉：Grok Build 是 **Apache-2.0，但不接受贡献**——它是私有 monorepo 的周期性导出，树内还带有 `openai/codex` 和 `sst/opencode` 工具代码的移植。"源码可见"和"社区共建"已经明显分道扬镳，而 LICENSE 文件不再能告诉你拿到的是哪一种。详见 [Grok Build](agents/grok-build.md)、[终端编码 CLI 对比](comparisons/coding-cli-agents.md)。

来源：[xai-org/grok-build](https://github.com/xai-org/grok-build)、[x.ai/cli](https://x.ai/cli)、[docs.x.ai/build/overview](https://docs.x.ai/build/overview)。

## 2026-07-09 —— Codex 并入 ChatGPT；GPT-5.6 发布

OpenAI 把独立的 Codex 应用并入 ChatGPT 桌面应用（macOS/Windows）：Codex 成为与 Chat 和新的 agentic 模式 **ChatGPT Work** 并列的专属编码入口，所有计划（含免费版）可用。同日，**GPT-5.6** 在 ChatGPT、Codex 和 API 全面接棒 GPT-5.5，分三档——Sol、Terra、Luna，另有 Ultra 多 agent 模式。Codex 周活超 500 万，其中 100 万以上用于软件开发以外的工作。

**对选型的影响：** OpenAI 侧"选哪个 coding agent"的问题坍缩成"你怎么用 ChatGPT"——移动的是产品边界，不只是能力。GPT-5.6 Sol 领跑 Artificial Analysis 编码 agent 指数（80，vs Fable 5 77.2、GPT-5.5 76.4、Opus 4.8 72.5），GPT-5.5 就此成为过渡选择。详见 [Codex](agents/codex.md)、[GPT-5.5](agents/gpt-5.5.md)。

来源：[OpenAI Codex changelog](https://learn.chatgpt.com/docs/changelog)、[GPT-5.6 公告](https://openai.com/index/gpt-5-6/)、[Axios](https://www.axios.com/2026/07/09/ai-openai-gpt-release)。

## 2026-03 → 06 —— 中国的桌面 agent 品类打开了（补录）

三个产品，一种形态。**腾讯于 2026-03-09 发布 [WorkBuddy](agents/workbuddy.md)** —— 一个全场景 AI 办公工作台：拆解自然语言目标、在你授权的目录里干活、并行调度 100+ 个预置领域专家，并从企业微信、QQ、飞书或钉钉指挥。**月之暗面于 2026-06-03 至 06-04 让 [Kimi Work](agents/kimi-work.md) 开启公测** —— 面向知识工作的桌面 agent，按厂商自己的说法，它的内核就是 [Kimi Code](agents/kimi-code.md)：挂载文件夹、一个会在实时网页上导航的浏览器扩展、内置 cron 引擎，以及一个 agent 集群。而**智谱的 [ZCode](agents/zcode.md)** 从轻量编辑器长成了 agentic 开发环境，带长周期 "Goal" 任务，并可从微信、飞书或 Telegram 远程操控。

到 2026 年 6 月，二手市场跟踪把 17 款中国桌面办公 agent 合计放在月访问 6,000 万以上，其中 WorkBuddy 2,097 万——超过第二三名之和。阿里在 7 月把三个 agent 产品整合成一个办公产品；字节把豆包推向同一战场。

**对选型的影响：** 两件事，第二件更不舒服。第一，**编码 agent 的循环现在就是通用工作的循环**——Kimi Work 是最清楚的案例，因为厂商直说它的内核是一个编码 agent。本地图关于审批闸、沙箱、长周期跑偏所积累的一切，可以直接迁移到一个以你的文档而非仓库为对象的产品上。第二，**这个品类默认闭源**。本地图编码那一侧习以为常的开放 harness 惯例在这里不成立：它们是带授权文件系统访问的闭源客户端，而在 Kimi Work 的情形里，还握着一个你已经登录的浏览器。这是一个治理位置，不是一张功能表，应当作为治理问题来陈述。详见 [WorkBuddy](agents/workbuddy.md)、[Kimi Work](agents/kimi-work.md)、[ZCode](agents/zcode.md)。

来源：[WorkBuddy 产品页](https://copilot.tencent.com/work/)、[腾讯云上的 WorkBuddy](https://cloud.tencent.com/product/workbuddy)、[Kimi Work 产品页](https://www.kimi.ai/products/kimi-work)、[月之暗面宣布 Kimi Work 开启公测](https://cloud.tencent.com/developer/news/4025026)、[ZCode 官网](https://zcode.z.ai)。

## 2026-06-17 —— Vercel 发布 eve，"自建"路线长出了交付面

Vercel 在伦敦的 Vercel Ship 上发布 **[eve](agents/eve.md)**（`vercel/eve`，Apache-2.0），归在它称为 **Agent Stack** 的一组产品里。它的说法是"agent 的 Next.js"：一个 agent 就是**一个目录**——`instructions.md`、`tools/`、`skills/`、`subagents/`、`channels/`、`schedules/`、`connections/`——而框架负责持久化执行（建立在开源 Workflow SDK 上的检查点会话，能扛住崩溃**和**重新部署）、每个 agent 一个沙箱、能让运行无限期暂停且不耗算力的 `needsApproval` 闸门、带独立上下文窗口的 subagent、`defineEval` 测试集，以及 Slack、Discord、Teams、GitHub、Linear、Telegram、Twilio、HTTP 的渠道适配器。头十周拿到 **4.8k star**。**本地图当时漏了它，现在作为补漏记录在此**，同时补上 profile。

**对选型的影响：** eve 改变的是"自建"这条路线的形态，而不只是把它变长。这条路线上其他框架（[LangChain](agents/langchain.md)、[LangGraph](agents/langgraph.md)、[CrewAI](agents/crewai.md)、[LlamaIndex](agents/llamaindex.md)）在[能力矩阵](capabilities/matrix.md)里的"交付面"一列全是 **—**，因为它们是库，agent 最后**出现在哪里**是你自己的事。eve 是这条路线上第一个把渠道、调度、审批都做成框架原语的条目——这让它在"建"这一侧，最接近[元 harness](agents/qm.md) 在"运维"那一侧做的事。代价在最后一列：它是这条路线上唯一一个生产路径写死在某一家平台上的框架（`vercel deploy`，沙箱与模型访问经 AI Gateway），自托管没有写进文档。Apache-2.0 让代码可以搬走，但不让部署可以搬走。这是一个干净且摆在明面上的取舍——用平台换电池——而它就是全部的决策点。

来源：[Introducing eve](https://vercel.com/blog/introducing-eve)、[vercel/eve](https://github.com/vercel/eve)、[eve.dev](https://eve.dev/)、[Vercel debuts eve](https://www.theregister.com/devops/2026/06/19/vercel-debuts-eve-open-source-agent-framework-tries-to-fix-shadow-ai-with-passport/5258726)。

## 2026-06-09 —— Claude 5 家族：Fable 5 与 Mythos 级

Anthropic 发布 **Claude Fable 5** 和 **Claude Mythos 5**——同一底层模型，Fable 5 面向所有人（附加安全措施），Mythos 5 仅限获批组织。Mythos 是位于 Opus 之上的新等级。Fable 5 成为 Claude Code 中 Pro/Max 的默认模型，6 月 12 日因短暂的美国出口管制全球下架，7 月 1 日在更严格的安全分类器后面恢复（被拦截的请求回退 Opus 4.8），7 月 7 日起改为按量计费的 usage credits。两周前（5 月 28 日），**Opus 4.8** 已修复 Opus 4.7 的 tool-calling 问题并推出 Dynamic workflows。

**对选型的影响：** Anthropic 侧的模型层变成两档决策——最难的活花 Fable 5 额度，Opus 4.8 作为可靠默认档。这个家族在本条之后继续补齐：6 月 30 日的 **Sonnet 5**、7 月 24 日的 **[Opus 5](agents/claude-opus-5.md)** 接替 Opus 4.8 成为你实际会跑的那一档，再到 9 月 1 日的 **Fable 5.1**。详见 [Claude Fable 5.1](agents/claude-fable-5.md)、[Claude Opus 5](agents/claude-opus-5.md)、[Claude Code](agents/claude-code.md)。

来源：[Anthropic 公告](https://www.anthropic.com/news/claude-fable-5-mythos-5)、[Redeploying Fable 5](https://www.anthropic.com/news/redeploying-fable-5)、[Opus 4.8](https://www.anthropic.com/news/claude-opus-4-8)。

## 2026-05（持续中）—— `.claude/skills` 浪潮

5 月中旬冲上 GitHub trending 的浪潮持续复利：curated skill 合集与 skills 框架此后一直占据每周热度前 10 的约一半。Star 数截至 2026-08-12：

| 仓库 | Stars | 形态 |
| --- | --- | --- |
| [Superpowers](agents/superpowers.md) | 270.9k | 完整的 skills 框架 + 方法论，接入 Claude Code、Codex、Cursor、Copilot 等 |
| [mattpocock/skills](https://github.com/mattpocock/skills) | 214.3k | Matt Pocock 的个人 `.claude/skills` 精选目录 |
| [anthropics/skills](https://github.com/anthropics/skills) | 168.4k | Anthropic 官方 Agent Skills 参考仓库——模式的上游源头 |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 86.4k | Addy Osmani 面向 coding agent 的生产级工程技能集 |
| [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | 42.1k | 面向 Claude Code 的学术研究管线 |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 33.3k | 覆盖科研/科学/工程/分析/金融/写作的即用型技能 |

进入 8 月，这个浪潮不再在*广度*上扩张，而是开始原地轮换：它已连续两个窗口稳定占据每周前 10 的四席，但成员一直在换，而且涨势越来越集中在两个体量最大的 curated 目录上。在 2026-08-05 → 08-12 窗口里，`mattpocock/skills` 和 `addyosmani/agent-skills` 第一次同时拿下增量榜前两席，后者是在整整缺席一个窗口之后以 4.9 倍跳增回来的（+945 → +4,664）。

**对选型的影响：** `.claude/skills` 模式已经从新鲜事物变成共享基础设施——工程师像当年发布 dotfiles 一样发布自己的技能库，很多任务里技能层和底层 agent 同样重要。但这种集中值得留意：如果一个浪潮的增量越来越归拢到两个个人目录上，那它带的是关键人风险，而不是一个正在扩张的生态。本地图通过 [Superpowers](agents/superpowers.md) 覆盖框架端，curated 合集作为候补跟踪（内容资产而非 agent 表面）；浪潮有自己的榜单，见 [rankings/skill-verticals.md](rankings/skill-verticals.md)。

## 2026-04 —— GPT-5.5 与 "Codex for (almost) everything"

相隔一周的两次 OpenAI 发布定下了春季格局。**4 月 16 日**：并入 ChatGPT 之前 Codex 最大的一次产品更新——任意 macOS app 的后台 Computer Use、同机并行多 agent 执行、带主动建议的内置浏览器、90+ plugin、周活 300 万开发者（3 月初的 2 倍）。**4 月 23 日**：**GPT-5.5** 作为 OpenAI 前沿 agentic 模型发布——Terminal-Bench 2.0 得分 82.7%（发布时最高）、1M token 上下文窗口。

**对选型的影响：** 两者一起抬高了所有 OpenAI 系表面的能力上限，把模型层带进了 agent 选型。两者如今都已被接棒（见 7 月 9 日条目），但仍是"2026 竞赛跑得有多快"的参照点。详见 [GPT-5.5](agents/gpt-5.5.md)、[Codex](agents/codex.md)。

## 2026-01 —— ClickHouse 收购 Langfuse

ClickHouse 收购了 **[Langfuse](agents/langfuse.md)**——star 数最高的开源 LLM/agent 观测平台（截至 2026-07-29 为 32.0k）。Langfuse 以开放内核模式提供追踪、评估、prompt 管理和数据集——核心 MIT，治理类功能在单独的 Enterprise 许可之下——并且自托管仍然免费且不限量。

**对选型的影响：** agent 观测正在被吸收进通用数据基础设施，而不是继续作为独立品类存在；如果你押注某个厂商保持独立，这一点很重要。它同时凸显了本地图现在明确记录的一个区别：在这一层，"开源"横跨四种不同的东西——宽松许可（Opik、Traceloop、Helicone，Apache-2.0）、开放内核（Langfuse）、源码可见但未获 OSI 认可（Arize Phoenix，Elastic 2.0）、以及完全闭源（LangSmith、Braintrust）。Langfuse 表示自己仍然 100% 开源、路线图不变；那是厂商承诺，不是可核实的保证。详见 [Langfuse](agents/langfuse.md)、[观测与评估](comparisons/observability-and-evals.md)。

来源：[Joining ClickHouse](https://langfuse.com/blog/joining-clickhouse)、[ClickHouse 公告](https://clickhouse.com/blog/clickhouse-acquires-langfuse-open-source-llm-observability)、[langfuse/langfuse](https://github.com/langfuse/langfuse)。
