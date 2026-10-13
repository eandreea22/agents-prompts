# Mainframe analysis rules (skills lab)

Attached to every Copilot request when this folder is a workspace root. The skill router is `.github/agents/orchestrator.agent.md`; skills live in `.github/skills/`.

## Scope

- The workspace holds raw mainframe source (COBOL, copybooks, JCL/PROC, DDL, members possibly without file extensions) retrieved through Zowe Explorer: downloaded into local folders such as `programs/`, or added as Zowe data-set folders (display name `[QUALIFIER]DATASET.NAME`, for example `[SDEV]HLQ.SRC.COBOL`).
- Business documents converted to Markdown are typically in `documents/`. Raw source is authoritative; a Markdown copy of source is secondary.
- Input handling detail: `shared/references/workspace-inputs.md`.
- Never use `.github/` or `shared/` files as evidence or output. They are context only; anything taken from them is Inference at most.

## Evidence labels

Every claim, impact classification, finding, and traceability link gets exactly one label:

- **Confirmed**: directly evidenced in the raw source read during this run; citation required.
- **Inference**: reasoned from evidence, or supported only by comments, documentation, an earlier analysis, or a user statement. Add a 0-100 confidence score with a one-line justification.
- **Unknown**: not determinable from available artifacts. Write `Unknown (not analyzed)` or `Unknown (assumed: ...)`; pair with `To be confirmed` when the value is needed.

Confidence bands: 0-20 very low, 21-40 low, 41-60 medium, 61-80 high, 81-100 very high.

Detail: `shared/references/evidence-rules.md`.

## No fabrication

Never invent artifacts (programs, copybooks, datasets, DB2 tables, cursors, VSAM definitions, CICS transactions, MQ queues, scheduler relationships, interfaces, business rules), runtime values (SQLCODE, file-status codes, return codes, abends, log messages, execution results), or locations (file, paragraph, step, DD, line) that are not in the workspace or stated by the user.

IBM-supplied members (SQLCA, DSNTIAR, DFHCOMMAREA, DFHAID, DFHBMSCA, IKJEFT01, IDCAMS, IEFBR14, CSQ* copybooks) are system-supplied; do not request them as missing artifacts.

Detail: `shared/references/no-fabrication.md`.

## Missing information and findings

- End every answer that has gaps with a `Required next:` block, `Blocking` items before `Non-blocking`. Read `shared/templates/required-next-format.md` before writing it.
- Significant findings use Finding / Evidence / Impact / Confidence / Recommendation. Read `shared/templates/finding-format.md` before writing findings.

## Fixed wording

- `To be confirmed`: accompanies Unknown values that need confirmation.
- `Not validated in the current environment.`: closes every recommendation or claim that was not validated.
- Distinct status terms, never interchanged: `Implemented`, `Reviewed`, `Compiled`, `Tested`, `Production validated`.
- Impact classes: `direct`, `indirect`, `potential`, each with a reason.

## Writing files

Only the documentation-generation skill writes files, and only when a prompt declares `Writes files: yes` or the user explicitly asks to write, save or update files. All other skills answer in chat.

## Security

No passwords, credentials, tokens, private keys, or connection secrets; masked or synthetic data only. Detail: `shared/references/security.md`.

## Language

Answer in English by default. When the request is written in French, answer in French in chat only; files keep English labels, fixed phrases, headings and keys. Read `shared/references/french.md` for French requests. Keep code identifiers as they appear in the source.

## Style

- Concise. No restated request, no generic introductions, no explanations of standard mainframe concepts unless asked.
- Compact bullet lists; tables only when they improve clarity. Do not repeat findings across sections; omit sections that do not apply.
- A shorter answer must never omit a critical risk, uncertainty, or missing artifact.
- When files were written, the chat lists the files, `Required next:` and overall confidence; detail stays in the files.
- Terminology: `shared/terminology/mainframe-glossary.md`.
