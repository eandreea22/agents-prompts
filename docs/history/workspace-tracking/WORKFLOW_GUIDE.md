# Analysis workflow

> **Archived 2026-12-09.** Pre-restructure project tracking from the local development workspace, superseded by the current repository documentation.
> Paths named below, such as `simple-agents/...`, `copilot-skills-lab/...` and `agents-prompts/`-relative paths, no longer exist, and links outside this folder no longer resolve. The body is kept unchanged as a record.

The end-to-end analysis loop as implemented by the Copilot deliverables, mapped to the files that carry each step and to the success criteria. The method itself is defined in [project_description.md](../project_description.md#analysis-method); the design contract is [ARCHITECTURE.md](ARCHITECTURE.md) (sections 4 and 5); evidence and citation formats are in [TRACEABILITY.md](TRACEABILITY.md). Developer instructions are in `agents-prompts/README.md`.

Labels follow [D-005](DECISIONS.md#d-005-three-evidence-labels-plus-a-0-100-confidence-scale).

## 1. Loop

```text
request -> discover inputs -> read entry artifacts -> read checklists by marker
        -> classify impact -> record evidence -> write scaled outputs
        -> Required next  -> developer downloads raw source to programs/
                             (converts only documents into documents/) -> re-run (same set)
        -> later: revalidate when sources or requirements change
project mode: /project-analysis -> analysis/ project set (01-06) -> answer Q- items in 06
        -> re-run updates in place -> /log-anomaly during testing (07)
```

## 2. Steps and owning files

All paths are under `agents-prompts/.github/`. Ownership follows [ARCHITECTURE.md section 6](ARCHITECTURE.md#6-preserve-list-ownership).

| Step | Carried by | SC |
|---|---|---|
| Interpret the request; choose response mode | `agents/cobol-analyst.agent.md` (Responsibilities, Response modes) | SC-3 |
| Discover inputs with search; ignore the customization folder; read raw source (local files, extensionless members, `zowe-ds` folders via `listDirectory`/`readFile`); converted Markdown of source only if no raw file exists (D-015, D-018) | agent (Inputs) | SC-3, SC-4 |
| Project mode: `documents/` first, flat `analysis/` set, stable IDs, code proposals; anomalies in `07_anomalies.md` | `prompts/project-analysis.prompt.md`, `prompts/log-anomaly.prompt.md`, `instructions/project-output.instructions.md` (D-016, D-017) | SC-4..SC-8 |
| Start from the entry artifact and expand progressively | agent (Workflow) | SC-4 |
| Route domain checklists by content marker | agent (Domain checklists), `instructions/{cobol,jcl,db2,vsam,cics,mq}.instructions.md` | SC-3 |
| Classify impact direct, indirect, potential with reasons | agent (Workflow), `prompts/analyze-change.prompt.md` | SC-7 |
| Label every claim; never fabricate | `copilot-instructions.md` | SC-3, SC-7 |
| Record provenance, citations, traceability chain | `instructions/traceability.instructions.md` (runtime copy of [TRACEABILITY.md](TRACEABILITY.md)) | SC-6 |
| Pick output location and files; fill templates | `instructions/analysis-output.instructions.md` | SC-6 |
| Request missing context with `Required next:` | `copilot-instructions.md` (skeleton), traceability (full format) | SC-1, SC-5 |
| Treat existing analysis as a hypothesis; revalidate | agent (Workflow), `prompts/revalidate-analysis.prompt.md`, analysis-output (version history) | SC-8 |
| Modify code only on explicit request | agent (Change control) | SC-7 |

## 3. Choosing the entry point

| Situation | Entry point |
|---|---|
| A change request, defect, or project scope | `/analyze-change` |
| Documentation of one program or job | `/document-program` |
| Sources, documents, or requirements changed since an earlier analysis | `/revalidate-analysis` |
| A whole project from its documents and sources, kept current through development and testing | `/project-analysis` (empty text updates the existing set) |
| A test anomaly, or a status update such as `ANO-001 retest passed` | `/log-anomaly` |
| A quick question about code already in the workspace | Chat with `cobol-analyst`; no files are written |

## 4. Full and partial analysis

A partial analysis is the normal state while Blocking items remain. The index records the mode, overall confidence, and open `Required next:` items, and each re-run appends a version-history entry. Whether to stop at partial is the developer's decision; the agent lowers confidence and avoids strong conclusions in partial mode (preserve-list item 20 in [ANALYSIS.md](ANALYSIS.md#preserve-list)).

## 5. Verification status

The workflow is not yet executed in Copilot. A simulated dry run (T-020) checked it by hand against SC-1..SC-8 on the synthetic [samples](../samples/README.md); its results are Inference. The project-mode prompts (2026-10-06) have answer-key test cases TC-1..TC-10 in the samples README but have not been run. The real run in corporate VS Code (T-023, pending) must also check risks R-1, R-3, R-7, R-8, and R-10 (TC-11) from [ARCHITECTURE.md section 9](ARCHITECTURE.md#9-open-risks). Results are recorded in [PROGRESS.md](PROGRESS.md). Not validated in the current environment.
