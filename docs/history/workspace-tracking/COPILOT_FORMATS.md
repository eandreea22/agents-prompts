# Copilot formats for the corporate runtime

> **Archived 2026-12-09.** Pre-restructure project tracking from the local development workspace, superseded by the current repository documentation.
> Paths named below, such as `simple-agents/...`, `copilot-skills-lab/...` and `agents-prompts/`-relative paths, no longer exist, and links outside this folder no longer resolve. The body is kept unchanged as a record.

Reference for the GitHub Copilot customization files that the corporate runtime supports. Written for T-006 and T-007 on 2026-10-05.

- **Target:** VS Code 1.108.2 with GitHub Copilot Chat 0.36.2 ([corporate environment](PLAN.md#corporate-environment)). Copilot Chat 0.36.2 declares `engines.vscode: ^1.108.0` [S13].
- **Labels:** Confirmed, Inference, Unknown (D-005). Each claim carries a source ID from [Sources](#sources).
- **Version drift:** the live docs at code.visualstudio.com were last updated 2026-09-30. They describe features added after 1.108, such as `user-invocable`, `disable-model-invocation`, `agents`, `hooks`, CLAUDE.md support, and Agent Host sessions. This page uses the 1.108 release notes, the docs as of 2026-01 [S6-S9], and the 1.108.2 and 0.36.2 source code [S10-S13] as the authority. Live-docs features that are not in 1.108 are marked "not in 1.108".
- **Scope:** every mechanism below is a corporate-runtime mechanism (Copilot in VS Code), and none needs internet access, MCP, or extra plugins at runtime. The exception is Agent Skills, which depend on a setting and an account policy (see [Agent Skills](#agent-skills)). Claude Code (local) uses none of these files.

## Summary

| Mechanism | Path (per workspace folder root) | Status in 1.108.2 | Enabled by | Label |
|---|---|---|---|---|
| Repository-wide instructions | `.github/copilot-instructions.md` | Supported | `github.copilot.chat.codeGeneration.useInstructionFiles` (default `true`) | Confirmed [S13, S11] |
| Scoped instructions | `.github/instructions/*.instructions.md` | Supported | `chat.instructionsFilesLocations` (default `{".github/instructions": true}`) | Confirmed [S10] |
| Custom agents | `.github/agents/*.agent.md` | Supported (since 1.106) | Always on | Confirmed [S3, S6, S12] |
| Legacy chat modes | `.github/chatmodes/*.chatmode.md` | Still loaded, deprecated | `chat.modeFilesLocations` (deprecated) | Confirmed [S3, S10] |
| Prompt files | `.github/prompts/*.prompt.md` | Supported, not deprecated | `chat.promptFilesLocations` (default `{".github/prompts": true}`) | Confirmed [S7, S10] |
| Agent Skills | `.github/skills/<name>/SKILL.md` | **Experimental, off by default** | `chat.useAgentSkills` (default `false`) and the account's preview-features policy | Confirmed [S4, S11] |
| `AGENTS.md` | Workspace folder root | Supported | `chat.useAgentsMdFile` (default `true`) | Confirmed [S10] |
| Nested `AGENTS.md` | Any subfolder | Experimental | `chat.useNestedAgentsMdFiles` (default `false`) | Confirmed [S10] |
| `CLAUDE.md`, `.claude/rules`, `.claude/agents` | — | Not in 1.108 (added in 1.109) | — | Confirmed [S5]; absent from 1.108.2 source [S10] |

Discovery is per workspace folder: VS Code resolves `.github/...` relative to the root of each folder open in the window, and multi-root workspaces work. **Confirmed** [S12] (`promptFilesLocator.ts` iterates `workspace.folders`). So files in `agents-prompts/.github/` are found only when `agents-prompts` itself, or a copy of its `.github/` folder, is a workspace-folder root (F-018). **Inference**

File type comes from the file name only: `.prompt.md`, `.instructions.md`, `copilot-instructions.md`, `.agent.md`, or `.chatmode.md`. **Confirmed** [S12] (`getPromptFileType`). Files with no extension are not discovered (F-001). In addition, VS Code treats any `.md` file in `.github/agents` as a custom agent. **Confirmed** [S6]

The frontmatter is parsed only when line 1 is exactly `---`. Trailing whitespace and CR are allowed, so CRLF files parse. **Confirmed** [S12] (`promptFileParser.ts:25`). A file that starts with `` `--- `` therefore has no header (F-002).

Most of these settings are `restricted`, so workspace-level values are ignored in an untrusted workspace. `chat.useAgentsMdFile`, `chat.useNestedAgentsMdFiles`, and `chat.useAgentSkills` also cannot be set through configuration defaults. **Confirmed** [S11]. Corporate policy can lock settings; the actual corporate values are **Unknown**.

## `.github/copilot-instructions.md`

| Aspect | Value | Label |
|---|---|---|
| Location | `.github/copilot-instructions.md` at the root of each workspace folder | Confirmed [S8, S12] |
| Behavior | Attached automatically to every chat request in the workspace, in all agents (Ask, Edit, Agent, custom). References from it to other instruction files are followed | Confirmed [S8, S11] (`_addAgentInstructions`) |
| Setting | `github.copilot.chat.codeGeneration.useInstructionFiles`, default `true` in Copilot Chat 0.36.2 | Confirmed [S13] |
| Related | `github.copilot.chat.customInstructionsInSystemMessage` (default `true`) places custom instructions in the system message | Confirmed [S13] |
| Frontmatter | None needed. In 1.108.2 this file is classified as an instructions file, so `applyTo` and the other fields are accepted, but they have no documented effect | Inference [S12] |
| Size guidance | "Keep your instructions short and self-contained. Each instruction should be a single, simple statement." No hard size limit is documented for VS Code | Confirmed (guidance) [S8]; Unknown (limit) |

## `.github/instructions/*.instructions.md`

### Frontmatter (1.108.2)

| Field | Required | Meaning | Label |
|---|---|---|---|
| `applyTo` | No | Comma-separated glob patterns. When a pattern matches a file attached to the chat context, the file is attached automatically | Confirmed [S8, S11] |
| `description` | No | Short description. Shown to the model in the instruction list so that it can decide to read the file | Confirmed [S8, S11] |
| `name` | No | Display name; defaults to the file name | Confirmed [S8, S12] |
| `excludeAgent` | No | Accepted but marked non-recommended in 1.108.2; no 1.108 documentation | Confirmed (accepted) [S12]; Unknown (semantics) |

Any other key produces the validator warning "Attribute '…' is not supported in instructions files". **Confirmed** [S12]

### Glob semantics and application

- Patterns are split on commas, trimmed, and matched case-insensitively against the path of each file attached to the request: open or attached files and `#file` references. **Confirmed** [S11] (`computeAutomaticInstructions.ts:202-236`)
- A pattern that does not start with `/` or `**/` gets a `**/` prefix, so `src/**/*.cbl` acts as `**/src/**/*.cbl`. **Confirmed** [S11]
- `**`, `**/*`, and `*` always apply, even with no files attached. **Confirmed** [S11]
- Without `applyTo`, the file is not attached automatically. **Confirmed** [S8]
- On demand: if the read tool (`readFile`) is enabled, every instructions file is listed to the model with its `description` and `applyTo`, and the model is told to read the relevant ones. **Confirmed** [S11] (`_getInstructionsWithPatternsList`). Whether files with no `applyTo` are included in this list is **Inference** (the code lists all parsed files).
- 1.108 docs: instructions "are used when creating or modifying files and are typically not applied for read operations". **Confirmed** [S8]. For a read-mostly analysis workflow, automatic attachment is therefore not reliable, and the agent or prompt should link the needed instruction files explicitly (F-015). **Inference**
- `applyTo` patterns must match the files that are actually in context. Since D-015 the corporate runtime analyzes raw source directly, with or without an extension (for example extensionless members in dataset-named folders); only documents are converted to Markdown. Patterns that rely only on source extensions therefore miss extensionless members, and converted-name patterns are only a fallback for older workspaces (F-015, F-031). **Inference**
- Extra folders can be added with `chat.instructionsFilesLocations`. The setting is not deprecated in 1.108.2; the live docs deprecate it later. **Confirmed** [S10, S1]

## Custom agents (`.agent.md`)

### Locations

| Scope | Location | Label |
|---|---|---|
| Workspace | `.github/agents/*.agent.md` (any `.md` file in that folder is detected) | Confirmed [S6, S12] |
| User profile | VS Code user data (profile) | Confirmed [S6] |
| Legacy | `.github/chatmodes/*.chatmode.md`, plus folders in `chat.modeFilesLocations` (deprecated; "Chat modes are now called custom agents and are located in `.github/agents`") | Confirmed [S10, S3] |
| Configurable agent folders | `chat.agentFilesLocations` is **not in 1.108** (added in 1.109) | Confirmed [S5]; absent from 1.108.2 source [S10] |
| `.claude/agents` | Not in 1.108 (added in 1.109) | Confirmed [S5] |

### Frontmatter (1.108.2, `target` omitted or `vscode`)

Valid attribute names from the 1.108.2 validator (`allAttributeNames[agent]`) [S12] and the 1.108 docs [S6]:

| Field | Meaning | Label |
|---|---|---|
| `name` | Agent name in the agents dropdown; defaults to the file name | Confirmed [S6] |
| `description` | Placeholder text in the chat input; used to choose subagents | Confirmed [S6, S11] |
| `argument-hint` | Hint text in the chat input | Confirmed [S6] |
| `tools` | List of tool or tool-set names; `<server>/*` for every tool of an MCP server; unavailable tools are ignored | Confirmed [S6] |
| `model` | One model name; defaults to the model picker. Arrays of fallback models are 1.109+ | Confirmed [S6, S5] |
| `handoffs` | List of `{label, agent, prompt, send}` buttons shown after a response | Confirmed [S6] |
| `target` | `vscode` or `github-copilot` | Confirmed [S6, S12] |
| `infer` | Boolean, default `true`: allow use as a subagent. Deprecated after 1.108 in favor of `user-invocable` and `disable-model-invocation` | Confirmed [S6, S1] |
| `advancedOptions` | Accepted but non-recommended; undocumented | Confirmed (accepted) [S12]; Unknown (semantics) |
| `mcp-servers` | Only for `target: github-copilot` | Confirmed [S6, S12] |

With `target: github-copilot`, only `name`, `description`, `tools`, `target`, `mcp-servers`, and `infer` are valid. **Confirmed** [S12]

**Not in 1.108:** `user-invocable`, `disable-model-invocation`, `agents`, and `hooks` (all 1.109 or later). **Confirmed** [S5, S1, S12]. They would trigger "Attribute '…' is not supported in VS Code agent files" in 1.108.2. **Confirmed** [S12]

**Body:** Markdown that is prepended to the user prompt when the agent is selected. It may link other files, such as instructions files, with relative Markdown links and may reference tools as `#tool:<name>`. **Confirmed** [S6]

**Subagents:** custom agents used as subagents are experimental in 1.107 and 1.108 (`chat.customAgentInSubagent.enabled`). **Confirmed** [S3]

## Prompt files (`.prompt.md`)

| Aspect | Value | Label |
|---|---|---|
| Location | `.github/prompts/*.prompt.md`, the user profile, and folders in `chat.promptFilesLocations` | Confirmed [S7, S10] |
| Status | Supported in 1.108. The later deprecation applies only to "Agent Host sessions", which are not in 1.108 | Confirmed [S7, S2] |
| Enable setting | No `chat.promptFiles` toggle exists in the 1.108.2 chat contribution; prompt files are always available | Inference [S10] |
| Invocation | `/` plus the prompt name in chat; **Chat: Run Prompt**; or the play button in the editor title | Confirmed [S7] |
| Suggestions | `chat.promptFilesRecommendations` (map of name to boolean or when-clause) | Confirmed [S12] |

### Frontmatter (1.108.2)

| Field | Meaning | Label |
|---|---|---|
| `name` | Name used after `/`; defaults to the file name | Confirmed [S7] |
| `description` | Short description | Confirmed [S7] |
| `argument-hint` | Hint text in the chat input | Confirmed [S7] |
| `agent` | `ask`, `edit`, `agent`, or a custom agent name. Defaults to the current agent; if `tools` is set and the current agent is `ask` or `edit`, `agent` is used | Confirmed [S7] |
| `mode` | **Deprecated.** Error if used without `agent` ("Please rename it to 'agent'"); warning if both are present | Confirmed [S12] |
| `model` | Model name; defaults to the picker | Confirmed [S7] |
| `tools` | Tool or tool-set names; unavailable tools are ignored | Confirmed [S7] |

**Tool priority:** tools in the prompt file, then the tools of the custom agent referenced by `agent`, then the default tools of the selected agent. **Confirmed** [S7]

**Body variables (1.108 docs):** `${workspaceFolder}`, `${workspaceFolderBasename}`, `${selection}`, `${selectedText}`, `${file}`, `${fileBasename}`, `${fileDirname}`, `${fileBasenameNoExtension}`, `${input:variableName}`, and `${input:variableName:placeholder}`. **Confirmed** [S7]. Files are referenced with relative Markdown links or `#file:`, and tools with `#tool:<name>`. **Confirmed** [S7, S12]

## Agent Skills

| Aspect | Value in 1.108.2 | Label |
|---|---|---|
| Status | Experimental ("currently in preview"); general availability and default-on came in 1.109 | Confirmed [S4, S9, S5] |
| Setting | `chat.useAgentSkills`, default `false`, tags `experimental`, `restricted`, cannot be set by configuration defaults | Confirmed [S11] |
| Extra gate | Skills load only if the signed-in account has `chat_preview_features_enabled` (defaults to true if the field is absent). This maps to the Copilot preview-features policy of the organization; the corporate value is Unknown | Confirmed (code) [S12]; Inference (policy mapping); Unknown (corporate value) |
| Locations | Workspace `.github/skills/<skill>/SKILL.md` (recommended) or `.claude/skills/`; user `~/.copilot/skills/` or `~/.claude/skills/`. `.agents/skills` and `chat.agentSkillsLocations` are 1.109+ | Confirmed [S9, S12, S5] |
| Loading | Names and descriptions are listed in a `<skills>` block, and the model reads `SKILL.md` with the **`readFile` tool**. With no read tool enabled, skills cannot be loaded | Confirmed [S11] (`computeAutomaticInstructions.ts:307-322`; setting text "if the `read` tool is available") |
| Slash invocation | No evidence in 1.108; skills listed in the `/` menu are 1.109+ | Inference [S5] |

### `SKILL.md` frontmatter

| Field | Required | Constraint | Label |
|---|---|---|---|
| `name` | Yes | Lowercase letters, numbers, and hyphens; max 64 characters (truncated by 1.108.2). The skill is skipped if missing; the first of any duplicate names wins | Confirmed [S9, S12] |
| `description` | Yes | What the skill does and when to use it; max 1024 characters (truncated). XML tags are stripped | Confirmed [S9, S12] |
| `license`, `compatibility`, `metadata` | No | Part of the open spec; no 1.108 documentation of use | Confirmed (spec) [S15]; Unknown (VS Code use) |
| `allowed-tools` | No | "not supported in VS Code" (1.107) | Confirmed [S3] |
| `argument-hint`, `user-invocable`, `disable-model-invocation`, `context` | — | Live docs only; not in 1.108 | Confirmed [S2, S5] |

The spec also requires `name` to match the parent directory name. **Confirmed** [S15]. 1.108.2 does not check this, but following it keeps skills portable. **Inference** [S12]

Size guidance (spec): keep `SKILL.md` under 500 lines and under about 5,000 tokens, and move detail into referenced files one level deep. **Confirmed** [S15]

**Corporate implication:** in 1.108.2 a skill works only if each developer enables an experimental, restricted setting and the account policy allows preview features. Core workflows must not depend on skills (F-017, D-011). **Inference**

## `AGENTS.md`

| Aspect | Value | Label |
|---|---|---|
| Root file | `AGENTS.md` at each workspace-folder root, attached to all chat requests | Confirmed [S8, S11] |
| Setting | `chat.useAgentsMdFile`, default `true` | Confirmed [S10] |
| Nested files | `chat.useNestedAgentsMdFiles`, default `false`, experimental. Subfolder `AGENTS.md` files are listed with a folder description, and the model reads them on demand | Confirmed [S10, S11] |
| Frontmatter | None | Confirmed [S8] |
| Use here | Optional. It duplicates `copilot-instructions.md` for Copilot; useful only as a cross-agent layer ([project_description.md](../project_description.md#copilot-architecture-rules)) | Inference |

## Tool identifiers (T-007)

### Tool sets in VS Code 1.108.2 + Copilot Chat 0.36.2

Tool sets are registered by VS Code core [S12] and by the Copilot Chat manifest `languageModelToolSets` [S13]. Listing a tool set enables every tool in it.

| Tool set | Tools (reference names) | Source | Label |
|---|---|---|---|
| `read` | `readFile`, `problems`, `getNotebookSummary`, `readNotebookCellOutput`, `terminalLastCommand`, `terminalSelection`, `getTaskOutput` | S12, S13 | Confirmed |
| `search` | `codebase`, `fileSearch`, `textSearch`, `listDirectory`, `usages`, `changes`, `searchResults` | S13 | Confirmed |
| `edit` | `editFiles`, `createFile`, `createDirectory`, `editNotebook`, `createJupyterNotebook` | S13 | Confirmed |
| `execute` | `runInTerminal`, `getTerminalOutput`, `runTask`, `createAndRunTask`, `runNotebookCell`, `testFailure` | S12, S13 | Confirmed |
| `vscode` | `getProjectSetupInfo`, `installExtension`, `newWorkspace`, `openSimpleBrowser`, `runCommand`, `vscodeAPI` | S13 | Confirmed |
| `web` | `fetch`, `githubRepo` | S13 | Confirmed |
| `agent` (internal id `custom-agent`) | `runSubagent` | S12 | Confirmed |
| `todo` (single tool) | Manage todo list; legacy name `todos` | S12 | Confirmed |

The 1.107 "agent tooling reorganization" renamed tool references to match GitHub custom agents. Old names still work, and the editor offers a Code Action to rename them. **Confirmed** [S3]. Legacy names that map to new ones in 1.108.2 include `runCommands/*` (now `execute`, or `read` for terminal output), `runTasks/*`, `runNotebooks/*`, `new/*` (now `vscode/*`), `search/readFile` (now `read/readFile`), `todos` (now `todo`), and `fetch`, `problems`, `changes`, `usages`, `testFailure`, and `editFiles` used without a set prefix. **Confirmed** [S12, S13]. Since 1.105, tools are qualified by their set, for example `search/codebase`. **Confirmed** [S1]

Unknown names produce an editor warning ("Unknown tool '…'") and are ignored at runtime. **Confirmed** [S6, S12]. GitHub custom agents also accept the aliases `execute`/`shell`, `read`, `edit`, `search`, `agent`/`custom-agent`, `web`, and `todo`, and ignore unrecognized names. **Confirmed** [S14]

The live docs (2026-09) list `#todos` instead of `todo`. In 1.108.2 the primary name is `todo` and `todos` is the legacy alias. **Confirmed** [S12]. Later versions may differ. **Unknown**

### Verdicts for legacy ids

| Id | Used in | Verdict (1.108.2 / 0.36.2) | Notes | Source |
|---|---|---|---|---|
| `vscode` | agent | **Valid** (tool set) | Includes `installExtension` and `runCommand` (side effects), and `openSimpleBrowser`. Not needed for analysis; drop it | S12, S13 |
| `read` | agent | **Valid** (tool set) | Includes `readFile`, which on-demand instructions and skills also need | S12, S13 |
| `agent` | agent | **Valid** (tool set, `runSubagent`) | Custom agents as subagents are experimental in 1.108; drop unless subagents are adopted | S3, S12 |
| `edit` | agent, prompt | **Valid** (tool set) | Needed to write the Markdown outputs; can edit any workspace file | S13 |
| `search` | agent, prompt | **Valid** (tool set) | `readFile` is **not** in this set in 1.108 (it moved to `read`) | S13 |
| `todo` | agent | **Valid** (current name; `todos` is legacy) | Optional; helps progress tracking on multi-step analysis | S12 |

The legacy prompt's `['search', 'edit']` has no `read`, so `readFile` is not available when the prompt runs (F-016). **Confirmed** [S13]. If `agent:` points at a custom agent, the prompt's own `tools` list still takes priority. **Confirmed** [S7]

### Recommended tool set

For a read-mostly COBOL analysis agent that writes Markdown docs:

```yaml
tools: ['read', 'search', 'edit', 'todo']
```

| Included | Why |
|---|---|
| `read` | Read raw source (D-015), converted documents, and other files; needed for on-demand instructions and skills |
| `search` | Find files, text, usages, and directories (progressive dependency discovery, SC-4) |
| `edit` | Write the analysis Markdown. Limit the output location in the agent body |
| `todo` | Optional; keeps multi-step analysis visible. Drop it to minimize further |

| Excluded | Why |
|---|---|
| `execute` | No commands needed; avoids terminal side effects |
| `vscode` | `installExtension` and `runCommand` are side effects that analysis does not need |
| `web` | No internet in the corporate runtime ([project_description.md](../project_description.md#environment-boundary)) |
| `agent` | Subagents with custom agents are experimental in 1.108; add only if a decision adopts them |
| MCP `<server>/*` | No MCP at runtime |

For prompt files, use the same list, or omit `tools` and set `agent:` to the custom agent so that its tools apply [S7]. **Inference**

`search/codebase` (semantic search) may depend on a workspace index whose corporate availability is Unknown. `textSearch` and `fileSearch` work locally. **Inference**

## Unknown items

- Corporate policy values: whether preview features (Agent Skills) are allowed, whether `chat.useAgentSkills` or other chat settings are locked, and which tools are restricted (`chat.extensionToolsEnabled`, `chat.tools.*`). Open input in [PLAN.md](PLAN.md#open-inputs).
- The exact model-name string for Claude Sonnet 5 in `model:`. Recommendation: omit `model` and let the picker decide.
- The semantics of `excludeAgent` (instructions) and `advancedOptions` (agents) in 1.108.2.
- Hard size limits for instructions, agents, and prompt files in VS Code (none documented).
- Whether `search/codebase` works without a remote index in the corporate environment.

## Sources

All accessed 2026-10-05.

| ID | Source |
|---|---|
| S1 | VS Code release notes 1.105, 1.106, 1.107, 1.108, 1.109: <https://code.visualstudio.com/updates/v1_105> … <https://code.visualstudio.com/updates/v1_109>; raw text in <https://github.com/microsoft/vscode-docs/tree/main/release-notes> |
| S2 | VS Code docs, live (updated 2026-09-30): <https://code.visualstudio.com/docs/copilot/customization/custom-agents>, <https://code.visualstudio.com/docs/copilot/customization/prompt-files>, <https://code.visualstudio.com/docs/copilot/customization/custom-instructions>, <https://code.visualstudio.com/docs/copilot/customization/agent-skills>, <https://code.visualstudio.com/docs/agents/reference/tools-reference> |
| S3 | VS Code 1.107 release notes (Agent tooling reorganization, subagents, Claude skills): <https://code.visualstudio.com/updates/v1_107> |
| S4 | VS Code 1.108 release notes (Agent Skills, experimental), released 2026-01-08: <https://code.visualstudio.com/updates/v1_108> |
| S5 | VS Code 1.109 release notes (Skills GA, `user-invocable`, `disable-model-invocation`, `agents`, Claude files, `chat.agentFilesLocations`), released 2026-02-04: <https://code.visualstudio.com/updates/v1_109> |
| S6 | Custom agents doc as of 1.108 (DateApproved 01/08/2026): <https://github.com/microsoft/vscode-docs/blob/83b5b80dfe9734bf7630f38e6a8713fbee755fbc/docs/copilot/customization/custom-agents.md> |
| S7 | Prompt files doc as of 1.108: <https://github.com/microsoft/vscode-docs/blob/f2b5c90176dbe1d112fcf7a79be9b58b249a8ee5/docs/copilot/customization/prompt-files.md> |
| S8 | Custom instructions doc as of 1.108: <https://github.com/microsoft/vscode-docs/blob/f2b5c90176dbe1d112fcf7a79be9b58b249a8ee5/docs/copilot/customization/custom-instructions.md> |
| S9 | Agent Skills doc as of 1.108 (DateApproved 01/08/2026): <https://github.com/microsoft/vscode-docs/blob/6e11ef85744f807f721721ca2066bbc3f2e13c8f/docs/copilot/customization/agent-skills.md> |
| S10 | VS Code 1.108.2 source, settings registration: <https://github.com/microsoft/vscode/blob/1.108.2/src/vs/workbench/contrib/chat/browser/chat.contribution.ts> and `common/promptSyntax/config/config.ts`, `promptFileLocations.ts` |
| S11 | VS Code 1.108.2 source, automatic instructions and skills: <https://github.com/microsoft/vscode/blob/1.108.2/src/vs/workbench/contrib/chat/common/promptSyntax/computeAutomaticInstructions.ts> |
| S12 | VS Code 1.108.2 source, parser, validator, prompts service, tools: `common/promptSyntax/promptFileParser.ts`, `languageProviders/promptValidator.ts`, `service/promptsServiceImpl.ts`, `utils/promptFilesLocator.ts`, `common/tools/languageModelToolsService.ts`, `common/tools/builtinTools/*`, `browser/tools/languageModelToolsService.ts`, `terminalContrib/chatAgentTools/browser/*` under <https://github.com/microsoft/vscode/tree/1.108.2/src/vs/workbench/contrib> |
| S13 | GitHub Copilot Chat 0.36.2 manifest (tool sets, tools, settings defaults): <https://github.com/microsoft/vscode-copilot-chat/blob/v0.36.2/package.json> |
| S14 | GitHub Docs, custom agents configuration (tool aliases): <https://docs.github.com/en/copilot/reference/custom-agents-configuration> |
| S15 | Agent Skills specification: <https://agentskills.io/specification> |
