# Zowe retrieval and document conversion

> **Archived 2026-12-09.** Pre-restructure project tracking from the local development workspace, superseded by the current repository documentation.
> Paths named below, such as `simple-agents/...`, `copilot-skills-lab/...` and `agents-prompts/`-relative paths, no longer exist, and links outside this folder no longer resolve. The body is kept unchanged as a record.

How mainframe artifacts and business documents enter the analysis workspace. Since 2026-10-06, source is analyzed raw and only documents are converted to Markdown (D-015, an exception to D-004 by user decision; it narrows D-006 to documents). The Zowe access path is D-018. Provenance fields and citation rules are in [TRACEABILITY.md](TRACEABILITY.md); this page links to them instead of repeating them.

Labels follow [D-005](DECISIONS.md#d-005-three-evidence-labels-plus-a-0-100-confidence-scale).

## 1. Pipeline and ownership

| Stage | Who | Tool | Output | Design dependency |
|---|---|---|---|---|
| Select | Developer, guided by the agent's `Required next:` | — | List of members to fetch | Agent requests only what evidence requires ([Progressive Context Gathering](../project_description.md#progressive-context-gathering)) |
| Retrieve source | Developer | Zowe Explorer (section 2) | Raw source in `programs/` (or a `zowe-ds` workspace folder) | None; the agent has no mainframe access |
| Convert documents | Developer | Existing converter (corporate folder, black box) | Markdown in `documents/` | None on format or naming (D-006, documents only) |
| Analyze | Copilot `cobol-analyst` | `read`, `search`, `edit`, `todo` | Analysis files and chat answer | Reads raw source; type decided by content, not extension |

Source is not converted. A converted Markdown copy of a source, if one exists from earlier practice, is read only when no raw file exists, and conclusions from it carry `Original not checked - To be confirmed`.

Retrieval is targeted (SC-1): start with the entry artifact, then follow the Blocking items of each `Required next:` block. The `Retrieve:` field of each item names the dataset and member only when visible; otherwise it says `Unknown - To be confirmed` ([TRACEABILITY.md section 6](TRACEABILITY.md#6-missing-artifacts-and-open-questions)).

## 2. Zowe access (D-018)

| Path | Zowe Explorer | Steps | Label |
|---|---|---|---|
| **Recommended:** local download | 3.5.0 or later | Right-click the data set, **Download All Members...**, untick **Generate Directory Structure**, set **Override File Extension** (for example `cbl`, `cpy`, `jcl`), target `programs/` | Confirmed (Zowe changelog and docs) |
| Fallback download | before 3.5.0 | Open the member, **File > Save As** into `programs/` | Confirmed |
| Workspace folder | 3.1.0 or later | **Add to Workspace** mounts the PDS as a virtual folder, URI scheme `zowe-ds`; members may be extensionless | Confirmed (feature); extensionless naming Unknown |

In a `zowe-ds` folder, reading a single member with `readFile` likely works, but `textSearch`/`fileSearch` likely return nothing or partial results, and `.github/` discovery and `applyTo` do not work inside it (Inference; zowe-explorer-vscode#4520). The prompts therefore enumerate with `listDirectory`, list the members actually read, mark search completeness Unknown, and add a Non-blocking `Required next:` item to download locally (Blocking if a needed member could not be read). Risk R-10 in [ARCHITECTURE.md](ARCHITECTURE.md#9-open-risks); measured in T-023 (TC-11). The Zowe CLI is not used, because it needs an extra install.

## 3. What the developer records at retrieval

The agent cannot see Zowe, so three provenance fields come only from the developer: mainframe source (dataset and member), retrieval date, and version marker if known. The field definitions and fallbacks are in [TRACEABILITY.md section 2](TRACEABILITY.md#2-provenance-record). Inference: the simplest way to make them visible to the agent is to state them in the chat request or in a short note file next to the retrieved sources; the developer guide does not prescribe a format. With **Download All Members...** the data set name is not kept in the file path unless the developer names the folder after it.

## 4. Converter assumptions (documents only)

| Assumption | Label | Consequence |
|---|---|---|
| Documents in, Markdown out | Confirmed (user) | Documents go into `documents/`; non-Markdown documents are listed as `Unknown (not analyzed)` with a request to convert |
| Used for source code | No longer (D-015) | Checklists and citations target raw source; the converted-name `applyTo` forms remain only as a fallback ([ARCHITECTURE.md section 3.3](ARCHITECTURE.md#33-applyto-patterns-opportunistic-adjustable)) |
| Output file naming, fidelity of tables and headings | Unknown | Requirement IDs and rules are cited only when visible in the Markdown read |

The local samples in [samples/](../samples/README.md) hold raw source in `programs/` and extensionless copies in `zowe-sim/`; the hand-made stand-in Markdown of sources is kept only as `_legacy-markdown/` (D-010).

## 5. After the first real retrieval

Record these observations as findings in [ANALYSIS.md](ANALYSIS.md) and, if they change the design, a decision:

1. File names and extensions produced by **Download All Members...** (or Save As), and member naming in `zowe-ds` folders. Then adjust the `applyTo` patterns in `agents-prompts/.github/instructions/` (R-2).
2. Whether `textSearch` and `fileSearch` find content in a `zowe-ds` folder (R-10, TC-11).
3. Whether sequence columns (73-80) and the record layout survive download (encoding, trailing blanks), which matters for column checks in code proposals.
4. For documents: the converter's file naming and whether requirement IDs and tables survive conversion.
5. Any concrete limitation that blocks analysis. Only such a limitation justifies an incremental converter change ([Source-to-Markdown Rules](../project_description.md#source-to-markdown-rules)).
