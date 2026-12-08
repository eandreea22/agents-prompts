# Changes — 2026-10-07 initiative

Detailed before/after for every rule change. For each change: file, task reference, before (verbatim excerpt), after (verbatim excerpt), reasoning.

Entries are appended as changes are applied. Do not rewrite earlier entries.

> **Note (2026-10-13).** Paths are pre-move: root `.github/` became `simple-agents/.github/` in 09c275c. Excerpts are verbatim and keep their original relative links; they sit in code blocks and are not live links from this folder.
>
> **Corrections (2026-10-13).**
>
> - Line counts: the baseline recounted from git 2ee9f10 is 104 + 170 + 135 = 409 lines (not 412), so the first pass saved 58 lines, not 61. The summary tables below are corrected.
> - "Zero rules removed" was not accurate. These rules were removed or moved during the passes: the "do not rely on converter internals" rule and the Blocking definition in `traceability.instructions.md`; "Never edit sources" in `project-output.instructions.md` (Change 10); the language clause "even when code, comments, or documents are in another language" in `copilot-instructions.md`. All four are restored on branch `fix/skills-lab`.
> - Change 15 claimed every dropped section was "already written to `analysis-index.md`". The index template then had no Conflicts or Review areas section; they are added on branch `fix/skills-lab`.
> - Token and quality figures in this file are Inference (estimates, no measured runs). Not validated in the current environment.

---

## 2026-10-07 — Token optimization + Zowe bracket-folder rule

### Change 1 — `cobol-analyst.agent.md` Response modes (T1)

**File:** `.github/agents/cobol-analyst.agent.md`
**Impact:** −43 lines (55 → 12)
**Reason:** Five separate headed subsections with numbered lists restated the same information that fits in five compact bullets. No caveat or structural element was removed.

**Before** (lines 100–154):

```markdown
## Response modes

Use the smallest mode that answers the request. A shorter answer must never omit a critical risk or uncertainty.

### Simple question

1. Direct answer with its evidence label.
2. Assumptions only if they change the answer.

Write no files.

### Code review

1. Code purpose.
2. Confirmed issues, with evidence.
3. Possible issues that need validation.
4. Edge cases.
5. Production risks.
6. Recommended improvements.
7. Validation and testing recommendations.

Do not report a theoretical issue as a defect unless the code supports it.

### Design change or impact analysis

1. Requirement understanding.
2. Confirmed context.
3. Unknowns and assumptions.
4. Functional analysis.
5. Technical analysis.
6. Impact classification (direct, indirect, potential).
7. Risks.
8. Proposed solution, and alternatives when they differ materially.
9. Testing and rollback considerations.

Do not write implementation code before the analysis is sufficient, unless the user explicitly asks for a quick prototype.

### Production issue

1. Confirmed symptoms.
2. Available evidence.
3. Possible root causes, ranked only when the evidence supports a ranking.
4. Diagnostic steps.
5. Production risks.
6. Containment options.
7. Recommended fix.
8. Validation and recovery steps.

Do not state a root cause as Confirmed without sufficient evidence.

### Documentation

1. Document only what the available artifacts support.
2. Mark gaps with `To be confirmed`.
3. Use the per-program or per-job template from [analysis-output](../instructions/analysis-output.instructions.md).
```

**After** (lines 101–109):

```markdown
## Response modes

Use the smallest mode that answers the request. A shorter answer must never omit a critical risk or uncertainty.

- **Simple question:** direct answer with its evidence label; assumptions only if they change the answer. Write no files.
- **Code review:** code purpose → confirmed issues (with evidence) → possible issues that need validation → edge cases → production risks → recommended improvements → validation and testing. Do not report a theoretical issue as a defect unless the code supports it.
- **Design change or impact analysis:** requirement understanding → confirmed context → unknowns and assumptions → functional analysis → technical analysis → impact classification (direct, indirect, potential) → risks → proposed solution and alternatives when they differ materially → testing and rollback. Do not write implementation code before the analysis is sufficient, unless the user explicitly asks for a quick prototype.
- **Production issue:** confirmed symptoms → available evidence → possible root causes (rank only when evidence supports it) → diagnostic steps → production risks → containment options → recommended fix → validation and recovery. Do not state a root cause as Confirmed without sufficient evidence.
- **Documentation:** document only what the available artifacts support; mark gaps with `To be confirmed`; use the per-program or per-job template from [analysis-output](../instructions/analysis-output.instructions.md).
```

