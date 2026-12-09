# History: archived initiatives

> **Archive, not current documentation.** This folder records the earlier initiatives that led to the current layout. On 2026-12-08 the Agent Skills set moved to the repository root and `simple-agents/` was removed; it stays in git history. On 2026-12-09 the project tracking from the local development workspace that preceded this repository was archived here as `workspace-tracking/`.
> The documents below still name paths such as `simple-agents/...`, `copilot-skills-lab/...` and `agents-prompts/...`. Those paths no longer exist; the bodies are kept unchanged as a record. Each archived document carries the same dated banner.

For the current implementation and setup, read the root [`README.md`](../../README.md); for how it is put together, [`architecture.md`](../../architecture.md) and [`GUIDE.md`](../../GUIDE.md). The VS Code / Copilot facts the design relies on are in [`docs/research.md`](../research.md).

## What is archived here

| Folder | Dates | Summary |
|---|---|---|
| [`token-optimization/`](token-optimization/README.md) | 2026-10-07 | Five optimization passes on the single-agent set: condensed response modes, de-duplicated rules, Zowe `[QUALIFIER]DATASET.NAME` folder handling, dependency-analysis reuse, trimmed chat answers, French-language rule. Combined effect: loaded instruction files ~11-14% fewer lines (Inference for token impact). Four rules dropped by these passes were later restored; see [`CHANGES.md`](token-optimization/CHANGES.md). |
| [`skills-experiment/`](skills-experiment/README.md) | 2026-10-07 / 2026-10-08 | Evaluation of a skills-based architecture against the earlier single-agent set, run in two parallel folders at the repository root. Produced side-by-side guides, a file mapping, a comparison and staged migration recommendations. Its outcome is the set that now lives at the repository root. |
| [`migration/`](migration/mapping.md) | 2026-10-08 | The evaluation output: [`mapping.md`](migration/mapping.md) (existing file to proposed equivalent), [`comparison.md`](migration/comparison.md) (side-by-side evaluation) and [`recommendations.md`](migration/recommendations.md) (Keep / Convert / Merge / Do Not Migrate / sequence). |
| [`workspace-tracking/`](workspace-tracking/INDEX.md) | 2026-10-05 / 2026-10-13, archived 2026-12-09 | Project tracking from the local development workspace that preceded this repository: 12 files covering the workspace analysis and findings, decision records, plan, tasks, progress log, the Copilot format verification, the corporate environment, the Zowe and document input path, the provenance standard and the analysis workflow. [`INDEX.md`](workspace-tracking/INDEX.md) says what each file is and which current file supersedes it. |

## How the layout changed

Confirmed from git history:

1. The single-agent set lived at the repository root, then moved to `simple-agents/.github/`.
2. The skills-based alternative was built in parallel as `copilot-skills-lab/`, an opt-in workspace folder with its own `.github/`.
3. On 2026-12-08 the skills set became the only implementation and moved to the repository root: `.github/`, `shared/` and `skill-template/` are now at the top level, and `simple-agents/` and the former end-user `guide/` folder were removed. The repository itself is the workspace folder you open in VS Code.

The earlier single-agent set is therefore available only in git history and through the documents in this folder.

## Reading these documents

- Treat every path, file count and status statement in them as true at the time they were written, not now.
- Do not update them to the current layout: their value is the record of what was compared and decided.
- New work is documented in the current files at the repository root, not here.
