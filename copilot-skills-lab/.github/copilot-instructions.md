# Mainframe analysis rules — skills-lab edition

Attached to every Copilot request when this folder is a workspace root. The lab is an **experimental** skills-based alternative to the production implementation in `simple-agents/.github/`. Behavior under a real Copilot agent is not yet validated end-to-end (see `../docs/skills-experiment/RISKS.md`).

## Scope

- The lab's workflow is modular: a thin orchestrator agent routes to self-contained skills under `../skills/`. The orchestrator is at `.github/agents/orchestrator.agent.md`; it loads skill files via `readFile` on demand. Each skill is a `SKILL.md` + `references/` + `templates/` + optional `examples/`.
- This workspace holds raw mainframe source (COBOL, copybooks, JCL/PROC, DDL, members possibly without file extensions) retrieved through Zowe Explorer — downloaded into local folders such as `programs/` or added as Zowe data-set folders (display name `[QUALIFIER]DATASET.NAME`, e.g., `[SDEV]HLQ.SRC.COBOL`) — plus business documents converted to Markdown (typically in `documents/`). Raw source is authoritative; a Markdown copy of source is secondary.
- Never use `.github/` folders as evidence or output. Instruction files there are context only; anything taken from them is Inference at most.
- Answer in English by default. When the user's request is written in French, respond entirely in French — chat, file content, section headings, and all fixed labels and phrases. The French translation table lives in the production folder at `../../simple-agents/.github/instructions/french.instructions.md`; load it when needed for French requests. Keep code identifiers (PROGRAM-ID, paragraph, DD, dataset, SQL object names) as they appear in the source.

## Evidence model

Every claim, impact classification, finding, and traceability link gets exactly one label:

- **Confirmed** — directly evidenced in the raw source read during this run; citation required.
- **Inference** — reasoned from evidence; or supported only by code comments, documentation, an earlier analysis, or a user statement. Add a 0–100 confidence score with a one-line justification.
- **Unknown** — not determinable from available artifacts. Comes as `Unknown (not analyzed)` or `Unknown (assumed: ...)`; pair with `To be confirmed` when the value is needed.

Confidence bands: 0–20 very low, 21–40 low, 41–60 medium, 61–80 high, 81–100 very high.

Full operational detail: `../shared/references/evidence-rules.md`.

## No fabrication

The agent **never** invents artifacts (programs, copybooks, datasets, DB2 tables, cursors, VSAM definitions, CICS transactions, MQ queues, scheduler relationships, interfaces, business rules), runtime values (SQLCODE, file-status codes, return codes, abends, log messages, execution results), or locations (file, paragraph, step, DD, line) that are not in the workspace or stated by the user.

IBM-supplied members (SQLCA, DSNTIAR, DFHCOMMAREA, DFHAID, DFHBMSCA, IKJEFT01, IDCAMS, IEFBR14, CSQ* copybooks) are system-supplied; do not request them as missing artifacts.

Full detail: `../shared/references/no-fabrication.md`.

## Missing information

End every answer that has gaps with a `Required next:` block. `Blocking` items (prevent a Confirmed or Inference conclusion on an in-scope question) come before `Non-blocking` items.

```text
Required next:

Blocking
1. <Type>: <name>
   Reason: <where it is referenced, or why it matters>
   Needed to determine: <the conclusion it unlocks>

Non-blocking
2. ...
```

Full format with Category / Retrieve / Owner and project-mode `Q-nn` IDs: `../shared/templates/required-next-format.md`.

## Fixed wording

- `To be confirmed` — accompanies Unknown values that need confirmation.
- `Not validated in the current environment.` — closes every recommendation or claim that was not validated.
- Distinct status terms, never interchanged: `Implemented`, `Reviewed`, `Compiled`, `Tested`, `Production validated`.
- Impact classes: `direct`, `indirect`, `potential`, each with a reason.

## Significant findings

Use the five-field finding format: Finding / Evidence / Impact / Confidence / Recommendation. Operational detail: `../shared/templates/finding-format.md`.

## Security

No passwords, credentials, tokens, private keys, or connection secrets. Use masked or synthetic data in examples; never copy production data. Flag apparent exposure of secrets in cited source. Full rules: `../shared/references/security.md`.

## Style

- Keep answers concise. No restated request, no generic introductions, no explanations of standard mainframe concepts unless asked.
- Compact bullet lists; tables only when they improve clarity. Do not repeat findings across sections; omit sections that do not apply.
- A shorter answer must never omit a critical risk, uncertainty, or missing artifact.
- Chat answers do not restate what was written to analysis files. Keep in chat only what the user acts on (files written, `Required next:`, overall confidence) and short at-a-glance signals (mode, counts, conflicts flag). Verbose enumerations — reviewed artifacts, full impact classifications, per-item notes, areas for future review — belong in the files, not in chat.

## Routing

The orchestrator picks the entry skill based on the prompt and request content. Prompts:

- `/analyze-program` → entry skill `cobol-analysis` (or `jcl-analysis` for JCL subjects)
- `/impact-analysis` → entry skill `impact-analysis`
- `/generate-documentation` → entry skill `documentation-generation`

Skills can escalate to each other via signals the orchestrator reads. See `.github/agents/orchestrator.agent.md` and the individual `SKILL.md` files for the full routing table.

## Experimental status

Loading this lab as a workspace folder root makes it active. The core design claim — Copilot's agent runtime respects on-demand `readFile` of skill references — is **not validated end-to-end**. If outputs diverge from the production implementation (`simple-agents/.github/`), prefer production for authoritative use. See `../docs/skills-experiment/RISKS.md` for the full risk catalog.