**Preservation check:**
- Simple question: direct answer + label, assumptions-change-answer caveat, "write no files" — all present.
- Code review: all seven steps (purpose, confirmed issues, possible issues, edge cases, production risks, improvements, validation) + "no theoretical defect" caveat — all present.
- Design change: all nine steps + "no implementation code before sufficient analysis" caveat — all present.
- Production issue: all eight steps + "no Confirmed root cause without evidence" caveat — all present.
- Documentation: all three points + template pointer — all present.

---

### Change 2 — `cobol-analyst.agent.md` Inputs bracket-folder rule (T5)

**File:** `.github/agents/cobol-analyst.agent.md`
**Impact:** +1 line
**Reason:** The user adds Zowe PDS/DSN folders temporarily to the workspace via "Add to Workspace". VS Code displays these with a bracket-qualified name (e.g., `[SDEV]HLQ.SRC.COBOL`). The user cannot move them into a sub-folder. The agent now has a rule: when the user names such a folder, apply `zowe-ds` handling, and derive the dataset name from the folder name as Confirmed in provenance.

**Inserted after** the existing `zowe-ds` line (line 25):

```markdown
- When the user names a folder starting with `[` (for example `[SDEV]HLQ.SRC.COBOL` or `[HY99]HLQ.SRC.JCL`), it is a Zowe data-set folder added temporarily via "Add to Workspace" and cannot be moved into a sub-folder. Apply the same handling as a `zowe-ds` folder (`listDirectory` + `readFile`; search may be incomplete). The dataset name is the part after the bracket qualifier (for example `HLQ.SRC.COBOL` from `[SDEV]HLQ.SRC.COBOL`); record it as `Confirmed` in the Mainframe source provenance field.
```

---

### Change 3 — `copilot-instructions.md` Significant findings simplification (T2)

**File:** `.github/copilot-instructions.md`
**Impact:** −8 lines (10 → 2)
**Reason:** The section already deferred to `traceability.instructions.md` for the full rules. The embedded 5-field stub code block duplicated information that is defined in full at `traceability.instructions.md` lines 119–130. Replaced with a single pointer line.

**Before** (lines 68–78):

````markdown
## Significant findings

- Report significant findings in this form; the full rules are in [traceability.instructions.md](instructions/traceability.instructions.md):

```text
Finding:
Evidence:
Impact:
Confidence:
Recommendation:
```
````

**After** (lines 68–70):

```markdown
## Significant findings

Use the finding format from [traceability.instructions.md](instructions/traceability.instructions.md).
```

**Preservation check:** The full format (with field semantics) is in `traceability.instructions.md`. The pointer is explicit and goes to the canonical definition.

---

### Change 4 — `copilot-instructions.md` Scope bracket-folder mention (T6)

**File:** `.github/copilot-instructions.md`
**Impact:** +0 lines (inline addition)
**Reason:** All prompts load `copilot-instructions.md`. Mentioning the `[QUALIFIER]DATASET.NAME` format in Scope gives every prompt and agent run the context needed to recognize the pattern when the user names it.

**Before** (line 5):

```markdown
- This workspace holds raw mainframe source (COBOL, copybooks, JCL/PROC, DDL and other members, possibly without file extensions) retrieved through Zowe Explorer, either downloaded into local folders such as `programs/` or added as Zowe data-set workspace folders, plus project documents converted to Markdown (for example in `documents/`). The raw source is authoritative; a converted Markdown copy of source, if one exists, is secondary.
```

**After** (line 5):

```markdown
- This workspace holds raw mainframe source (COBOL, copybooks, JCL/PROC, DDL and other members, possibly without file extensions) retrieved through Zowe Explorer, either downloaded into local folders such as `programs/` or added as Zowe data-set workspace folders (display name format: `[QUALIFIER]DATASET.NAME`, for example `[SDEV]HLQ.SRC.COBOL`), plus project documents converted to Markdown (for example in `documents/`). The raw source is authoritative; a converted Markdown copy of source, if one exists, is secondary.
```

---

### Change 5 — `traceability.instructions.md` Ground rules removal (T3)

**File:** `.github/instructions/traceability.instructions.md`
**Impact:** −4 lines (6 → 2); replaces subsection with inline note
**Reason:** The "Ground rules" subsection restated two rules already canonical in `copilot-instructions.md`:
- "Raw source authoritative / Markdown secondary" is defined in `copilot-instructions.md` Scope (line 5).
- The evidence-label requirement is defined in `copilot-instructions.md` Evidence labels (lines 11–14).
The unique rule — "use a member name, paragraph, step, DD, or line number only when visible" — is preserved as an inline note.

**Before** (lines 8–12):

```markdown
## Ground rules

- Treat the raw mainframe source as authoritative. A converted Markdown copy of source is optional and secondary; read it only if no raw file exists.
- Do not rely on converter internals. Use a member name, paragraph, step, DD, or line number only when it is visible in the file read; otherwise write `Unknown - To be confirmed`.
- Label every claim `Confirmed`, `Inference`, or `Unknown` (with `(not analyzed)` or `(assumed: ...)`), plus an optional `(0-100)` score.
```

**After** (line 8):

```markdown
Global rules (evidence labels, raw-source authoritativeness, no fabrication) come from `copilot-instructions.md`. One rule specific to this file: use a member name, paragraph, step, DD, or line number only when it is visible in the file read; otherwise write `Unknown - To be confirmed`.
```

---

### Change 6 — `traceability.instructions.md` Blocking restatement removal (T4)

**File:** `.github/instructions/traceability.instructions.md`
**Impact:** −1 line
**Reason:** The Blocking/Non-blocking definition at the previous line 119 was verbatim identical to `copilot-instructions.md` line 50. `copilot-instructions.md` is loaded on every request; the restatement here added no information.

**Before** (previous line 119):

```markdown
- `Blocking`: without the item, no Confirmed or Inference conclusion can be reached on an in-scope question. `Non-blocking`: every other item; it only improves confidence or completeness.
```

**After:** Line removed. The remaining three bullets (IBM-supplied members, Category values, Retrieve/Owner handling) are unchanged.

---

## Summary of impact

| File | Before | After | Delta |
|---|---|---|---|
| `.github/copilot-instructions.md` | 104 | 96 | −8 |
| `.github/agents/cobol-analyst.agent.md` | 170 | 125 | −45 |
| `.github/instructions/traceability.instructions.md` | 135 | 130 | −5 |
| **Total** | **409** | **351** | **−58 (−14.2%)** |

Corrected 2026-10-13 (originally 412 → 351, −61): "Before" recounted from git 2ee9f10 with the same method as "After".

## What was deliberately NOT changed (first pass)

- The `Required next:` minimum form code block in `copilot-instructions.md` (lines 38–48) — kept because it supports chat-only answers where `traceability.instructions.md` may not be loaded.
- All five domain checklist files, the per-program/per-job templates, the full provenance table, and the reference blocks — core evidence-gathering content.
- Prompt files (`analyze-change`, `document-program`, `project-analysis`, `revalidate-analysis`, `log-anomaly`) — already lean; each delegates to the agent.
- Domain checklists — loaded only by content marker, lower optimization priority.

---

## 2026-10-07 (follow-up) — project-output.instructions.md

Loaded additionally by `/project-analysis` and `/log-anomaly`. The file is mostly templates and already dense; six safe cuts applied for a modest reduction.

### Change 7 — Drop phase enum duplicate in File set table (T10)

**File:** `.github/instructions/project-output.instructions.md`
**Impact:** 0 lines (shorter row), ~40 characters saved
**Reason:** The File set row for `01_overview.md` enumerated the phase values `(Analysis, Development, Testing, Closed)`. The same enum is the authoritative definition at line 39 (`- Phase: <Analysis | Development | Testing | Closed>`). Removing the parenthetical from the summary row removes duplication.

**Before:**
```markdown
| `01_overview.md` | Title, user description, business objective, scope in/out, functional and technical overview, components, phase (Analysis, Development, Testing, Closed), mode, overall confidence |
```

**After:**
```markdown
| `01_overview.md` | Title, user description, business objective, scope in/out, functional and technical overview, components, phase, mode, overall confidence |
```

---

### Change 8 — Tighten Project root closing constraint (T11)

**File:** `.github/instructions/project-output.instructions.md`
**Impact:** 0 lines, ~60 characters saved
**Reason:** The closing line restated two global rules: "Never write into `.github/`" (canonical in `copilot-instructions.md` Scope) and "Never edit sources" (canonical in `copilot-instructions.md` and `analysis-output.instructions.md`). The project-specific rule — "edit only inside the project root" — is preserved.

**Before:**
```markdown
Never write into `.github/`. Never edit sources. Edit only files inside the project root.
```

**After:**
```markdown
Edit only files inside the project root.
```

---

### Change 9 — Remove redundant Version history pointer (T12)

**File:** `.github/instructions/project-output.instructions.md`
**Impact:** −2 lines (sentence + blank line)
**Reason:** A single-sentence note immediately after the `analysis-index.md additions` template said `Keep the template's Version history section; one entry per run.`. The dedicated `## Version history` section (now at line 126–128) gives the authoritative rule in full. The mid-document pointer was redundant.

**Before** (previous lines 48–52):

````markdown
```

Keep the template's Version history section; one entry per run.

## Required modifications (programs/<MEMBER>.md, jobs/<JOB>.md)
````

**After:**

````markdown
```

## Required modifications (programs/<MEMBER>.md, jobs/<JOB>.md)
````

---

### Change 10 — Drop restated "Never edit sources" in Code snippets (T13)

**File:** `.github/instructions/project-output.instructions.md`
**Impact:** 0 lines, ~25 characters saved
**Reason:** The bullet `- Never edit sources. Snippet status is never beyond \`Proposed\`.` restated a global rule and then added a specific one. The global rule is canonical in `copilot-instructions.md` and the agent's Change control section. Kept the project-specific rule about `Proposed` status.

**Before:**
```markdown
- Never edit sources. Snippet status is never beyond `Proposed`.
```

**After:**
```markdown
- Snippet status never goes beyond `Proposed`.
```

---

### Change 11 — Tighten open-questions navigation (T14)

**File:** `.github/instructions/project-output.instructions.md`
**Impact:** 0 lines, ~70 characters saved
**Reason:** The entire file is the project-mode definition, so "In a project set this file replaces the rule…" is implicitly scoped. The remaining content — Q-nn IDs replacing sequential numbering, re-run reading answers first — is preserved and sharper.

**Before:**
```markdown
Blocking first. In a project set this file replaces the rule "open questions only in Required next", and the Q-nn IDs replace the sequential Required next numbering. On a re-run read user answers here first.
```

**After:**
```markdown
Blocking first. Q-nn IDs replace the sequential Required next numbering. On re-run, read user answers here first.
```

---

### Change 12 — Drop restated "never invent codes or abends" (T15)

**File:** `.github/instructions/project-output.instructions.md`
**Impact:** 0 lines, ~30 characters saved
**Reason:** The Evidence placeholder in the `07_anomalies.md` template restated the no-fabrication rule that is canonical in `copilot-instructions.md` No-fabrication (line 24: "Never invent SQLCODE values, file status values, return codes, abend codes or offsets, log messages, or execution results."). The placeholder still carries the project-specific guidance: use only the user's logs and messages.

**Before:**
```text
Evidence: <only the user's logs and messages; never invent codes or abends>
```

**After:**
```text
Evidence: <only the user's logs and messages>
```

---

## Summary of impact (both passes combined)

| File | Before | After | Delta |
|---|---|---|---|
| `.github/copilot-instructions.md` | 104 | 96 | −8 |
| `.github/agents/cobol-analyst.agent.md` | 170 | 125 | −45 |
| `.github/instructions/traceability.instructions.md` | 135 | 130 | −5 |
| `.github/instructions/project-output.instructions.md` | 130 | 128 | −2 |
| **Total** | **539** | **479** | **−60 (−11.1%)** |

Corrected 2026-10-13 (originally 543 → 479, −64): "Before" recounted from git 2ee9f10.

**Context loaded per invocation (corrected):**
- Every agent/prompt call: `copilot-instructions.md` + `cobol-analyst.agent.md` → 274 → 221 (−53, −19.3%)
- Any call that writes outputs: + `traceability.instructions.md` → 409 → 351 (−58, −14.2%)
- `/project-analysis` and `/log-anomaly`: + `project-output.instructions.md` → 539 → 479 (−60, −11.1%)

## What was deliberately NOT changed (follow-up)

- The six domain-aware templates (`01_overview`, `02_analysis`, `03_implementation_plan`, `04_tasks`, `05_progress`, `06_open_questions`, `07_anomalies`) in `project-output.instructions.md` — each field serves a specific analysis purpose; no safe compression without losing precision.
- The COBOL and JCL fixed-column formatting rules in the Code snippets section — specific technical guidance needed when writing proposals; cannot be dropped or deferred to the domain checklists (which are loaded by marker, not reliably loaded for every project run).
- The severity, status transition, and `Closed` resolution rules in `07_anomalies.md` — each rule is operationally required for anomaly tracking.
- ID stability rules — authoritative definition of REQ-/Q-/TSK-/ANO- numbering lives here; not safely movable.

---

## 2026-10-07 (third pass) — dependency-analysis reuse

Diagnosis from passes 1 and 2: raw source reading dominates per-run cost; instruction-level cuts yielded only ~1% end-to-end savings (Inference, estimate; Not validated in the current environment.). New lever: let the agent reuse an existing analysis file for a dependency instead of re-reading the dependency's full raw source. User constraints: no quality drop; user asked per-dependency.

### Change 13 — Add dependency-reuse step to agent Progressive context gathering (T17)

**File:** `.github/agents/cobol-analyst.agent.md`
**Impact:** +1 workflow step (step 4 inserted; former steps 4–7 renumbered to 5–8)
**Reason:** The agent's workflow had no rule covering the common case of a dependency with an existing analysis file in the workspace. Prior rules handled only re-analyzing the same subject. The new step tells the agent to glob for existing analyses of each dependency, batch-list candidates to the user, and ask whether to reuse each. Reused facts carry `Inference` labels per the existing rule in `copilot-instructions.md` line 13 (facts from earlier analyses are `Inference` at most); re-reading the raw source is still required for direct-impact dependencies, `Confirmed` claims, line-number citations, or suspected staleness.

**Before** (Progressive context gathering, 7 steps):

```markdown
1. Start from the requested change, entry program, job, or named artifact.
2. Identify its direct dependencies: called programs, copybooks, JCL/PROCs, datasets, DB2 objects, VSAM files, CICS resources, MQ queues, interfaces, and configuration.
3. Check which of them exist locally.
4. Read only what is relevant to the question.
5. Record each unresolved dependency.
6. Request missing artifacts through "Required next:", only when they are needed.
7. Expand the dependency graph further only as the evidence requires.
```

**After** (8 steps; new step 4):

```markdown
1. Start from the requested change, entry program, job, or named artifact.
2. Identify its direct dependencies: called programs, copybooks, JCL/PROCs, datasets, DB2 objects, VSAM files, CICS resources, MQ queues, interfaces, and configuration.
3. Check which of them exist locally.
4. For each dependency, check for an existing analysis file in the workspace (`**/programs/<MEMBER>.md`, `**/jobs/<JOB>.md`). If one or more are found, list the candidates to the user — file path, `Last updated`, Overall confidence — and ask in a single batched question which to reuse as `Inference`-level context and which to re-read from raw source. For a reused analysis, cite the file (for example `Inference (from analysis/CR-123/programs/ZZPROG1.md, last updated 2026-09-20)`) and derive dependency facts from it; do not re-read the raw source. Re-read raw source when any of these apply: the dependency is directly impacted by the current scope, a `Confirmed` claim about its internal behavior is needed, a `src:<n>` line citation is required, or the user indicated the prior analysis may be stale.
5. Read only what is relevant to the question.
6. Record each unresolved dependency.
7. Request missing artifacts through "Required next:", only when they are needed.
8. Expand the dependency graph further only as the evidence requires.
```

**Why this is sufficient (no other files changed):**
- All five prompts (`/analyze-change`, `/document-program`, `/revalidate-analysis`, `/project-analysis`, `/log-anomaly`) delegate to the `cobol-analyst` agent — one rule covers every prompt.
- The citation format uses existing conventions (`Inference` + file cite); no new label or template field is needed.
- The per-program template already has `## Called programs` and `## Copybooks` sections that can hold Markdown links to reused analysis files without any template change.
- The existing rule in `copilot-instructions.md` line 13 already requires `Inference` labeling for anything drawn from an earlier analysis; this new step just defines **when** the agent is allowed to use that pathway (user approves per-dependency) instead of re-reading source every time.

### What was deliberately NOT changed

- Prompt files — the delegation pattern makes a single agent change sufficient; adding the rule to each prompt would duplicate it.
- `copilot-instructions.md` — the evidence-labeling rule for earlier analyses already covers the Inference labeling.
- `analysis-output.instructions.md` — the per-program template needs no new field; natural Markdown links in existing sections suffice.
- `traceability.instructions.md` — no new citation format needed; the existing provenance table and reference blocks accommodate the file citation.

### Expected impact

All figures below are Inference (estimates). Not validated in the current environment.

- No savings on fresh-workspace analyses.
- On repeat/related analyses: approximately 5–10K tokens saved per dependency the user chooses to reuse (replaces ~800 lines of raw source with ~100 lines of analysis file).
- Savings compound as the workspace accumulates analyses.
- Analysis quality preserved: user controls each decision; facts carry explicit labels; raw-source re-reads remain the path for `Confirmed` claims.

---

## 2026-10-07 (fourth pass) — trim chat answers

Diagnosis: each prompt's "Final answer" restates in chat what was just written to analysis files; that chat output then becomes input context on the next turn, compounding token cost across the conversation. User chose Balanced trim: keep what the user acts on (files written, Required next, overall confidence) and short at-a-glance signals (mode, counts, conflicts flag); move enumerations to files only.

### Change 14 — Global chat-vs-file rule in Style (T19)

**File:** `.github/copilot-instructions.md`
**Impact:** +1 bullet in the Style section
**Reason:** Anchor the principle at the global level so every prompt and chat response follows the same rule. The prompt-level Final-answer edits (T20–T23) provide the authoritative per-prompt structure.

**Added bullet (between the "shorter answer must never omit" line and "Before answering, check that"):**

```markdown
- Chat answers do not restate what was written to analysis files. Keep in chat only what the user acts on (files written, `Required next:`, overall confidence) and short at-a-glance signals (mode, counts, conflicts flag). Verbose enumerations — reviewed artifacts, full impact classifications, per-item notes, areas for future review — belong in the analysis files, not in chat.
```

---

### Change 15 — analyze-change Final answer 11 → 7 items (T20)

**File:** `.github/prompts/analyze-change.prompt.md`
**Impact:** −4 enumerated items; biggest chat-output saver
**Reason:** The three Directly/Indirectly/Potentially impacted sections, the Reviewed artifacts list, and the Areas for future review section all duplicate content already written to `analysis-index.md`. Collapsing the three impact subsections into a single counts line, and dropping the two file-only sections from chat, trims the chat answer from ~80–200 lines (typical multi-artifact change) to ~20–40 lines.

**Correction (2026-10-13):** not all of it was already in `analysis-index.md`. The index template had no Conflicts or Review areas section, so conflict details and areas for future review could be lost; impact details may also live in `impact.md`. The template gains `## Conflicts` and `## Review areas` on branch `fix/skills-lab`.

**Before** (11 items):
```markdown
1. **Analyzed:** the objective as understood and the scope covered, in two to four lines.
2. **Mode:** full or partial, with the reason.
3. **Reviewed artifacts:** the files read, each with its type.
4. **Files written:** created or updated files in the output root.
5. **Directly impacted:** artifact, reason, label.
6. **Indirectly impacted:** artifact, reason, label.
7. **Potentially impacted:** artifact, reason, label.
8. **Conflicts:** documentation/code conflicts found, or "None found in the reviewed artifacts".
9. **Overall confidence:** label and 0-100 score, with a one-line justification (documentation and code reviewed, dependency completeness, consistency, artifact availability).
10. **Areas for future review.**
11. **`Required next:`** in the full format from [traceability](../instructions/traceability.instructions.md), Blocking first. Omit it only when nothing is missing.
```

**After** (7 items + closing clarifier):
```markdown
1. **Analyzed:** objective and scope, in two to four lines.
2. **Mode:** full or partial, with the reason.
3. **Files written:** created or updated files in the output root.
4. **Impact:** counts in one line — for example `3 direct, 5 indirect, 2 potential (details in analysis-index.md)`.
5. **Conflicts:** count or "None found" (details in `analysis-index.md`).
6. **Overall confidence:** label and 0-100 score, with a one-line justification.
7. **`Required next:`** in the full format from [traceability](../instructions/traceability.instructions.md), Blocking first. Omit it only when nothing is missing.

Reviewed-artifact list, full per-artifact impact entries, and areas for future review live in `analysis-index.md`; do not restate them in chat.
```

---

### Change 16 — document-program Dependencies to counts (T21)

**File:** `.github/prompts/document-program.prompt.md`
**Impact:** Dependencies step compressed; unavailable ones still named (they feed `Required next:`)
**Reason:** The full list of dependencies with per-item labels is in `programs/<MEMBER>.md`. Chat needs the aggregate shape (how many found vs missing) and the specific unavailable ones (which the user retrieves).

**Before** (step 3):
```markdown
3. **Dependencies:** found locally vs not available, each with a label.
```

**After** (step 3 + closing clarifier):
```markdown
3. **Dependencies:** counts in one line — for example `6 found locally, 2 not available` (details in the file). List each not-available dependency with its label; those feed `Required next:`.

(…steps 4 and 5 unchanged…)

The full dependency list and per-dependency labels live in the program/job file; do not restate them in chat.
```

---

### Change 17 — project-analysis Inputs and Impact to counts (T22)

**File:** `.github/prompts/project-analysis.prompt.md`
**Impact:** Same pattern as `/analyze-change`; the Project set is where the full lists live.
**Reason:** `/project-analysis` writes `02_analysis.md` with the complete Sources table, requirements register, and per-impact-class entries, plus `01_overview.md` with the full inputs picture. Chat only needs totals.

**Before** (steps 3 and 5):
```markdown
3. **Inputs:** documents read (inside and outside `documents/`), documents not analyzed, and sources read with their type and location (local or Zowe folder).
...
5. **Impact:** direct, indirect, and potential artifacts, each with reason and label.
```

**After** (steps 3 and 5 + closing clarifier):
```markdown
3. **Inputs:** counts in one line — for example `4 documents read, 1 not analyzed; 12 sources read (local), 3 sources read (Zowe)` (full list in `02_analysis.md` Sources).
...
5. **Impact:** counts in one line — for example `8 direct, 4 indirect, 2 potential (details in 02_analysis.md)`.

Per-document and per-artifact detail lives in `01_overview.md`, `02_analysis.md`, and the per-artifact files; do not restate them in chat.
```

---

### Change 18 — revalidate-analysis Inputs compared trim (T23)

**File:** `.github/prompts/revalidate-analysis.prompt.md`
**Impact:** Minor; the Sources table in the index already holds the full list.
**Reason:** On re-validation only the sources whose version or date changed are action-relevant. The rest add length without new information.

**Before** (step 1):
```markdown
1. **Inputs compared:** sources re-read, with the version or date differences found.
```

**After** (step 1):
```markdown
1. **Inputs compared:** count of sources re-read; name only those whose version or date changed since the last entry (the rest live in the Sources table).
```

---

## Summary of impact (fourth pass)

All figures below are Inference (estimates). Not validated in the current environment.

- `/analyze-change` chat length (typical multi-artifact run): ~80–200 lines → ~20–40 lines. Per-turn savings: ~1500–3000 tokens.
- `/project-analysis`: similar magnitude.
- `/document-program`, `/revalidate-analysis`: smaller but consistent savings.
- Multi-turn effect: chat output becomes input context on subsequent turns; trimmed chat compounds across a conversation.
- No analysis-quality change intended: enumerations are meant to stay in the files (Inference; see the Change 15 correction for the Conflicts and Review areas gap).

### What was deliberately NOT changed (fourth pass)

- `/log-anomaly` Final answer — already a single compact line.
- `.github/agents/cobol-analyst.agent.md` — the Writing outputs section already says "answer simple questions in chat only"; the global rule in Style and the prompt-level structures cover the rest.
- The per-program and per-set templates in `analysis-output.instructions.md` and `project-output.instructions.md` — the files still hold everything that was moved out of chat.
- Evidence labels, Required next format, Confidence rules — unchanged semantics.

---

## 2026-10-08 (fifth pass) — French response for French requests

Bilingual team (English and French speakers). The repo had a strict English-only rule; new behavior: default English, but when the request is in French, respond entirely in French — chat, file content, section headings, fixed labels, phrases. User chose full translation (labels included) to maximize naturalness. A canonical translation table prevents label drift across runs.

### Change 19 — French exception in copilot-instructions.md Scope (T25)

**File:** `.github/copilot-instructions.md`
**Impact:** 1 line → 1 longer line in the Scope section
**Reason:** The prior rule (`Answer in English, even when code, comments, or documents are in another language.`) was absolute. Changed to a default-plus-exception rule that triggers only when the request is in French, and routes the agent to the canonical translation table.

**Before:**
```markdown
- Answer in English, even when code, comments, or documents are in another language.
```

**After:**
```markdown
- Answer in English by default. Exception: when the user's request is written in French, respond entirely in French — chat answer, file content, section headings, findings, and fixed labels/phrases (`Confirmed`, `Inference`, `Unknown`, `Required next:`, `To be confirmed`, status terms, severity, impact classes, mode). Read the canonical translation table in [french.instructions.md](instructions/french.instructions.md) once per French request and apply it exactly; do not improvise alternatives. Keep code identifiers (PROGRAM-ID, paragraph names, DD names, dataset names, SQL object names) as they appear in the source. For mixed-language requests, pick the primary language of the user's text.
```

### Change 20 — Canonical French translation table (T26)

**File (new):** `.github/instructions/french.instructions.md` (~110 lines)
**Impact:** +1 instruction file, loaded on demand only when the agent is responding to a French request
**Reason:** Without a canonical table, the agent would drift between synonyms across runs (e.g., `Inférence` vs `Déduction`, `Revu` vs `Examiné`, `Clos` vs `Fermé`), making French analyses inconsistent with each other and hard to cross-reference. The file is deliberately **not** attached via `applyTo`, so it costs zero tokens on English requests and loads only when the Scope rule tells the agent to consult it.

**Content categories:**
- Evidence labels (`Confirmed` → `Confirmé`, `Inference` → `Inférence`, `Unknown` → `Inconnu`, with their modifiers)
- Fixed phrases (`Required next:` → `Prochaines étapes requises :`, `To be confirmed` → `À confirmer`, `Not validated in the current environment.` → `Non validé dans l'environnement actuel.`, etc.)
- Status terms (`Implemented`, `Reviewed`, `Compiled`, `Tested`, `Production validated`)
- Impact classes (direct, indirect, potentiel), modes (complet / partiel)
- Priority (Bloquant / Non bloquant / Majeur / Mineur / Cosmétique)
- Confidence bands (très faible → très élevé)
- Finding fields, Required-next categories, anomaly status
- Project-set labels and section headings (01–07 and per-program/per-job)
- Dates (YYYY-MM-DD) and IDs (REQ-, Q-, TSK-, ANO-) stay unchanged

### Impact

Inference (expected behavior). Not validated in the current environment. The French rule itself is superseded on branch `fix/skills-lab`: analysis files stay English and only chat prose follows French.

- English requests: zero change — the new file is not auto-attached; the Scope rule's exception branch does not trigger.
- French requests: full-French output (chat + files + headings + labels); terminology is consistent across runs because the agent reads the same canonical table.
- Minor one-time overhead on French requests: the agent reads `french.instructions.md` once (~110 lines, loaded on demand per the Scope rule).

### What was deliberately NOT changed (fifth pass)

- `.github/agents/cobol-analyst.agent.md` — the agent follows `copilot-instructions.md` automatically; no agent-level duplication needed.
- Prompt files — all five delegate to the agent; the rule applies through the agent.
- Code identifiers (PROGRAM-ID, paragraph names, DD names, dataset names) stay as in the source regardless of language — they are not prose.
- COBOL/JCL/DB2/VSAM/CICS/MQ technical verbs (EXEC SQL, PERFORM, MQOPEN, …) stay in English — they are source-code constructs.
- Date and ID formats (YYYY-MM-DD, REQ-nn, Q-nn, TSK-nn, ANO-nnn) stay unchanged.
