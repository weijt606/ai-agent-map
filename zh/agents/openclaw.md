# OpenClaw

[![ZH](https://img.shields.io/badge/ZH-CURRENT-dc2626?style=for-the-badge&labelColor=991b1b)](openclaw.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../agents/openclaw.md)
[![主页](https://img.shields.io/badge/%E8%BF%94%E5%9B%9E-%E4%B8%BB%E9%A1%B5-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

一句话：OpenClaw 是一个自己部署的开源 agent 平台，把 agent 接到聊天软件、浏览器、设备和定时任务上，适合长期运行的助手。它比单纯的编程工具重得多，而且默认直接在主机上执行命令、不需要批准；接入其他人或对外开放之前，先设好审批和沙箱。

## 一眼判断

| 项目 | 结论 |
| --- | --- |
| 厂商 | OpenClaw Foundation（独立非营利组织） |
| 路线 | 自托管 runtime / gateway |
| 是否开源 | 是，[MIT](https://github.com/openclaw/openclaw/blob/HEAD/LICENSE) |
| 最适合 | 消息渠道、设备、工具、长期运行型助手 |
| 主要代价 | 路由、安全、权限和运维决策很多 |
| 官网 | https://openclaw.ai |
| GitHub 仓库 | https://github.com/openclaw/openclaw |

## 什么时候选它

- 你需要把 agent 接到浏览器、设备节点、消息平台和定时任务。
- 你希望本地优先、自托管，并且保留很强的控制面。
- 你真正要搭的是运行层，而不是单个 coding assistant。

## 什么时候别选

- 你只要一个最小化 coding agent。
- 你希望完全托管、几乎零运维。
- 你只关心 issue-to-PR 执行，不关心渠道和 runtime。

## 能力侧写

| 维度 | 判断 | 备注 |
| --- | --- | --- |
| Tool use | 很强 | 能力面很宽 |
| Code execution | 强 | 可接主机和容器环境 |
| Multi-agent routing | 强 | 适合做复杂路由 |
| Messaging / delivery | 很强 | 多渠道是重点优势 |
| Device integrations | 强 | 很适合把 agent 接进真实设备 |

## 使用代价

复杂度是 High。OpenClaw 的能力很大，但这不可能免费，它会要求你在安全、权限、路由和运维上做更多判断。

**默认设置很宽松。** 命令直接在主机上执行，[不需要批准](https://github.com/openclaw/openclaw/blob/main/docs/tools/exec.md)，[沙盒也是关闭的](https://github.com/openclaw/openclaw/blob/main/docs/gateway/sandboxing.md)。在接入其他人或对外开放之前，先把这两项设好。

## 最后一句

如果你要的是“agent operating layer”，OpenClaw 很有意思；如果你只想写代码，它通常太重。