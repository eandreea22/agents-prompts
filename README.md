# copilot-skills-lab

Experimental **skills-based** Copilot customization for mainframe analysis, as an alternative to the single-agent pattern in `simple-agents/`. Target: VS Code 1.108.2 with Copilot Chat 0.36.2. Status: Not validated in the current environment.

The lab folder is its own VS Code workspace folder. When you open it, Copilot loads its `.github/` like any repository: global instructions, one agent, three prompts and five Agent Skills.

## Layout

| Path | What it is |
|---|---|
| `.github/copilot-instructions.md` | Global rules for every request in this folder: scope, evidence labels, no fabrication, fixed wording, security, style. Points to `shared/` for detail. |
| `.github/agents/orchestrator.agent.md` | Thin agent. Its router table is the **single skill registry**: one row per skill, mapping a problem to a `SKILL.md` path. |
| `.github/prompts/` | `/analyze-program` (chat only), `/impact-analysis`, `/generate-documentation`. Each selects the orchestrator and declares `Writes files: yes|no`. |
| `.github/skills/<name>/` | Five skills: `cobol-analysis`, `copybook-analysis`, `jcl-analysis`, `impact-analysis`, `documentation-generation`. Each has `SKILL.md`, `references/`, `examples/`; only `documentation-generation` has `templates/`. |
| `shared/references/` | Cross-skill rules: evidence labels, no-fabrication, security, workspace inputs, dependency search (forward edges and reverse lookups), French chat. |
| `shared/checklists/` | Domain checklists read by content marker: `db2.md`, `cics.md`, `mq.md`, `vsam.md`. |
| `shared/templates/` | `Required next:` and finding formats used by every skill. |
| `shared/terminology/` | Mainframe glossary. |
| `skill-template/` | Skeleton for a new skill. Kept outside `.github/skills/` so Copilot does not discover it as a skill. |
| [ADDING-A-SKILL.md](ADDING-A-SKILL.md) | How to add a skill: contract, checklist, disjointness table, test scenarios, static validation. |
| [GUIDE.md](GUIDE.md) | The pattern, its rationale, strengths and weaknesses. |
| [architecture.md](architecture.md) | Technical mechanics: layers, routing, progressive disclosure. |
| [docs/research.md](docs/research.md) | Verified 1.108.2 facts (skills discovery, flags, eager links) with sources. |
| [migration/](migration/mapping.md) | Mapping, comparison and recommendations versus `simple-agents/`. |

## How it works

- **Routing.** The orchestrator picks exactly one skill per request. With Agent Skills on, Copilot also lists the skills in a `<skills>` block and the model reads the matching `SKILL.md`. With the flag off, the router table names the same paths and the agent reads them with `readFile` (router fallback).
- **Progressive disclosure.** A skill reads its references, `shared/` rules and checklists only when its steps say so ("If `EXEC SQL`, read `shared/checklists/db2.md`").
- **Write guard.** Four skills are read-only and answer in chat. Only `documentation-generation` writes files, and only when a prompt declares `Writes files: yes` or the user explicitly asks to write, save or update files.
- **No automatic chaining.** Each skill ends with `Suggested next: <skill> - <reason>`. The orchestrator does not run it unprompted; the only exception is a prompt's declared pipeline (for example `/impact-analysis` then writing through `documentation-generation`).
- **shared/ instead of copies.** A rule used by two or more skills lives once in `shared/` and is referenced by path.

## Open the lab

1. Open `copilot-skills-lab/` itself as a workspace folder (File > Open Folder), not the repository root. Copilot reads `.github/` only at the root of a workspace folder.
2. Do **not** add `simple-agents/` to the same window. Both folders define global instructions and agents with conflicting rules; Inference (80): Copilot would apply both sets in one session.
3. Put the synthetic sources to analyze in the lab folder (for example `programs/`, `jcl/`, `documents/`) or add a separate sources folder as a second root (V3).
4. Enable Agent Skills: Settings > search `chat.useAgentSkills` > on, or add `"chat.useAgentSkills": true` to the workspace settings. Confirmed: in 1.108.2 the setting is experimental, default off and ignored in untrusted workspaces; Inference (70): the organisation's "Editor preview features" policy must allow it. See [docs/research.md](docs/research.md).
5. In Copilot Chat, switch to Agent mode and select `orchestrator`, or type one of the three prompts.

## Verification

Results: Not validated in the current environment. Scenarios and sample names are in [ADDING-A-SKILL.md](ADDING-A-SKILL.md#test-scenarios).

- **V1 - flag on.** `chat.useAgentSkills` on. Run the five scenarios. Check the response References list shows the expected `SKILL.md`. Negatives: "explain ZZBILL01" writes no files; "who includes ZZCUST01" routes to `impact-analysis`, not `copybook-analysis`.
- **V2 - flag off.** Same scenarios with the flag off. The orchestrator must reach the same `SKILL.md` through the router table; References shows it read by `readFile`.
- **V3 - multi-root.** Lab folder plus a separate sources folder (never `simple-agents/`). Check the orchestrator reads `.github/copilot-instructions.md` when it is not attached, and that sources in the second root are found (search coverage reported as Unknown when incomplete).

Static checks (paths, frontmatter, budgets, LF) are listed in [ADDING-A-SKILL.md](ADDING-A-SKILL.md#static-validation).

## Read next

1. [GUIDE.md](GUIDE.md) for the pattern and trade-offs.
2. [architecture.md](architecture.md) for the mechanics.
3. `.github/skills/cobol-analysis/SKILL.md` as a canonical skill.
4. [ADDING-A-SKILL.md](ADDING-A-SKILL.md) before extending the lab.
5. [migration/comparison.md](migration/comparison.md) and [migration/recommendations.md](migration/recommendations.md) for the decision versus `simple-agents/`.
