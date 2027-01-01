# Goose

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/agents/goose.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](goose.md)
[![Home](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

One-line take: Goose is closer to an extensible on-machine agent environment than to a narrow coding assistant.

## Quick Read

| Item | Conclusion |
| --- | --- |
| Vendor | Agentic AI Foundation, formerly a Block-led project |
| Route | Extensible local agent across desktop, CLI, and ACP |
| Open source | Yes, [Apache-2.0](https://github.com/aaif-goose/goose/blob/HEAD/LICENSE) |
| Best for | Local agent workflows that need code plus extensions, MCP, and shared desktop / CLI config |
| Main cost | Provider setup, extension permissions, and the product boundary is broader than coding alone |
| Official website | https://goose-docs.ai/ |
| GitHub repo | https://github.com/aaif-goose/goose |

## When To Pick It

- You want an open-source local agent that works across desktop and CLI.
- You want extensions and MCP to matter as much as raw coding help.
- You want one agent surface that can go beyond code into wider local workflows.

## When Not To Pick It

- You only need a narrow coding assistant and nothing else.
- You want a fully managed low-ops cloud product.
- You want a single-purpose project. The same repository also ships oi-kit, an alpha Rust toolkit for building agents.

## Capability Shape

| Dimension | Assessment | Notes |
| --- | --- | --- |
| Local execution | Strong | Running on your machine is core |
| Desktop + CLI | Strong | Shared configuration is a real advantage |
| Extensions / MCP | Very strong | A major reason to evaluate Goose |
| Provider flexibility | Strong | Many provider paths are supported |
| Pure coding focus | Medium | Broader than coding-only workflows |

## Operating Cost

Complexity is Medium. Goose is not especially hard to start, but it becomes more operational as you add providers, extensions, and broader local capabilities.

**It acts without asking by default.** Goose starts in [Autonomous mode](https://goose-docs.ai/docs/guides/managing-tools/goose-permissions), so it can edit or delete files without approval. Switch to Smart or Manual Approval if you want to be asked.

## Bottom Line

Goose makes sense when you want an open local agent that can code, extend itself, and bridge into wider workflows without immediately jumping to a heavyweight hosted platform.
