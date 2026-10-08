# Customization: adapting the toolkit to your application

Purpose: give the agent the context of your application and project (names, libraries, glossary) and tune when the domain checklists are attached, without changing the shared toolkit.

See also: [README](README.md) | [01 Getting started](01-getting-started.md) | [02 Agent](02-agent.md) | [07 Troubleshooting](07-troubleshooting.md)

> Status: the file semantics below come from the VS Code 1.108.2 behavior the toolkit was designed for. Behavior in the corporate environment is "expected" until test T-023 has been run.

## What to customize where

| Need | Where | Who changes it |
|---|---|---|
| Application and project context (naming, libraries, key programs, glossary) | `project-context.instructions.md` in **your analysis workspace** | You |
| Checklist attachment to your file names | `applyTo` line of the checklists | You, in your copy; or ask the maintainers |
| A new domain checklist (for example IMS) | New `*.instructions.md` file plus a routing row in the agent | Maintainers of `agents-prompts` |
| Global rules, agent, prompts | `agents-prompts/simple-agents/.github/` | Maintainers only |

Avoid editing the files in your `agents-prompts` clone: `git pull` conflicts with local changes, and the copy fallback (copying `simple-agents/.github/` into your analysis folder) overwrites them on the next copy. The one local edit the [repository README](../README.md#9-adjusting-applyto) allows is the `applyTo` line of a checklist (see below). Put your own context in the analysis workspace and send toolkit change requests to the maintainers.

## Project context file

Create this file in the analysis folder (not in `agents-prompts`):

```text
<analysis-folder>/
  .github/instructions/project-context.instructions.md
  documents/  programs/  analysis/
```

VS Code reads `.github/instructions/` at the root of each workspace folder, so the file is picked up next to the toolkit in a multi-root workspace (expected; check References as described below).

### Frontmatter

```markdown
---
description: 'Project context for the customer status application: naming, libraries, key programs, glossary.'
applyTo: '**'
---
```

- `applyTo: '**'` attaches the file to **every** chat request, even when no file is open. This is intended here: the context is useful in every answer.
- `description` is shown to the model in the instruction list; keep it one line.
- Only `applyTo`, `description`, `name`, and `excludeAgent` are valid keys; others produce a validator warning.
- The rule "never use `**`" in the toolkit README applies to the **domain checklists**, which are long. A short context file is the one deliberate exception. Because it is sent with every request, every line costs context: keep it short.

### What to put in it

Keep it to about 20-40 lines of short, single statements. Example (synthetic):

```markdown
# Project context: customer status (synthetic example)

## Naming
- Programs start with CUST; copybooks end in REC (record layouts) or are DCLGENs named DCL<table>.
- Batch jobs are named <APP>JOB; VSAM definition jobs end in VDEF.

## Libraries (retrieval hints, not evidence)
- COBOL source: SYN.CUST.COBOL. Copybooks: SYN.CUST.COPY. JCL library: To be confirmed.
- DB2 subsystem for test: DSYN.

## Key programs
- CUSTBAT: daily batch status update (job CUSTJOB).
- CUSTINQ: online inquiry, transaction CINQ.

## Glossary
- "Status" means the customer status code (A active, S suspended, C closed).

## Local conventions
- Downloaded members use the extensions .cbl, .cpy, .jcl in programs/.
```

Useful content: naming conventions, the data set names of your libraries (so `Required next:` can give a Retrieve path instead of `Unknown - To be confirmed`), key programs and jobs with one line each, a glossary of business terms and abbreviations, local file conventions.

Do not put in it:

- passwords, user IDs, tokens, connection details, production data, or personal data;
- rules that change the evidence model (for example "treat the specification as Confirmed") or that contradict the global rules in [copilot-instructions.md](../simple-agents/.github/copilot-instructions.md);
- long copies of documents: keep documents in `documents/`, where they are read and cited;
- statements you have not verified. The agent treats the content like a user statement: context and Inference at most, never Confirmed evidence about code behavior.

### Check that it is applied

Send a message and open the **References** of the answer: it should list `project-context.instructions.md`. If it does not, see [07 Troubleshooting](07-troubleshooting.md) (instructions not applied).

How the agent uses it: the global rule in `copilot-instructions.md` (repeated in the agent's Inputs) says `.github/` folders are never evidence or output, but instruction files there, including this one, are followed as context. Anything taken from it is Inference at most, and the agent does not search or cite it as a source. If the agent ignores it, paste the relevant lines into your request.

## Adjusting `applyTo` of the checklists

The checklists are a bonus: the agent reads the right checklist from the content it sees (markers such as `PROGRAM-ID`, `EXEC SQL`, `EXEC CICS`), see [02 Agent](02-agent.md). VS Code also documents that instructions are "typically not applied for read operations", so automatic attachment is not reliable in a read-mostly analysis. Adjust `applyTo` only to make attachment more likely for your file names.

Current patterns (shortened; see each file for the full list):

| Checklist | Matches, for example |
|---|---|
| [cobol](../simple-agents/.github/instructions/cobol.instructions.md) | `**/*.cbl`, `**/*.cpy`, `**/*.cobol/*`, `**/*.copy/*`, `**/*.copylib/*`, `**/*.cbl.md` |
| [jcl](../simple-agents/.github/instructions/jcl.instructions.md) | `**/*.jcl`, `**/*.proc`, `**/*.prc`, `**/*.jcl/*`, `**/*.cntl/*`, `**/*.proclib/*` |
| [db2](../simple-agents/.github/instructions/db2.instructions.md) | `**/*.sql`, `**/*.ddl`, `**/*.dclgen`, `**/*.ddl/*`, `**/*.dclgen/*` |
| [vsam](../simple-agents/.github/instructions/vsam.instructions.md) | `**/*.idcams`, `**/*.idcams/*`, `**/vsam/**/*.md` |
| [cics](../simple-agents/.github/instructions/cics.instructions.md) | `**/*.bms`, `**/*.bms/*`, `**/cics/**/*.md` |
| [mq](../simple-agents/.github/instructions/mq.instructions.md) | `**/mq/**/*` |
| [analysis-output](../simple-agents/.github/instructions/analysis-output.instructions.md) | `**/analysis-index.md` |

`traceability` and `project-output` have no `applyTo`; the agent and the prompts link them explicitly.

Rules for the `applyTo` line:

- Single quotes, comma-separated: `applyTo: '**/*.cbl,**/*.cpy'`.
- Matching is case-insensitive against the path of files in the chat context. A pattern without a leading `/` or `**/` gets `**/` added.
- Extensionless members: match the folder, for example `**/*.cobol/*` matches `SYN.CUST.COBOL/CUSTBAT` (a Zowe or downloaded folder named after the data set).
- Your own extension: if you chose **Override File Extension** `cob` in Zowe, make sure `**/*.cob` is in the COBOL list (it is).
- Never use `**`, `**/*`, `*`, or `**/*.md` for a checklist: they attach it to every request.

You may edit the patterns locally (repository README section 9), but a local edit must be redone after `git pull` conflicts or a new copy. Prefer asking the maintainers to add your pattern, so every team gets it.

## Adding a checklist

A new checklist (for example IMS DL/I or a house framework) needs two parts:

1. **The file** `.github/instructions/<topic>.instructions.md` with a one-line `description`, a narrow `applyTo`, and the same three sections as the existing ones: `Check when present`, `Do not claim without evidence`, `Cite as`.
2. **The routing row** in the Domain checklists table of [cobol-analyst.agent.md](../simple-agents/.github/agents/cobol-analyst.agent.md): the content marker (for example `EXEC DLI`, `CBLTDLI`) and the link. Without this row the agent reads the checklist only if the model picks it from the instruction list by its description (expected, not guaranteed).

Both parts change shared toolkit files, so request them from the maintainers with: the marker strings, the checks, the "do not claim" rules, and a synthetic example member. Until then, a project-only checklist can live in your analysis workspace `.github/instructions/` with a narrow `applyTo`; mention it in your request ("read the IMS checklist") when you need it.

## Checklist before you rely on a customization

- [ ] The file is in `.github/instructions/` at the root of a workspace folder and ends in `.instructions.md`.
- [ ] Frontmatter has `description` and `applyTo` in single quotes.
- [ ] References of an answer lists the file.
- [ ] No secrets, production data, or personal data.
- [ ] Nothing in it contradicts [copilot-instructions.md](../simple-agents/.github/copilot-instructions.md).
