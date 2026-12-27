# Open Interpreter

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/open-interpreter.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](open-interpreter.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

> *2026-12-27:* this page is rewritten. Open Interpreter used to be a Python tool that ran model-written code on your machine without a sandbox. The repository now holds a different program: a coding agent in Rust, based on OpenAI's Codex. The README sends users of the original to a community fork, [endolith/open-interpreter](https://github.com/endolith/open-interpreter).

One-line take: Open Interpreter is a terminal coding agent forked from Codex and tuned for low-cost and open models. It can switch between the harness styles of other agents to suit the model you run.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Open Interpreter |
| Route | Terminal coding agent for low-cost and open models |
| Open source | Yes (Apache-2.0) |
| Best for | Developers who want a Codex-like terminal agent on models such as Kimi K3, DeepSeek or GLM |
| Main cost | A young codebase that follows Codex upstream; model usage is billed by the provider you connect |
| Official website | https://www.openinterpreter.com |
| GitHub repo | https://github.com/openinterpreter/openinterpreter |

## When To Pick It

- You like the Codex terminal workflow but want to run other providers' models. `/model` switches provider and model, and OpenAI-compatible endpoints work through Chat Completions.
- You want the harness to match the model. `/harness` offers styles such as `claude-code`, `kimi-code`, `qwen-code`, `zcode` and `minimal`.
- You want it inside an editor: `interpreter acp` runs it as an Agent Client Protocol agent.
- You already build on the Codex SDK. The README documents a one-line binary override, because it speaks the same exec protocol.

## When Not To Pick It

- You want the old Python tool. Tutorials for `pip install open-interpreter` describe that version, not this one; see the community fork.
- You mainly use OpenAI models. [Codex](codex.md) is the upstream project.
- You want a tool with a long record. The first release of the Rust version listed on GitHub is from June 2026.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Model flexibility | Strong | Many hosted providers, plus OpenAI-compatible endpoints |
| Harness switching | Strong | Ten styles listed in the README |
| Safety / sandboxing | Strong | Read-only, workspace-write and full-access modes on macOS, Linux and Windows, with separate approval policies |
| Extensibility | Strong | MCP, skills, hooks and `AGENTS.md`; shared `.agents/skills` directories |
| Multi-agent | Medium | Subagents are on by default, up to 6 threads at once in the documented settings |
| UI testing | Medium | A bundled QA skill drives web apps with agent-browser and native apps with Cua |
| Maturity | Medium | Version numbers are still 0.0.x |

## Operating Cost

Complexity is Low to Medium. Installation is one command, and anyone who has used Codex will know the interface. Read the [sandbox and approvals page](https://www.openinterpreter.com/docs/terminal/sandbox) first: `--yolo` removes both the prompts and the sandbox.

## Bottom Line

Judge it as a Codex-style agent for non-OpenAI models, next to [opencode](opencode.md), [Kimi Code](kimi-code.md) and [Qwen Code](qwen-code.md). What people wrote about Open Interpreter before June 2026 is most likely about the earlier program.

## Sources

- [README](https://github.com/openinterpreter/openinterpreter/blob/main/README.md) · [LICENSE](https://github.com/openinterpreter/openinterpreter/blob/main/LICENSE) · [Releases](https://github.com/openinterpreter/openinterpreter/releases)
- [Sandbox and approvals](https://www.openinterpreter.com/docs/terminal/sandbox) · [Subagents](https://www.openinterpreter.com/docs/terminal/subagents) · [Migrate](https://www.openinterpreter.com/docs/terminal/migrate), read 2026-12-27
