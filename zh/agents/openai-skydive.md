# OpenAI Skydive

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](openai-skydive.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/openai-skydive.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：Skydive 是 OpenAI 放在 macOS 和 Windows 版 ChatGPT 桌面应用里的实时电脑操作 agent。你用语音或文字告诉它做什么，它就当着你的面操作你自己的电脑，点击、输入、在应用之间切换，你可以边看边纠正；按 OpenAI 的测量，速度是 ChatGPT 之前电脑操作功能的 10 倍以上。

## 快速看点

| 项目 | 结论 |
| --- | --- |
| 厂商 | OpenAI |
| 路线 | 消费级个人 agent（在你自己的电脑上实时操作） |
| 开源 | 否 |
| 形态 | **macOS 版和（2026-12-18 起）Windows 版 ChatGPT 桌面应用**里的一个模式：头像旁边的图标、Dock 里的同一个图标或快捷键都能开启。同一次会话里语音和文字可以混用。它能在屏幕上方的叠加层里写字、画图、做标注 |
| 状态 | **2026-12-14** 在 macOS 上发布；**2026-12-18** 起"now available in the ChatGPT desktop app for Windows"。被排除的地区仍是"soon" |
| 在哪里跑 | **你自己的电脑**。应用把整个桌面的实时视频流传给模型，而不是循环截图；你的语音以音频 token 直接进模型 |
| 模型 | **GPT-6.1 Terra**，属于"the GPT-6 model family"：OpenAI 把 Skydive 和 ChatGPT 现有电脑操作功能里的"the same model"（Fast 档的 GPT-6.1 Terra）对比，安全细节写在"the Skydive appendix of the GPT-6.1 Terra system card"里（模型家族见 [GPT-6 Astra profile](gpt-6-astra.md)） |
| 可用范围 | **Pro**（所有 Pro 档）和 **Business Premium**。用量计入你现有的 ChatGPT 与 Codex 用量额度；Pro 500 多一个"Fastest"速度档 |
| 地区 | Pro：**不含欧洲经济区、英国和瑞士**；Business Premium：全球。[帮助页](https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows)对 Mac 和 Windows 写的是同样的方案和地区。Plus 和 Business Standard 有限时试用，2027-01-02 结束 |
| 最适合 | 在自己电脑上跨应用做重复操作，而且你愿意在旁边看着 |
| 主要代价 | 它会持续看到你的整个屏幕，而且只能在你的电脑上当面干活 |
| 官方页面 | https://openai.com/index/meet-skydive/ |

## 它和 ChatGPT dots 的区别

两者都是 ChatGPT 里的 OpenAI agent，但站在两头。[dot](chatgpt-dots.md) 在云端自己的电脑上干活，按天跟踪一件事，自己决定什么时候跟进。Skydive 是**现在、在你的电脑上、当着你的面**干活：它是操作你已有软件的更快方式，也能教你，因为它可以在屏幕上圈出该点哪里。它"will often start working on the first step of a task while you're still describing the full request"（经常在你还没说完时就开始做第一步）。

速度方面，OpenAI 报告：与 ChatGPT 现有电脑操作功能里的同一模型（Fast 档的 GPT-6.1 Terra）相比，Default 档响应时间快 17 倍，Fastest 档快 26 倍；在 OSWorld 2.1 上"around 2 minutes per task compared to 11 minutes before"（每个任务约 2 分钟，之前 11 分钟），准确率"similar"（相近）。厂商自报。

## 什么时候选它

- 你在多个桌面应用之间做重复工作，想用说的代替一步步点，同时自己盯着。
- 你在学不熟悉的软件，想要一个能在屏幕上指给你看的 agent。
- 你已经在用 Business Premium，或在欧洲经济区、英国、瑞士以外用 Pro。

## 什么时候不选它

- 你想在自己不在的时候把事办完。Skydive 是在你的机器上当面干活；后台跑腿请看 [ChatGPT dots](chatgpt-dots.md)、[Gemini Task](gemini-task.md) 或 [Claude (Cowork)](claude-cowork.md)。
- 你在欧洲经济区、英国、瑞士用 Pro。
- 你不愿意让 agent 持续看到整个屏幕。

## 权限与数据

会话期间 agent 能看到你整个桌面。OpenAI 说使用 Skydive 应用时，"for any reason"都不会保存屏幕的图像或视频、麦克风的音频；但**如果安全检查标记了问题**，可能保留你输入或说出内容的文字记录、屏幕内容的文字摘要和 Skydive 的操作记录。安全机制会实时检查 Skydive 将要说的话和要做的操作，可以在动作发生前拦下。它"will always prioritize user inputs over agent inputs"（始终优先你的输入），所以一动鼠标就由你接管；发送消息、永久删除文件这类操作前，它会"ask for your review and pause for a few seconds"（请你确认并停几秒）。停止它可以点屏幕上的停止按钮、连按两次 Esc，或按开启它的同一个快捷键。

## 结论

OpenAI 称它是"the fastest way for AI to operate a computer"（AI 操作电脑最快的方式）：它当着你的面操作你自己的桌面，你是在旁边看，而不是等结果。上限取决于你的应用：OpenAI 自己说它"still has to wait for apps and websites to respond"。如果你用 Business Premium，或在欧洲经济区、英国、瑞士以外用 Pro，值得一试；想在自己不在时办完的事，[个人 agent](../comparisons/personal-agents.md) 页上的云端 agent 更合适。

## 来源

- [Meet Skydive（OpenAI，2026-12-14，12-18 更新）](https://openai.com/index/meet-skydive/)
