# MiMoCode

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](mimocode.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/mimocode.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话定位：MiMoCode 是小米官方的终端 coding agent，用法和 Claude Code 很像，也能把项目记忆存成本地文件、跨会话使用，不过这项记忆正在改成需要你自己打开的选项。

> **与 [CodeWhale](codewhale.md) 的区别：** CodeWhale 是第三方用 Rust 写的 TUI，*包装* DeepSeek + MiMo 模型。MiMoCode（`XiaomiMiMo/MiMo-Code`，2026-06-10 上线）是小米自家为 MiMo 系列出的第一方 CLI。画面里有同一个模型家族，但厂商和代码库都不同。

## 快速看点

| 项目 | 结论 |
| --- | --- |
| 厂商 | 小米（MiMo 团队） |
| 路线 | 直接执行——终端 coding agent |
| 开源 | 是 |
| 实现 | TypeScript |
| 许可 | MIT |
| 模型 | MiMo Auto（限时免费、零配置通道；2026-10-12 更新的 npm README 里仍有，主 README 已不再列出）；小米 MiMo 平台；任意主流 LLM API |
| 适合谁 | 想用终端 coding agent 长期做同一个项目，并希望记忆是看得见、改得动的文件的开发者 |
| 主要代价 | 很新（2026 年 6 月上线）——功能面和稳定性还在快速变动 |
| GitHub 仓库 | https://github.com/XiaomiMiMo/MiMo-Code |

## 什么时候选它

- 你想要内置的项目记忆，而不是另装插件：MiMoCode 可以维护项目 `MEMORY.md`、自动会话 checkpoint、草稿笔记和每个任务的进度，都能按关键词检索（SQLite FTS5）。主分支在 2026-12-26 把它改成了[默认关闭](https://github.com/XiaomiMiMo/MiMo-Code#persistent-memory)，启动时要加 `MIMOCODE_ENABLE_MEMORY=1`；这次改动之前的版本默认是开的。
- 你想要零配置启动——内置的 **MiMo Auto** 通道限时免费（以 npm README 为准，截至 2026-10-12）、不需要 API key，如果你已经用 Claude Code，还能一步导入。
- 你的会话很长，比起速度更在意上下文能不能接上。打开记忆后，窗口快满时 MiMoCode 会用最新的 checkpoint 和记忆重建上下文；记忆关着时，就只做普通的压缩。

## 什么时候不选

- 你希望新会话一打开就了解项目，不用任何设置。即使打开了记忆，新会话也只会被告知记忆文件在哪、怎么搜，要等 agent 自己去查，内容才会进入上下文。
- 你需要久经考验的工具——它 2026-06-10 才上线，还非常早期，会快速变化。
- 你把厂商中立的可移植性当作头号卖点——MiMoCode 支持自定义 provider，但优先围绕 MiMo 栈搭建；[Pi](pi.md) 或 [OpenCode](opencode.md) 是更中立的底座。
- 你想把任务交给在云端运行的 agent。那是 [Codex](codex.md) 或 [Devin](devin.md) 的领地。

## 能力轮廓

| 维度 | 评估 | 说明 |
| --- | --- | --- |
| 终端工作流 | 强 | TUI 原生；`build` / `plan` 两个 agent 用 Tab 切换，另有 `/compose-next` skill，把一个功能从写规格做到评审 |
| 跨会话记忆 | 中 | 项目记忆、checkpoint、笔记和任务进度都存在本地文件里；主分支从 2026-12-26 起需要手动打开 |
| 上下文管理 | 强 | 记忆打开时自动存 checkpoint，并在 token 限额内重建上下文；关闭时用普通压缩 |
| 多 provider 支持 | 中 | 默认 MiMo Auto + 小米平台；支持自定义 OpenAI 兼容 provider |
| 后台执行 | 中 | [subagent](https://github.com/XiaomiMiMo/MiMo-Code#subagent-system) 可以并行、在后台工作；`mimo run` 不开 TUI 也能跑 |

## 使用成本

复杂度：低。安装是一行脚本或 `npm install -g @mimo-ai/cli`，首次启动会带你走完配置；MiMo Auto 暂时把 API key 这一步完全省掉。真正的成本是成熟度：这个项目 2026 年 6 月才上线，记忆系统、agent 模式和 provider 方案都还在动。记忆的默认开关就是一例，更新后记得检查。

## 底线

MiMoCode 是小米官方为 MiMo 模型出的 CLI，项目记忆就是你能直接打开看的普通文件。如果你长期在同一个代码库里干活，又能接受一个 2026 年 6 月才上线的新工具，值得一看，但要先确认记忆已经打开。如果你需要稳定性或厂商中立，[OpenCode](opencode.md) 或 [Pi](pi.md) 更稳。别把它和 [CodeWhale](codewhale.md)（第三方 DeepSeek + MiMo TUI）搞混；想要 Moonshot 官方的 Kimi CLI，看 [Kimi Code](kimi-code.md)。
