# How Memory Works In 20 Agents

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/capabilities/memory-records.md)
[![EN](https://img.shields.io/badge/EN-CURRENT-2563eb?style=for-the-badge&labelColor=1d4ed8)](memory-records.md)
[![Matrix](https://img.shields.io/badge/BACK-MATRIX-0d9488?style=for-the-badge&labelColor=0f766e)](matrix.md)

"Has memory" can mean that your preferences come along in every chat, or that there is a code index the agent has to go and query. This page sets out what 20 projects store, how it comes back and whether you can delete it. All of them used to carry ● for memory in the [capability matrix](matrix.md).

**How this was checked:** by reading each project's public code and official documentation on 2026-12-28. Nothing was run, so these records say nothing about how good the recall is. Each record names what was read and what was not confirmed. The fields are explained in [evidence records](evidence-records.md).

**How the mark is set:** ● needs both of these: the project itself presents memory as a main reason to pick it, and memory works by default or comes as a complete method you only configure. One of the two earns ◐. On that rule 13 keep ● and 7 move to ◐.

## At A Glance

| Project | Memory | What it remembers | Does it come back by itself? |
| --- | :-: | --- | --- |
| [claude-mem](#claude-mem) | ● | Work notes and session summaries | Yes, an index at session start |
| [CodeGraph](#codegraph) | ● | The codebase | No, the agent queries it |
| [CowAgent](#cowagent) | ● | Daily notes and long-term facts | Yes, the main file |
| [DeerFlow](#deerflow) | ● | Facts about the user and summaries | Yes, within a budget |
| [GenericAgent](#genericagent) | ● | Procedures, scripts and facts | The index only |
| [Graft](#graft) | ● | The codebase, plus written learnings | Yes, matching learnings, with hooks |
| [Graphify](#graphify) | ● | The codebase and its documents | No, the agent queries it |
| [Hermes Agent](#hermes-agent) | ● | Short notes and past conversations | Yes, all short notes |
| [Mastra](#mastra) | ● | Conversations; more if turned on | The last 10 messages of a thread |
| [Letta (MemGPT)](#letta-memgpt) | ● | Files the agent edits, and its conversations | Yes, the core files |
| [Mercury Agent](#mercury-agent) | ● | Statements about its owner | Yes, 2 to 8 per message |
| [Nod](#nod) | ● | Notes about its owner and task steps | Yes, every active note |
| [QwenPaw](#qwenpaw) | ● | Conversation notes and a merged digest | No by default, the agent searches |
| [Agent Zero](#agent-zero) | ◐ | Facts and working solutions | Yes, close matches |
| [LangGraph](#langgraph) | ◐ | Thread state, and whatever you write | Thread state only, once set up |
| [MiMoCode](#mimocode) | ◐ | Project facts and checkpoints | Only when a long session is rebuilt |
| [nanobot](#nanobot) | ◐ | Summaries and long-term facts | Yes, the core files |
| [OpenHuman](#openhuman) | ◐ | Conversations, documents and learnings | Sometimes, from an earlier lookup |
| [QM](#qm) | ◐ | Facts per person, channel or group | Yes, relevant facts each turn |
| [Understand Anything](#understand-anything) | ◐ | The codebase | No, a skill or MCP server is called |

## claude-mem

Profile: [claude-mem](../agents/claude-mem.md)

| Field | Value |
| --- | --- |
| `claim` | It records what a coding agent does, has a model turn that into short observations and session summaries, and shows an index of them when the next session starts. |
| `score` | ●: Memory across sessions is the whole product. Capture, storage, session-start injection, search and deletion are all present in the code. |
| `scope` | Local install, with capture on by default. It runs a background worker and needs a model for the notes, by default through Claude. Some agents get search only. Cloud sync is optional. |
| `source` | [Session-start selection](https://github.com/thedotmack/claude-mem/blob/main/src/services/context/ObservationCompiler.ts) · [Default settings](https://github.com/thedotmack/claude-mem/blob/main/src/shared/SettingsDefaultsManager.ts) · [Delete endpoints](https://github.com/thedotmack/claude-mem/blob/main/src/services/worker/http/routes/DataRoutes.ts) · [Search architecture](https://github.com/thedotmack/claude-mem/blob/main/docs/public/architecture/search-architecture.mdx) |
| `version` | v18.0.1 (2026-12-28); main branch read on 2026-12-28 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`: Read the code for session-start selection, defaults and local deletion. Capture steps and search ranking come from the README and docs. The hosted service was not checked. Nothing was run. |
| `what_may_be_stored` | Observations with type, title, text, facts and files, plus session summaries, prompts and tool records, in local SQLite. Automatic capture leaves out text inside private tags; explicit saves keep it. |
| `what_may_enter_active_context` | At session start, a compact index of up to 50 recent observations and the last summary. Full records arrive when the agent asks. Adding matches to every prompt is off by default. |
| `how_a_record_is_selected` | Session start takes the newest observations for the current project and agent, filtered by type and concept. Search combines keyword and meaning-based ranking, both held in SQLite. |
| `can_be_superseded_or_removed` | Yes, single observations, summaries, prompts and sessions can be deleted through the local API. An outdated decision is not erased: search can rank the newer version first and keep both. |
| `recheck_condition` | A new major version, or a change to the default of 50 observations, per-prompt injection, or the delete endpoints. |

## CodeGraph

Profile: [CodeGraph](../agents/codegraph.md)

| Field | Value |
| --- | --- |
| `claim` | It remembers a codebase, not conversations. It keeps a local SQLite graph of symbols, calls and files that any later session can query. |
| `score` | ●: The index stays on disk, is reused by every later session, and is reconciled with the working tree on reconnect. That is the whole product. It holds no decisions, preferences or chat history. |
| `scope` | Open-source CLI and MCP server, per project, after codegraph init. No key, cloud service or separate database. The index is ignored by git, so each machine has its own. |
| `source` | [README: how the index stays current](https://github.com/colbymchenry/codegraph/blob/main/README.md) · [SQLite schema](https://github.com/colbymchenry/codegraph/blob/main/src/db/schema.sql) · [MCP server instructions](https://github.com/colbymchenry/codegraph/blob/main/src/mcp/server-instructions.ts) · [Index queries and deletes](https://github.com/colbymchenry/codegraph/blob/main/src/db/queries.ts) |
| `version` | v1.6.7 (2026-11-30); main branch read on 2026-12-28 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`: Read the schema, the delete statements, index folder removal, server instructions and tool definitions in code. The watcher and reconnect catch-up come from the README. Ranking code was not traced in full. Nothing was run. |
| `what_may_be_stored` | Symbols with file path, line range, signature and docstring, the relationships between them, and a hash per file. No table holds conversations, decisions or user notes. |
| `what_may_enter_active_context` | A codegraph_explore call returns source of matching symbols, call paths and a summary of what depends on them. An optional prompt hook can add this before the model picks its first tool. |
| `how_a_record_is_selected` | The agent sends a question or symbol and file names. Matching is on names and indexed words, not on meaning, and output is capped by file count and characters. |
| `can_be_superseded_or_removed` | Yes. When a file changes or disappears, its rows are replaced or deleted. codegraph uninit removes the whole index. Single facts are not edited by hand. |
| `recheck_condition` | A release adds stored notes or session history, or changes the default single tool or the automatic sync. |

## CowAgent

Profile: [CowAgent](../agents/cowagent.md)

| Field | Value |
| --- | --- |
| `claim` | Conversations are summarized into daily Markdown files, and a nightly job merges them into MEMORY.md, which is loaded into new sessions. The agent can also search older notes. |
| `score` | ●: The README's opening description names long-term memory, a knowledge base and self-evolution. The code backs it: automatic daily summaries, nightly merging on by default, and combined keyword and vector search over older notes. |
| `scope` | Self-hosted CowAgent in agent mode with default settings. Files and a SQLite index are local. Keyword search works alone; vector search needs an embedding provider. The nightly merge needs a working model. |
| `source` | [summarizer.py (daily notes, Deep Dream)](https://github.com/zhayujie/CowAgent/blob/master/agent/memory/summarizer.py) · [manager.py (search and ranking)](https://github.com/zhayujie/CowAgent/blob/master/agent/memory/manager.py) · [workspace.py (what is loaded)](https://github.com/zhayujie/CowAgent/blob/master/agent/prompt/workspace.py) · [Long-term Memory docs](https://github.com/zhayujie/CowAgent/blob/master/docs/memory/index.mdx) |
| `version` | 2.3.1, 2026-12-16; read on 2026-12-28 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`: Read the summary, nightly merge, search, prompt-loading and config code and the memory docs on master. Not run. Version history and undo were read only in the docs. Summary quality was not checked. |
| `what_may_be_stored` | Daily event summaries, preferences, decisions and facts in MEMORY.md, dream diaries, self-evolution records and knowledge pages. The prompt tells the agent never to write keys or tokens; no code filter was checked. |
| `what_may_enter_active_context` | MEMORY.md is loaded into the system prompt, cut to its last 200 lines or 25,000 bytes. Daily notes and knowledge pages enter only as search snippets or when the agent reads them. |
| `how_a_record_is_selected` | The agent calls memory_search. It merges keyword and vector rankings, lowers older daily notes with a 30-day half-life and returns up to 10 results. Without an embedding provider it uses keywords only. |
| `can_be_superseded_or_removed` | Yes. The nightly job rewrites MEMORY.md, and its prompt says newer information replaces conflicting entries. The agent or user can edit the files. The docs describe version history with undo, on by default, so older text can remain there. |
| `recheck_condition` | Recheck when a release changes the Deep Dream default, the MEMORY.md load limit or the search ranking. |

## DeerFlow

Profile: [DeerFlow](../agents/deer-flow.md)

| Field | Value |
| --- | --- |
| `claim` | After chat turns, a model extracts lasting facts about the user and updates short summaries. Later conversations get these in the system prompt, within a token budget. |
| `score` | ●: The README's opening line names memory as one of three things DeerFlow orchestrates. It is on by default, with write checks, review of old facts and per-fact edit and delete. Weaker point: default selection ranks by confidence, not by the current question. |
| `scope` | Self-hosted 2.x with the default DeerMem backend in middleware mode. No extra database or memory service is needed; extraction uses your configured model. Mem0, Honcho and OpenViking are optional backends and behave differently. |
| `source` | [updater.py (write, correct, delete)](https://github.com/bytedance/deer-flow/blob/main/backend/packages/harness/deerflow/agents/memory/backends/deermem/deermem/core/updater.py) · [prompt.py (selection for the prompt)](https://github.com/bytedance/deer-flow/blob/main/backend/packages/harness/deerflow/agents/memory/backends/deermem/deermem/core/prompt.py) · [DeerMem config defaults](https://github.com/bytedance/deer-flow/blob/main/backend/packages/harness/deerflow/agents/memory/backends/deermem/deermem/config.py) · [Long-Term Memory guide](https://github.com/bytedance/deer-flow/blob/main/docs/guide/memory.md) |
| `version` | v2.2.0, 2026-11-04; read on 2026-12-28 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`: Read the update, removal, deletion and prompt-formatting code, the config defaults and the guide on main, which may be newer than v2.2.0. Not run. Extraction quality and the optional backends were not checked. |
| `what_may_be_stored` | Durable, descriptive facts about the user (at most 100 by default) and summaries of work, personal context, focus, thinking style and history. Task-only facts are rejected. Project conversations can keep separate project facts. |
| `what_may_enter_active_context` | The user summaries plus the selected agent's facts, about 2,000 tokens by default. In the opt-in tool mode only summaries are injected, and the model fetches facts with memory_search. |
| `how_a_record_is_selected` | Facts are sorted by confidence and added until the token budget is full. Corrections are picked first from their own 500-token allowance. Ranking by the current question exists but is off by default. |
| `can_be_superseded_or_removed` | Yes. A new fact can replace a contradicted one, facts past their review window (90 days by default) can be removed by a model review, and low-confidence facts drop at the cap. Users can edit, delete or clear. |
| `recheck_condition` | Recheck when a release changes the default memory backend or mode, or turns retrieval_relevance_enabled on by default. |

## GenericAgent

Profile: [GenericAgent](../agents/generic-agent.md)

| Field | Value |
| --- | --- |
| `claim` | It writes useful facts, procedures and scripts to local files. A short index of them is loaded into every new session, and the agent opens the full files when needed. |
| `score` | ●: Saved procedures are how the project says it improves over time, and the index is always loaded. The limits are that the model decides what to save, and there is no built-in search by meaning. |
| `scope` | A self-hosted install with its default files; no extra service or database. Archiving of old sessions runs only when the scheduler is running. The user's own model writes the memory. |
| `source` | [Memory loading and update tool (code)](https://github.com/lsdefine/GenericAgent/blob/main/ga.py) · [Memory rules the agent follows](https://github.com/lsdefine/GenericAgent/blob/main/memory/memory_management_sop.md) · [Session archive (code)](https://github.com/lsdefine/GenericAgent/blob/main/memory/L4_raw_sessions/compress_session.py) · [README: layered memory](https://github.com/lsdefine/GenericAgent/blob/main/README.md) |
| `version` | v0.3.0, released 2026-12-25; read on 2026-12-28 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`: Read the code that loads the index, patches files and archives sessions. What gets saved, chosen or deleted is mostly set by written instructions to the model, not enforced by code. Whether models follow them was not tested. |
| `what_may_be_stored` | Confirmed environment facts, user preferences, procedures and reusable scripts. The rules tell the model to skip guesses, temporary values and easy-to-find details. The scheduler can also archive compressed past sessions. |
| `what_may_enter_active_context` | Up to 5,000 characters of the index file in the system prompt, repeated at some later turns. Fact files, procedures and archived sessions enter only when the agent opens them. |
| `how_a_record_is_selected` | The model reads the index, picks a file by name and opens it. The memory code read has no automatic ranking or search by meaning. |
| `can_be_superseded_or_removed` | Yes. The agent edits files by replacing an exact text passage, and the rules tell it to merge or delete outdated entries without keeping a copy. The user can edit the files directly. No automatic expiry was found. |
| `recheck_condition` | Recheck if the index limit (L1_LIMIT) or the start_long_term_update tool changes, or if the project adds automatic saving or a search index. |

## Graft

Profile: [Graft](../agents/graft.md)

| Field | Value |
| --- | --- |
| `claim` | It remembers a codebase through a code map that sessions reuse. Under the trail name it also keeps short written learnings: what was decided, ruled out and to watch for. |
| `score` | ●: Both the map and the learnings persist, and hooks bring matching learnings into later sessions. The repository description opens with "One shared memory for every coding agent on your team". The README now leads with a decision inbox, so this is a close call. |
| `scope` | Learnings need the trail command (@trailhq/trail-code) and trail init. The older graft command mainly gives the code map. Hooks are fullest in Claude Code. No key is needed for the basic map. |
| `source` | [Learning format and storage](https://github.com/trailhq/Trail-Code/blob/main/src/notes/notes.ts) · [How learnings are matched](https://github.com/trailhq/Trail-Code/blob/main/src/notes/find-notes.ts) · [Prompt hook](https://github.com/trailhq/Trail-Code/blob/main/src/claude/prompt-hook.ts) · [Which learnings still count](https://github.com/trailhq/Trail-Code/blob/main/src/notes/learning-fields.ts) |
| `version` | No GitHub releases. npm @trailhq/trail-code and @nanonets/graft 0.32.0 (2026-12-24); main is at 0.33.0; read on 2026-12-28 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`: Read the code for saving, matching, replacing and forgetting learnings, the session and prompt hooks, and map refresh. Team workspace sync was not checked. The published 0.32.0 package was not compared with main. |
| `what_may_be_stored` | Code structure as markdown cards and a graph file. Learnings as markdown with title, author, date, files touched and text, in .trail/learnings/ or, for personal ones, in the home folder. Transcripts are not saved as learnings. |
| `what_may_enter_active_context` | Session start gives an overview and standing learnings. Each prompt can bring in matching learnings and code pointers. Opening a file can bring in learnings about it. |
| `how_a_record_is_selected` | A learning is scored on words shared with the prompt and files shared with the code results. It must pass a minimum score, and the best two are kept per lookup by default. |
| `can_be_superseded_or_removed` | Yes. A new learning can replace an old one, and trail forget marks one retired; the old files stay on disk. Map cards are rebuilt, and cards for deleted source files are removed. |
| `recheck_condition` | The README or package drops the code map or learnings, or a release after 0.33.0 changes the trail note or trail forget commands. |

## Graphify

Profile: [Graphify](../agents/graphify.md)

| Field | Value |
| --- | --- |
| `claim` | It remembers a codebase and its documents as a saved graph that later sessions query. An optional layer also saves past questions, answers and whether they helped. |
| `score` | ●: The graph file persists, can be shared, and is reused across sessions, which the README names as a purpose. The optional saved answers add some memory of past work. |
| `scope` | Open-source local package. Code needs no model or key; documents and images need a model. The graph is refreshed by command, watch mode or git hook. Saved answers are optional. |
| `source` | [Work memory code](https://github.com/Graphify-Labs/graphify/blob/v8/graphify/reflect.py) · [Saving a result](https://github.com/Graphify-Labs/graphify/blob/v8/graphify/ingest.py) · [Graph query code](https://github.com/Graphify-Labs/graphify/blob/v8/graphify/serve.py) · [Docs: record useful findings](https://docs.graphify.com/guides/work-memory) |
| `version` | v0.9.137 (2026-12-28); v8 branch read on 2026-12-28 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`: Read the code for saving results, building lessons, query output and removing deleted sources, plus the Claude skill instructions. Scoring was only partly traced. Graphify Cloud was not checked. Nothing was run. |
| `what_may_be_stored` | Nodes and links from code and documents in graphify-out/graph.json. Saved results keep the question, answer, cited nodes, outcome and any correction as markdown files. |
| `what_may_enter_active_context` | Query results reach the agent when it runs a query. Hooks add only a reminder that the graph exists. The skill tells the agent to read the lessons file before graph work. |
| `how_a_record_is_selected` | Query words are scored against nodes, then links are followed outward within a token budget. Lessons are weighted by outcome and age, and a source needs two useful results to be preferred. |
| `can_be_superseded_or_removed` | Yes. Rebuilds overwrite the graph and drop deleted files. Newer outcomes outweigh older ones. Uninstall with --purge deletes the output folder. No command to delete one saved answer was found in the files read. |
| `recheck_condition` | Version 1.0, or a release that loads the lessons file automatically or changes how saved results are scored. |

## Hermes Agent

Profile: [Hermes Agent](../agents/hermes-agent.md)

| Field | Value |
| --- | --- |
| `claim` | It keeps two small text files, one of agent notes and one about the user, and loads them into each new session. Past conversations are also stored and can be searched. |
| `score` | ●: Memory is on by default, enters every new session, and is backed by search over full past conversations. The README opens with it. The limits are a small fixed size and reliance on the model to save. |
| `scope` | Built-in memory on a self-hosted install, on by default, with no extra service or database. It is separate for each agent profile. External memory providers are optional plugins and were not assessed. |
| `source` | [Memory file store (code)](https://github.com/NousResearch/hermes-agent/blob/main/tools/memory_tool_store.py) · [Session search tool (code)](https://github.com/NousResearch/hermes-agent/blob/main/tools/session_search_tool.py) · [Default settings (code)](https://github.com/NousResearch/hermes-agent/blob/main/hermes_cli/config_defaults.py) · [Persistent memory guide](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/memory.md) |
| `version` | v1.1.2, released 2026-12-28; read on 2026-12-28 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`: Read the file store, the memory tool text, the default settings, the header of the session search tool, and the guide. The background review schedule comes from the guide and settings, not its code. Nothing was run. |
| `what_may_be_stored` | Short notes about the user, the environment and conventions: by default 2,200 characters of notes and 1,375 about the user. Entries that match threat patterns are refused. Conversations are stored separately in a local SQLite database. |
| `what_may_enter_active_context` | All entries in both files, as a snapshot taken at session start. Later changes made elsewhere arrive as a short note with the next message. Past conversation text enters only when the agent searches for it. |
| `how_a_record_is_selected` | The two files are not ranked: every entry is loaded. Past conversations are found by full-text search, and scheduled-job sessions rank below the user's own. |
| `can_be_superseded_or_removed` | Yes. The agent can patch or remove an entry, and the user can edit the files or use the journey command. When a file is full, additions fail until space is freed. Sessions can be deleted; automatic pruning is off by default. |
| `recheck_condition` | Recheck if the default character limits, memory_enabled, or the session-start snapshot change, or if an external provider becomes the default. |

## Mastra

Profile: [Mastra](../agents/mastra.md)

| Field | Value |
| --- | --- |
| `claim` | Saves conversations and can also keep a user profile, search past messages by meaning, or compress long threads into dated notes. These are ready-made options for agents built with Mastra. |
| `score` | ●: The README names conversation history and memory under context management, one of its main features. It ships several complete methods, including the writing, recall and prompt steps, so a developer mostly configures them. By default only recent messages from the same thread are used; the rest must be turned on. |
| `scope` | Agents given a Memory object from @mastra/memory, plus a storage database. Default: last 10 messages. Working memory, semantic recall and observational memory are off by default; semantic recall also needs a vector store and an embedding model. |
| `source` | [Docs: Memory overview](https://mastra.ai/docs/memory/overview) · [Docs: Observational memory](https://mastra.ai/docs/memory/observational-memory) · [Memory package source](https://github.com/mastra-ai/mastra/blob/main/packages/memory/src/index.ts) · [Default options in core](https://github.com/mastra-ai/mastra/blob/main/packages/core/src/memory/memory.ts) |
| `version` | @mastra/core 1.91.0, 2026-12-18 (@mastra/memory 1.45.0, 2026-12-17); read on 2026-12-28 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`: Read the default options and the recall, working memory and delete code on main. Working memory rules, semantic recall and observational memory were read mainly in the docs. Nothing was run; compression quality and each database adapter were not confirmed. |
| `what_may_be_stored` | User messages, agent replies and tool results by thread and user. If enabled: a profile of the user or task, message embeddings, and dated observations and reflections written by background model calls. |
| `what_may_enter_active_context` | By default the last 10 messages of the thread. If enabled: the profile and matching older messages. Observational memory replaces older raw messages with its notes. |
| `how_a_record_is_selected` | History is chosen by recency within a thread. Semantic recall ranks by similarity, by default across all threads of the same user. Working memory is loaded whole. Observations stay with their thread by default. |
| `can_be_superseded_or_removed` | Messages and threads can be deleted by API, and working memory is rewritten or merged. Deleting a thread also clears its observations; the single-message delete code shows no matching step, so derived notes may remain. |
| `recheck_condition` | A change to memoryDefaultOptions in @mastra/core, for example observational memory becoming the default, or a new major version. |

## Letta (MemGPT)

Profile: [Letta (MemGPT)](../agents/memgpt.md)

| Field | Value |
| --- | --- |
| `claim` | Gives each agent its own memory: Markdown files under version control that the agent edits itself, plus a searchable history of its conversations. The same memory is shared by all conversations with that agent. |
| `score` | ●: Memory is the product's main purpose. Core files load into every new system prompt, the agent can rewrite them, and a background process can update them from past conversations. |
| `scope` | This record is about Letta Code (letta-ai/letta-code), the current product. The letta-ai/letta repository now only points there; its old server is retired. Works locally without an account, or through Letta Cloud, which is the default. |
| `source` | [Docs: MemFS](https://docs.letta.com/concepts/memfs) · [Docs: Memory and dreaming](https://docs.letta.com/configuration/memory) · [How memory enters the system prompt](https://github.com/letta-ai/letta-code/blob/main/src/backend/local/system-prompt-compilation.ts) · [letta-ai/letta README on the move](https://github.com/letta-ai/letta/blob/main/README.md) |
| `version` | letta-code v0.34.127, 2026-12-28; read on 2026-12-28 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`: Read the local prompt compilation, memory format, reflection trigger code and memory prompts, plus the docs. Nothing was run. Letta Cloud's server code is not in this repository, and deletion of conversations was not confirmed. |
| `what_may_be_stored` | Agent identity, user preferences, project facts, working rules, reference files and skills, all as files. Message history is saved automatically. The prompt tells the agent not to store secrets, but this is an instruction, not a guarantee. |
| `what_may_enter_active_context` | All Markdown files at the memory root, capped at 65,536 characters by default, plus a list of folders holding other files. Recent messages and a summary of older ones are also included. |
| `how_a_record_is_selected` | Root files are always loaded. The agent opens other files by following index files or using file search; there is no built-in search by meaning for them. Past messages are searched separately, by text only on local agents. |
| `can_be_superseded_or_removed` | Yes. The agent, the background reflection process or the user can edit or delete files; changes apply to later prompts once committed. Git keeps the old text. The agent cannot change its message history. |
| `recheck_condition` | A change to the memory folder format or to the default reflection trigger in letta-code, or new code returning to letta-ai/letta. |

## Mercury Agent

Profile: [Mercury Agent](../agents/mercury-agent.md)

| Field | Value |
| --- | --- |
| `claim` | It keeps statements about its owner, called beliefs, in a local SQLite file, with evidence and a confidence that can fade. Relevant ones are added to each message. Saved chats can be searched separately. |
| `score` | ●: It is on by default, learns after each turn, recalls before each message, and tracks replaced or contradicted statements. The README lists it among the main reasons to use the product. |
| `scope` | The self-hosted service with Second Brain on, which is the default. Learning uses a model call. Search by meaning needs a provider with embeddings or a local Ollama; otherwise it uses keywords only. |
| `source` | [Belief store (code)](https://github.com/cosmicstack-labs/mercury-agent/blob/main/src/memory/beliefs.ts) · [Learning rules (code)](https://github.com/cosmicstack-labs/mercury-agent/blob/main/src/learning/extract.ts) · [Recall and clearing (code)](https://github.com/cosmicstack-labs/mercury-agent/blob/main/src/memory/user-memory.ts) · [Second Brain reference](https://github.com/cosmicstack-labs/mercury-agent/blob/main/website/docs/reference/second-brain.mdx) |
| `version` | v1.5.7, released 2026-12-24; read on 2026-12-28 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`: Read the belief store, recall, learning prompt and the setting that turns it on. The hourly review schedule and chat search limits come from the reference page. Learning quality was not tested. |
| `what_may_be_stored` | Facts, preferences, working habits, goals, projects and relationships drawn from the owner's words, plus some events. The rules tell the model to skip passwords and keys, and code drops statements that look like secrets. |
| `what_may_enter_active_context` | A short brief about the owner in every prompt, plus 2 to 8 beliefs relevant to the message. The number falls as the daily token budget is used. Older chats enter only through a search tool. |
| `how_a_record_is_selected` | Keyword matches are merged with the closest matches by meaning when embeddings are available. Statements seen in two sessions or confirmed come first, then weaker ones. Low-confidence statements are left out. |
| `can_be_superseded_or_removed` | Yes. A correction replaces the old belief and links to the new one. Forgetting one hides it but keeps the row in the database. Clearing all memory deletes the belief rows. Original chats must be deleted separately. |
| `recheck_condition` | Recheck if forgetting starts to delete the row, if Second Brain stops being on by default, or if memory storage moves off the local SQLite file. |

## Nod

Profile: [Nod](../agents/nod.md)

| Field | Value |
| --- | --- |
| `claim` | Nod keeps short notes about its owner, taken from the owner's own messages, and uses them in later chats. It also saves reusable steps for tasks it has done. |
| `score` | ●: The README gives memory its own section. The code backs it: saving is on by default, notes carry their source messages, an hourly job maintains them, and each note can be corrected, archived or forgotten. |
| `scope` | Self-hosted or desktop Nod, one owner per server, with saving on by default. Notes sit in Nod's own database. Writing notes needs a connected model; ranking them for a request does not. |
| `source` | [memory.ts (store, edit, forget)](https://github.com/n8n-io/nod/blob/main/src/server/memory.ts) · [memory-ops.ts (write checks, replacing)](https://github.com/n8n-io/nod/blob/main/src/server/memory-ops.ts) · [memory-recall.ts (ranking)](https://github.com/n8n-io/nod/blob/main/src/server/memory-recall.ts) · [How memory works](https://nod.n8n.io/docs/how-it-works/memory/) |
| `version` | nod-v0.11.4, 2026-12-24; read on 2026-12-28 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`: Read the note store, write checks, hourly learning, ranking limits and docs on main. Not run. The README's memory test scores were not checked. Learned skills were read only in the docs. |
| `what_may_be_stored` | Notes on the owner, preferences, people, routines and lessons, up to 4,000 characters each and 256 KiB in total, plus learned task steps and a writing-style note from sent Gmail. Detected secrets are refused; sensitive topics need opt-in or a request. |
| `what_may_enter_active_context` | Every active note is listed in the prompt, with uncertain ones marked. A request can also bring matching notes and earlier messages from the current conversation. Archived notes and reset conversations are left out. |
| `how_a_record_is_selected` | All active notes are included. For each request, code without a model ranks up to 12 notes and 30 messages by matching words, names and dates, or up to 100 of each for totals and comparisons. |
| `can_be_superseded_or_removed` | Yes. A correction archives the old note and links it to the new one. The owner can edit, archive, restore or forget notes; forgetting also deletes archived versions. At the size limit, the oldest archived notes are dropped. |
| `recheck_condition` | Recheck when a release changes the 256 KiB limit, stops listing every note in the prompt, or adds shared team memory. |

## QwenPaw

Profile: [QwenPaw](../agents/qwenpaw.md)

| Field | Value |
| --- | --- |
| `claim` | Useful parts of conversations are saved as Markdown notes, and a daily job merges them into a longer-term knowledge base. The agent can search both, and can also look up past conversation text. |
| `score` | ●: The README lists 'Never forgets' as a main feature. Note taking, daily merging, note search and past-conversation lookup are all on by default. Weaker point: recall normally depends on the agent choosing to search. |
| `scope` | Self-hosted QwenPaw with the default ReMeLight backend, which runs in the same process. No extra database or key beyond your model. Vector search and automatic search before each request are off by default. Memory is per agent. |
| `source` | [ReMeLight memory manager](https://github.com/agentscope-ai/QwenPaw/blob/main/src/qwenpaw/agents/memory/reme_light_memory_manager.py) · [config.py (defaults)](https://github.com/agentscope-ai/QwenPaw/blob/main/src/qwenpaw/config/config.py) · [ReMe merge step (tag v0.4.2.0, the version QwenPaw pins)](https://github.com/agentscope-ai/ReMe/blob/v0.4.2.0/reme/steps/evolve/dream/integrate.yaml) · [Long-Term Memory docs](https://github.com/agentscope-ai/QwenPaw/blob/main/website/public/docs/memory.en.md) |
| `version` | v2.3.1.post1, 2026-12-25; read on 2026-12-28 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`: Read QwenPaw's memory manager, defaults, prompts and history purge code on main, and the note and merge instructions in the pinned ReMe 0.4.2.0. Not run. ReMe's search ranking was read from QwenPaw's config and docs, not from ReMe's code. |
| `what_may_be_stored` | Session notes with facts, decisions, progress and procedures, merged notes in digest/, and a hand-edited MEMORY.md. Source conversations are saved too, and full turn history is kept for 30 days by default. |
| `what_may_enter_active_context` | The system prompt gets instructions on using memory, not the notes themselves. MEMORY.md, note excerpts and past turns enter when the agent reads or searches them. Optional automatic search adds up to 2 results by default. |
| `how_a_record_is_selected` | The agent calls memory_search, which ranks note passages by keywords, plus meaning if an embedding model is set, and returns 5 by default. MEMORY.md is outside this search. Past turns are searched with recall_history. |
| `can_be_superseded_or_removed` | Yes. The daily merge can correct a note or mark it as contradicted, but it is told to add rather than remove. Users can edit the Markdown files. Turn history is purged after 30 days by default. Not established: a dedicated forget command. |
| `recheck_condition` | Recheck when automatic memory search becomes on by default, the default backend changes, or QwenPaw moves to a newer ReMe version. |

## Agent Zero

Profile: [Agent Zero](../agents/agent-zero.md)

| Field | Value |
| --- | --- |
| `claim` | After a conversation turn, it saves lasting facts and working solutions to a local vector index. It searches that index during later chats and adds close matches to the prompt. |
| `score` | ◐ (was ●): Saving and recall are automatic and on by default, with a dashboard for corrections. But the README now leads with a full Linux computer and mentions memory mainly as part of projects. The memory guide says it needs human care. |
| `scope` | The built-in memory plugin of a self-hosted install, on by default, with a local FAISS index. It needs a utility model and an embedding model. Projects have separate memory by default. Plugins from the hub were not assessed. |
| `source` | [Automatic recall (code)](https://github.com/agent0ai/agent-zero/blob/main/plugins/_memory/extensions/python/message_loop_prompts_after/_50_recall_memories.py) · [Merging and replacing memories (code)](https://github.com/agent0ai/agent-zero/blob/main/plugins/_memory/helpers/memory_consolidation.py) · [Memory store (code)](https://github.com/agent0ai/agent-zero/blob/main/plugins/_memory/helpers/memory.py) · [Default settings](https://github.com/agent0ai/agent-zero/blob/main/plugins/_memory/default_config.yaml) |
| `version` | v2.16, released 2026-11-17; read on 2026-12-28 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`: Read recall, saving, the tool, default settings and the index code; the merging code was read in part. The default embedding model was not established, and recall quality was not tested. Main may be newer than v2.16. |
| `what_may_be_stored` | Lasting user preferences, project facts and constraints, plus problems with their solutions, picked by a utility model. The agent can also save any text with its memory tool, and knowledge files are imported. |
| `what_may_enter_active_context` | By default up to five memories and three solutions, added to the prompt with a warning that they may not be relevant. The agent can also load more with its tool. |
| `how_a_record_is_selected` | The current message and recent history are compared with stored text by similarity, with a 0.7 threshold. This runs on the first step and every third step after it. An extra model check is available but off. |
| `can_be_superseded_or_removed` | Yes. When a new memory is similar to old ones, a model decides to merge, replace, update, keep both or skip. The agent can delete by id or by query, and the user can edit or delete entries in the dashboard. |
| `recheck_condition` | Recheck if memory_recall_enabled or memory_memorize_enabled changes default, if the built-in memory plugin is replaced, or if the README again presents memory as a main feature. |

## LangGraph

Profile: [LangGraph](../agents/langgraph.md)

| Field | Value |
| --- | --- |
| `claim` | Provides two building blocks: checkpointers save the state of one conversation thread, and stores keep data across threads. The developer decides what to save long term and when to use it. |
| `score` | ◐ (was ●): Thread state is saved and restored reliably once configured. Long-term memory is a storage interface: the developer writes the code that extracts, updates, recalls and adds facts to the prompt. Neither part is attached by default. The README does name memory as a core benefit, so it meets one of the two conditions. |
| `scope` | Python library langgraph. Needs a checkpointer and a store passed at compile time; the in-memory versions lose data on restart. LangChain's Agent Server sets up persistence itself. LangGraph.js was not checked. |
| `source` | [Docs: Persistence](https://docs.langchain.com/oss/python/langgraph/persistence) · [Docs: Stores](https://docs.langchain.com/oss/python/langgraph/stores) · [Store interface](https://github.com/langchain-ai/langgraph/blob/main/libs/checkpoint/langgraph/store/base/__init__.py) · [Postgres store](https://github.com/langchain-ai/langgraph/blob/main/libs/checkpoint-postgres/langgraph/store/postgres/base.py) |
| `version` | 1.3.6, 2026-12-22; read on 2026-12-28 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`: Read the store interface, in-memory and Postgres stores, in-memory checkpointer and compile signature, plus the docs. Nothing was run. The Postgres and SQLite checkpointers, third-party stores and Agent Server were not read in code. |
| `what_may_be_stored` | Checkpointer: the graph's state for a thread, including messages if they are in the state. Store: any dictionary the developer writes under a namespace and key, such as a user's preferences. |
| `what_may_enter_active_context` | A run on the same thread starts from its saved state; the developer's node decides which messages reach the model. Store items reach the model only if the developer's code fetches them and adds them. |
| `how_a_record_is_selected` | Checkpoints: by thread id, latest first, or a given checkpoint id. Store: by exact key, or by namespace with optional filters and a limit of 10 by default. Search by meaning needs an embedding setup. |
| `can_be_superseded_or_removed` | Store: writing the same key replaces the value, delete removes it, and the Postgres store supports expiry times. Checkpoints: a whole thread can be deleted. No automatic handling of contradicting facts was found. |
| `recheck_condition` | A LangGraph release that adds built-in extraction or automatic recall of long-term memories, or a 2.0 release. |

## MiMoCode

Profile: [MiMoCode](../agents/mimocode.md)

| Field | Value |
| --- | --- |
| `claim` | Keeps project facts, global preferences and session checkpoints as local Markdown files, with a full-text search index. The agent can search them in later sessions, and they are loaded when a long session's context is rebuilt. |
| `score` | ◐ (was ●): The design is thorough, but the main branch made memory opt-in on 2026-12-26. Even when it is on, a new session gets file paths and search instructions, not the stored facts. The latest release still has it on by default. |
| `scope` | MiMo Code CLI, local files and SQLite, no extra service. Main branch: off unless MIMOCODE_ENABLE_MEMORY=1. Release v0.1.18 predates that switch and has memory on by default. |
| `source` | [Memory switches in flag.ts](https://github.com/XiaomiMiMo/MiMo-Code/blob/main/packages/cli/src/flag/flag.ts) · [Memory search service](https://github.com/XiaomiMiMo/MiMo-Code/blob/main/packages/cli/src/memory/service.ts) · [Checkpoint writer and context rebuild](https://github.com/XiaomiMiMo/MiMo-Code/blob/main/packages/cli/src/session/checkpoint.ts) · [README, Persistent Memory](https://github.com/XiaomiMiMo/MiMo-Code/blob/main/README.md) |
| `version` | v0.1.18, 2026-11-27; read on 2026-12-28 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`: Read the flag, search, index, checkpoint, system prompt and dream code on main, plus the switches in v0.1.18. Nothing was run. How well the model follows the writing prompts, and what happens to files when a session is deleted, were not confirmed. |
| `what_may_be_stored` | Project context, user rules, architecture decisions and durable facts in MEMORY.md; global preferences; session checkpoints, notes and task progress. The checkpoint prompt also asks for exact values to be copied, including API tokens and keys. |
| `what_may_enter_active_context` | At a context rebuild: checkpoint, project memory, notes, global memory and recent user messages, each under a token limit. Otherwise only search snippets and files the agent chooses to read. |
| `how_a_record_is_selected` | Search matches any query word and ranks with BM25, returning 10 results by default and dropping weak matches. Filters cover scope and type. There is no embedding search in this code. A rebuild loads fixed files, not search results. |
| `can_be_superseded_or_removed` | Yes, by editing or deleting the Markdown files; the index then updates or drops the entry. The /dream command asks a model to merge duplicates and remove outdated entries. The memory tool itself only searches. |
| `recheck_condition` | The first release after v0.1.18, to see whether memory ships off by default, or any change to MIMOCODE_ENABLE_MEMORY in flag.ts. |

## nanobot

Profile: [nanobot](../agents/nanobot.md)

| Field | Value |
| --- | --- |
| `claim` | Older chat turns are summarized to a file. A scheduled job called Dream then edits long-term Markdown files, and the core ones load into every conversation. |
| `score` | ◐ (was ●): Memory is real and on by default, but it is not the headline: the current README leads with a fast self-hosted workspace and mentions memory only as a docs link. Older notes have no ranked retrieval; the agent opens or text-searches files. |
| `scope` | Self-hosted nanobot with default settings. Dream is on and runs every 2 hours, only while the gateway runs, using your model. No extra database is needed. All topics and projects in one instance share the same memory. |
| `source` | [memory.py (store, history, Dream input)](https://github.com/HKUDS/nanobot/blob/main/nanobot/agent/memory.py) · [context.py (what is loaded)](https://github.com/HKUDS/nanobot/blob/main/nanobot/agent/context.py) · [Dream instructions](https://github.com/HKUDS/nanobot/blob/main/nanobot/templates/agent/dream.md) · [Memory docs](https://github.com/HKUDS/nanobot/blob/main/docs/memory.md) |
| `version` | v0.5.1, 2026-12-14; read on 2026-12-28 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`: Read the memory store, Dream runner, prompt builder, config defaults, Dream and memory-skill instructions, and docs on main. Not run. What Dream keeps depends on the model; the rollback command was read only in the docs. |
| `what_may_be_stored` | Summaries of older turns in history.jsonl, and Markdown files for agent rules, user facts, key facts and a topic wiki. Dream may also write skills. The instructions say not to store secrets; no code filter was checked. |
| `what_may_enter_active_context` | SOUL.md, USER.md and MEMORY.md are loaded into the system prompt, plus the current session's summary. Wiki pages and the history file enter only if the agent reads them. |
| `how_a_record_is_selected` | Core files are loaded whole, without ranking. For the rest, the agent follows links from MEMORY.md or the wiki index, or searches history.jsonl by text. No embedding or ranked search was found in the files read. |
| `can_be_superseded_or_removed` | Yes. The agent and Dream are told to replace outdated facts in place, and users can edit the files. Dream changes are kept in Git and can be rolled back, so old text can remain there. History is trimmed after 1,000 entries. |
| `recheck_condition` | Recheck when a release adds ranked or embedding search over the wiki or history, or changes the Dream default. |

## OpenHuman

Profile: [OpenHuman](../agents/openhuman.md)

| Field | Value |
| --- | --- |
| `claim` | It stores conversations, documents and short learnings in CortexDB, a separate memory service. The agent can search them, and recent search results may be added to a turn automatically. |
| `score` | ◐ (was ●): Memory is broad and real, but off without sign-in or a CortexDB key. On main, automatic recall uses results from an earlier lookup that expire after one minute, so a first turn can have none. The README presents built-in memory as a main feature and says it works out of the box. The code does not bear that out, so it meets one of the two conditions. |
| `scope` | Main branch, newer than the last release. Needs either sign-in to the vendor's hosted service or your own CortexDB with a key. Local-only mode needs CortexDB on the same computer. Otherwise memory is off. |
| `source` | [Memory module notes, in the source folder](https://github.com/tinyhumansai/openhuman/blob/main/crates/openhuman-core/src/memory/README.md) · [Automatic recall (code)](https://github.com/tinyhumansai/openhuman/blob/main/crates/openhuman-core/src/memory/lifecycle/prefetch.rs) · [Deletion queue (code)](https://github.com/tinyhumansai/openhuman/blob/main/crates/openhuman-core/src/memory/deletion.rs) · [Privacy page: where memory is stored](https://github.com/tinyhumansai/openhuman/blob/main/docs/gitbooks/en/features/privacy-and-security.md) |
| `version` | v0.64.15, released 2026-10-09 (main has later changes); read on 2026-12-28 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`: Read engine selection, automatic recall, deletion code and part of the TinyMemory library, plus docs. Release v0.64.15 lacks this cached recall file; its notes describe recall before each turn. CortexDB's own ranking and deletion were not read. |
| `what_may_be_stored` | Conversation turns with one-line tool results, documents and synced sources, learnings, and beliefs the service builds from them. The docs say secrets and personal identifiers are removed before sending and tool arguments are never stored. |
| `what_may_enter_active_context` | A memory pack with learnings, documents and earlier conversations, about 1,200 tokens by default, if a completed one is in the cache. The agent can also search with its memory tool. |
| `how_a_record_is_selected` | CortexDB ranks items against the question. The pack is filled in order: learnings, documents, this agent's history, then other agents' conversations. Trimming starts from the last group. |
| `can_be_superseded_or_removed` | Items can be deleted one by one, by source, or all at once; deletions wait in a queue if the service is unreachable. Not established: editing a learning in place. The tool offers only learn and forget, with corrections stored as new learnings. |
| `recheck_condition` | Recheck at the first release after v0.64.15, or if a local memory engine returns, or if automatic recall waits for the current message by default. |

## QM

Profile: [QM](../agents/qm.md)

| Field | Value |
| --- | --- |
| `claim` | Saves facts from conversations into a separate notebook for each person, channel or group, and brings relevant ones back in later conversations. Notebooks live in the deployment's own Postgres database. |
| `score` | ◐ (was ●): Saving and recall are automatic and on by default, kept per person or room and tidied nightly. But the README sells one agent shared by a whole company and names memory only as one of the things each person or room owns. |
| `scope` | Self-hosted QM with its Postgres database and a model key. The built-in notebook is the default. Ranking by meaning needs an embedding model chosen by the organisation; outside memory services are optional. |
| `source` | [Memory module guide](https://github.com/yc-software/qm/blob/main/src/memory/INDEX.md) · [Notebook logic](https://github.com/yc-software/qm/blob/main/src/memory/memory-service.ts) · [Automatic fact capture](https://github.com/yc-software/qm/blob/main/src/memory/strategies/per-turn.ts) · [Recall ranking](https://github.com/yc-software/qm/blob/main/src/memory/semantic-recall.ts) |
| `version` | Core v0.1.20, 2026-11-26 (newest release of any kind: desktop-v0.1.16, 2026-12-17); read on 2026-12-28 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`: Read the capture, notebook, Postgres, recall, policy and tidy code on main, and the module guide for disclosure rules and external providers. Nothing was run. Quality of extracted facts and the external providers were not confirmed. |
| `what_may_be_stored` | Short facts a model extracts from conversations: preferences, projects, decisions, ownership and standing instructions, with source and sensitivity labels. The prompt excludes secrets and trivia. Quiet channel messages can also be captured. Users can ask it to save facts. |
| `what_may_enter_active_context` | Up to 6,000 characters of recalled facts per turn, from notebooks this conversation may read. Facts captured in the same session are left out. The agent can also search or read notebooks with a tool. |
| `how_a_record_is_selected` | With an embedding model set, facts are ranked by similarity to the message and recent dialogue. Without one, or on error, the newest facts come first. The search tool needs every query word to appear. |
| `can_be_superseded_or_removed` | Yes. The agent can edit or delete facts by id, and a nightly job asks a model to merge duplicates and drop outdated facts. Deletion marks the row as deleted; no permanent erase was seen in the notebook code. |
| `recheck_condition` | A core release after v0.1.20, or a change to the default recall or capture mode in src/memory/policy.ts. |

## Understand Anything

Profile: [Understand Anything](../agents/understand-anything.md)

| Field | Value |
| --- | --- |
| `claim` | It remembers a codebase, not conversations. It saves a graph of files, functions and links with written summaries, which people and agents can open in later sessions. |
| `score` | ◐ (was ●): Once built, the graph stays and later sessions can query it, so the second condition is met. The first is not: the README leads with helping people learn a codebase and does not present it as memory. No hook loads the graph into a session. |
| `scope` | Open-source plugin and skills, after running /understand, which uses the host agent model. The MCP server must be built from the repository. Update hooks need the Claude Code or Devin plugin. |
| `source` | [Graph storage](https://github.com/KnowifyLab/Understand-Anything/blob/main/understand-anything-plugin/packages/core/src/persistence/index.ts) · [Context selection](https://github.com/KnowifyLab/Understand-Anything/blob/main/understand-anything-plugin/src/context-builder.ts) · [Session-start check](https://github.com/KnowifyLab/Understand-Anything/blob/main/understand-anything-plugin/hooks/session-start-stale-check.mjs) · [Incremental update](https://github.com/KnowifyLab/Understand-Anything/blob/main/understand-anything-plugin/skills/understand/prepare-incremental.mjs) |
| `version` | v2.10.6 (2026-12-17); main branch read on 2026-12-28 |
| `review_date` | 2026-12-28 |
| `evidence_type` | `source`: Read the code for saving, search, context selection, the session-start hook and pruning, plus the chat skill and MCP README. The quality of generated summaries was not checked. Nothing was run. |
| `what_may_be_stored` | Nodes with name, type, path, line range, summary and tags, plus links, layers and tours, as JSON in the project .ua folder. It does not record conversations. |
| `what_may_enter_active_context` | Matching nodes, linked nodes and source snippets, when a skill or the MCP server is called. At session start the hook adds only an update reminder, and only if automatic updates are on. |
| `how_a_record_is_selected` | Keyword search (BM25+, with fuzzy matching) picks up to 15 nodes. Up to 15 linked nodes are added by link type and weight, within about 3,500 tokens by default. |
| `can_be_superseded_or_removed` | Yes. An update replaces nodes for changed files and drops nodes for deleted ones. The JSON can be edited or deleted by hand. No command to remove a single record was found in the files read. |
| `recheck_condition` | Automatic updates become the default, or a hook starts loading graph content at session start. |
