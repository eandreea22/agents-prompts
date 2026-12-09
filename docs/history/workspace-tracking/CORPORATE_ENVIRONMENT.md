# Corporate environment

> **Archived 2026-12-09.** Pre-restructure project tracking from the local development workspace, superseded by the current repository documentation.
> Paths named below, such as `simple-agents/...`, `copilot-skills-lab/...` and `agents-prompts/`-relative paths, no longer exist, and links outside this folder no longer resolve. The body is kept unchanged as a record.

How the deliverables in `agents-prompts/` reach and run in the corporate VS Code. Reported versions and capabilities are recorded in [PLAN.md](PLAN.md#corporate-environment); verified formats are in [COPILOT_FORMATS.md](COPILOT_FORMATS.md); the layout decision is [D-013](DECISIONS.md#d-013-target-architecture-for-the-copilot-deliverables) and [ARCHITECTURE.md](ARCHITECTURE.md#4-runtime-interaction). This page does not restate them; it connects them for maintainers.

Labels follow [D-005](DECISIONS.md#d-005-three-evidence-labels-plus-a-0-100-confidence-scale).

## 1. Two environments

| Environment | Used for | Tools |
|---|---|---|
| Local development (this workspace) | Designing, writing, and testing the Copilot files against synthetic samples (D-010) | Claude Code, internet research, git |
| Corporate runtime | Real analysis by developers | VS Code, GitHub Copilot, Zowe Explorer, the existing converter, local files ([Environment Boundary](../project_description.md#environment-boundary)) |

Nothing in `agents-prompts/` may depend on the local tools. No Claude-specific syntax and no features added after VS Code 1.108 ([CLAUDE.md](../CLAUDE.md#rules), D-011).

## 2. How the files reach the developer

| Step | What happens | Label |
|---|---|---|
| Distribution | The developer clones `agents-prompts` (colleague-owned remote, D-007) | Confirmed |
| Discovery | VS Code reads `.github/` at the root of each workspace folder | Confirmed ([COPILOT_FORMATS.md](COPILOT_FORMATS.md#summary)) |
| Primary layout | Multi-root workspace: analysis folder plus `agents-prompts` | Inference (works for agents and prompts; attachment of `copilot-instructions.md` from a second folder is risk R-3) |
| Fallback layout | Copy `agents-prompts/.github/` to the analysis folder root; refresh by hand | Confirmed (discovery); copies drift |
| Trust | The workspace must be trusted, because several chat settings are `restricted` | Confirmed |

The developer-facing steps are in `agents-prompts/README.md` (sections 3, 4, and 10). Keep that file self-contained: it cannot link here, because `docs/` is not present in the corporate workspace (ARCHITECTURE.md C-5).

## 3. Constraints that shape the design

| Constraint | Consequence in `agents-prompts/` | Record |
|---|---|---|
| No internet, MCP, or extra plugins at runtime | Tools limited to `read`, `search`, `edit`, `todo` | D-012 |
| Agent Skills are experimental and off by default in 1.108.2 | Workflows are prompt files; skills are a future option only | D-011 |
| Model id for Claude Sonnet 5 is Unknown | `model:` is never set; the developer uses the picker | [COPILOT_FORMATS.md](COPILOT_FORMATS.md#unknown-items) |
| Policy limits on tools and settings are Unknown | README setup includes a tool-picker check and an "edit blocked" fallback | [PLAN.md](PLAN.md#open-inputs), risk R-4 |
| Converter output naming is Unknown | Checklists are routed by content markers; `applyTo` is opportunistic | D-006, F-015 |

## 4. Open items

| Item | Label | Resolved by |
|---|---|---|
| Corporate tool and setting policy | Unknown | User input ([PLAN.md](PLAN.md#open-inputs)) |
| `copilot-instructions.md` attached from the second folder of a multi-root workspace | Inference | Real dry run T-023 (R-3) |
| Whether `search/codebase` works without a remote index | Unknown | Real dry run T-023; `textSearch` is the fallback |

The simulated dry run (T-020) is done; Copilot cannot run locally (R-9), so its results are Inference. The real run in corporate VS Code 1.108.2 is T-023 (pending, user action). Results are recorded in [PROGRESS.md](PROGRESS.md).

When the corporate VS Code or Copilot Chat version changes, update [PLAN.md](PLAN.md#corporate-environment) first, then re-verify [COPILOT_FORMATS.md](COPILOT_FORMATS.md) and revisit D-011, D-012, and D-013.
