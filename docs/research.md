<!-- Origin: copied from the skills-experiment research notes (local commit dcced8f, docs/skills-experiment/research.md) and adapted for this repository. -->

> **Applies to this repository.** These are the verified VS Code 1.108.2 / Copilot Chat 0.36.2 facts this repository's design relies on: skill discovery in `.github/skills/`, the `chat.useAgentSkills` flag, eager Markdown links in prompt files, and the router fallback. References to the original experiment's tracking files (ADR-003, migration-plan.md) are replaced by the verification steps V1-V3 in [README.md](../README.md#verification).

# Research

Purpose: Record research on GitHub Copilot capabilities (agents, instructions, prompts, skills) relevant to this experiment.

Status: in progress (2026-10-06)

## GitHub Copilot capabilities (VS Code 1.108.2 / Copilot Chat 0.36.2)

Target environment: VS Code 1.108.2 with Copilot Chat 0.36.2 in a restricted corporate environment (brief §4).

Labels:

- **Confirmed** - verified in the cited source (VS Code 1.108.2 source code or official documentation).
- **Inference** - reasoned from confirmed facts; not directly stated by a source.
- **Unknown** - no source found.

Source abbreviations used below:

| Key | URL |
|---|---|
| [SRC] | https://github.com/microsoft/vscode/tree/1.108.2/src/vs/workbench/contrib/chat |
| [N108] | https://code.visualstudio.com/updates/v1_108 |
| [N109] | https://code.visualstudio.com/updates/v1_109 |
| [SKILLS] | https://code.visualstudio.com/docs/copilot/customization/agent-skills |
| [POLICY] | https://docs.github.com/en/copilot/reference/supported-surfaces-for-policies |
| [REPO] | https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions |
| [WS] | https://code.visualstudio.com/docs/copilot/reference/workspace-context |
| [SUB] | https://code.visualstudio.com/docs/copilot/agents/subagents |

### Custom agents (`.agent.md`)

- Confirmed [SRC]: frontmatter keys recognised in 1.108.2 are `name`, `description`, `argument-hint`, `tools`, `model`, `handoffs`, `target`, `infer`, `advancedOptions` (plus `mcp-servers` for the `github-copilot` target).
- Confirmed [SRC]: `infer: false` only hides the agent from the subagent list; it does not otherwise change behaviour.
- Inference: the agent body is always loaded when the agent is selected, so its size is a fixed per-session cost.

### Handoffs

- Confirmed [SRC]: a handoff entry has the shape `{agent, label, prompt, send?, showContinueOn?}`.
- Confirmed [SRC]: a handoff switches to another agent in the same chat session with a pre-filled prompt. Chat history is shared; there is no context isolation.
- Inference: handoffs suit a user-driven sequence of narrow agents (for example analyse, then document) but do not reduce context, because history carries over.

### Subagents (`runSubagent` / agent tool set)

- Confirmed [SRC], [SUB]: available in 1.108.2. A subagent runs synchronously in a fresh context (no chat history) and returns a single message.
- Confirmed [SRC]: a subagent cannot call `runSubagent` or `todo`. It still receives automatic instructions.
- Confirmed [SRC]: running a custom agent as a subagent requires the experimental setting `chat.customAgentInSubagent.enabled` (default off).
- Confirmed [N109]: parallel and nested subagents, and the `agents` / `user-invocable` keys, arrive in 1.109+.
- Inference: the generic subagent is the only true context-isolation mechanism in 1.108.2.

### Prompt files (`.prompt.md`)

- Confirmed [SRC]: a prompt file cannot execute another prompt file. A link to another prompt attaches its text; it does not run it.
- Inference: reusable multi-step workflows must be built with handoffs or subagents, or by having the agent read a procedure file on demand.

### Repository-wide and path-specific instructions

- Confirmed [REPO]: `.github/copilot-instructions.md` is applied repository-wide; `*.instructions.md` files apply by `applyTo` glob.
- Confirmed [REPO]: GitHub recommends repository-wide instructions be "no longer than 2 pages" (guidance for GitHub surfaces).
- Confirmed [SRC]: VS Code documents no hard size limit for instruction files.

### On-demand instructions (instruction list with read tool)

- Confirmed [SRC]: in Agent mode with `readFile` enabled, VS Code lists EVERY `*.instructions.md` file in the prompt (description, file path, `applyTo`, including files without `applyTo`) and tells the model to read the relevant ones "before making any changes".
- Confirmed [SRC]: this needs no feature flag and works in 1.108.2.
- Inference: the wording is framed around code changes, so for analysis-only tasks the model may skip reading. A precise `description` is the main lever for correct selection.
- Inference: this is functionally the same model-driven progressive disclosure that Agent Skills provide, without the experimental flag.

### Context references and Markdown links (EAGER-link finding)

- Confirmed [SRC]: Markdown links to workspace files inside ATTACHED instruction or prompt files are NOT lazy. Linked files are attached eagerly (setting `chat.includeReferencedInstructions`), and the resolution is recursive into further instruction/prompt files.
- Consequence (Inference): a link in a prompt file is an eager include and adds its full content to context. Links cannot be used as cheap "pointers" in prompt files.
- Inference: links inside a custom agent body, or inside a file the model reads via a tool (for example a `SKILL.md`), are not auto-attached; the model must choose to read the target.
- Unknown: no official data on how reliably the model follows such links. Verify by checking the References list in responses.

### Agent Skills: 1.108.2 versus 1.109+

1.108.2:

- Confirmed [SRC], [N108]: controlled by `chat.useAgentSkills`, default `false`, experimental, restricted (off in untrusted workspaces), `disallowConfigurationDefault`. `chat.useClaudeSkills` migrates to it.
- Confirmed [SRC]: skill locations are `.github/skills/<dir>/SKILL.md`, `.claude/skills/<dir>/SKILL.md`, `~/.copilot/skills`, `~/.claude/skills`.
- Confirmed [SRC]: only `name` (required) and `description` are read from frontmatter.
- Confirmed [SRC]: discovery injects a `<skills>` block listing name, description and path, and tells the model to `readFile` the skill. Loading is purely model-driven progressive disclosure.
- Confirmed [SRC]: works only in Agent mode with `readFile` enabled (custom agents and subagents included). No slash command and no user invocation in 1.108.2.
- Confirmed [POLICY]: the organisation must enable the "Editor preview features" policy for preview features. Inference: this policy is required for skills in 1.108.2.

1.109+:

- Confirmed [N109], [SKILLS]: generally available and on by default; skills appear in the `/` menu; `user-invocable` and `disable-model-invocation` keys; `chat.agentSkillsLocations` setting; `chatSkills` extension contribution.
- Confirmed [SKILLS] (later docs): `argument-hint`, `context: fork`, `.agents/skills` location.

Risks (Inference): experimental and default-off in 1.108.2; dependent on corporate policy; silently absent in Ask/Edit mode or without `readFile`; non-deterministic loading; frontmatter format changes in 1.109. Mitigation: keep any skill content portable (`.github/skills`, `name` + `description` only).

### AGENTS.md

- Confirmed [SRC]: nested `AGENTS.md` support is experimental in 1.108.2.
- Inference: do not rely on it in the corporate target; treat as optional only.

### Hooks

- Confirmed [N109]: hooks are not available in 1.108; they arrive as a preview in 1.109.3.

### Custom tools and tool sets

- Confirmed [SRC]: custom tools can only be added through an extension or an MCP server (an extra install).
- Confirmed [SRC]: tool sets are defined in the user profile `.toolsets.jsonc`; they are per-user and only group existing tools.
- Inference: neither is a practical shared mechanism for this repository in the corporate environment.

### MCP

- Confirmed [POLICY]: MCP access is governed by the `chat.mcp.access` policy.
- Inference: assume MCP is off in the corporate environment.

### Workspace index

- Confirmed [WS]: the workspace index can be local or remote. Without an index, Copilot falls back to text/grep/file search.
- Inference: for zowe-ds folders the search coverage is Unknown; procedures should not depend on semantic search.

### Context-size guidance

- Confirmed [REPO]: repository-wide instructions "no longer than 2 pages" (GitHub guidance).
- Confirmed [SRC]: Copilot Chat 0.36.2 auto-summarises agent history; VS Code documents no hard size limits.
- Inference: the controllable cost is the always-on stack (global instructions + agent body + instruction list) plus files the prompt forces the model to read.

## Progressive-disclosure mechanisms ranked for 1.108.2

1. **On-demand instruction files with a precise `description`** (plus read tool). Always available, no flag. (Confirmed mechanism, Inference on ranking.)
2. **Short agent body pointing to detail files read on demand.** Pointers in the agent body, NOT links in prompt files (those are eager).
3. **Handoffs between narrow agents.** User-driven sequencing; history is shared, so no context saving.
4. **Generic `runSubagent`** for tasks that need context isolation.
5. **Agent Skills / nested AGENTS.md.** Experimental and default-off; optional only.

Note (2026-10-06): this ranking orders mechanisms by availability with default settings. For the experiment the user chose Agent Skills as the PRIMARY mechanism. That choice depends on `chat.useAgentSkills` (and likely the "Editor preview features" policy) being on in the corporate environment, which is unverified. The fallback is ranks 1-2: the agent router names the same `SKILL.md` paths and prompts name them in their steps, so the procedure is read with `readFile` when the flag is off. Nested AGENTS.md stays optional only. Verification: V1 (skills on) and V2 (fallback) in the README.

## Not available in 1.108.2

- Agent Skills enabled by default, `/` skill menu, user-invocable skills, `disable-model-invocation`, `chat.agentSkillsLocations` (1.109+). [N109], [SKILLS]
- Parallel and nested subagents; `agents` / `user-invocable` agent keys (1.109+). [N109], [SUB]
- Custom agents as subagents without the experimental `chat.customAgentInSubagent.enabled`. [SRC]
- Hooks (1.109.3 preview). [N109]
- A prompt file executing another prompt file. [SRC]
- Lazy Markdown links in attached instruction/prompt files (they are eager). [SRC]
- Shared custom tools without an extension or MCP server. [SRC]
