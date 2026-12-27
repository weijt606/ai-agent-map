# Jules

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](jules.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/jules.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：已停止服务。谷歌将于 2026 年 12 月 31 日关闭 Jules，并宣布 11 月 11 日之后转为只读。不要再选它；用过的人请先导出数据。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | Google |
| 路线 | 托管云端 coding agent（正在关停） |
| 状态 | [2026 年 10 月 29 日公告](https://jules.google/docs/changelog/)：11 月 11 日之前可以把会话做完，之后只读，12 月 31 日关闭 |
| 是否开源 | 否 |
| 最适合 | 不再适合新用户。老用户只需要用它导出历史数据 |
| 主要代价 | 只存在 Jules 里的内容，要在关闭之前导出 |
| 官网 | https://jules.google/ |

## 什么时候选它

- 只有一种情况：你以前用过它，还需要在关闭之前导出数据。

## 什么时候别选

- 你现在正在选工具。它将于 2026 年 12 月 31 日关闭。

## 如果你用过它

- **代码不受影响。** 谷歌说代码、分支和 PR 本来就在 GitHub 上，会原样保留。
- **其余内容请在 12 月 31 日前导出。** 导出范围包括账号设置、环境变量、定时任务、已连接的仓库、记忆、安装脚本，以及每个会话的提示词、计划、活动日志和补丁。
- **怎么导出。** 先运行 `npm install -g @google/jules`，再运行 `jules login`，然后在主目录打开一个命令行 coding agent，粘贴[谷歌公告](https://jules.google/docs/changelog/)里的导出提示词。导出的文件夹可能含有环境变量里的密钥，不要放进任何仓库。

## 换成什么

谷歌没有指定直接的替代品，只说从 Jules 学到的东西会用在其他产品里，包括 [Google Antigravity](antigravity.md)。后者的 agent 跑在你自己的机器上，不能原样替换。想交出任务、收回 PR，可以看：

- [Codex](codex.md)：OpenAI 的 coding agent，带云端任务。
- [Devin](devin.md)：以委派为核心的托管云端 agent。
- [GitHub Copilot](github-copilot.md)：把 GitHub issue 指派给它，它来开 PR。

## 它曾经是什么

Jules 把 GitHub 仓库克隆到谷歌运行的云端虚拟机里，先做计划，再交回 diff 或 PR。它有网页端、CLI，以及一直停在 alpha 的 REST API。

## 最后一句

Jules 已经是云端 coding agent 的历史，不是 2027 年的选项。导出需要的数据，然后换工具。

## 来源

- [Jules 更新日志，“Jules Turndown”（2026-10-29）](https://jules.google/docs/changelog/) · [Jules 文档](https://jules.google/docs/) · [Jules API 参考](https://jules.google/docs/api/reference/)
