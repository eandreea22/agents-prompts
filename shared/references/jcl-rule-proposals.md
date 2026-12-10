# Shared reference - JCL rule proposals

How a company JCL rule is proposed, confirmed and stored. Read when `jcl-analysis` meets a
convention that is not IBM or vendor behaviour, or when the user confirms or rejects a rule.

The store is `.github/skills/jcl-analysis/references/jcl-local-rules.md`. Vendor and IBM
semantics stay in `.github/skills/jcl-analysis/references/jcl-rules.md` and are never mixed in.

## What is a rule here

A company convention about JCL: utilities, file definitions and attributes, dataset naming and
handling, job structure, execution parameters, internal processing standards. An IBM or vendor
behaviour is not a rule: it belongs in `jcl-rules.md`. A one-off choice in one job is not a
rule either; it is an observation.

## Status model

| Status | Meaning | May guide analysis |
|---|---|---|
| `Proposed` | Observed and written down, not yet confirmed by the user | No |
| `Validated` | Confirmed by the user, by ID | Yes |
| `Rejected` | The user said it is not a rule. Kept so it is not proposed again | No |
| `Superseded` | Replaced by a newer entry, which names it in `Supersedes` | No |
| `Stale` | Past its `Review-by` date and not re-confirmed | No |

Only `Validated` entries guide analysis. Everything else is reported, never applied.

## Entry fields

Mandatory on every entry: `ID`, `Category`, `Status`, `Rule`, `Rationale`, `Source`,
`Validated-by`, `Validated-on`, `Scope`, `History`. Optional: `Example`, `Supersedes`,
`Superseded-by`, `Conflicts-with`, `Review-by`.

- `ID`: `JCLR-<CAT>-nnn`, never renumbered, reused or deleted. Categories and prefixes are
  listed in the store file.
- `Source`: where it was observed, as citations (`JCL:` member and line), or the name of the
  document or person that stated it. Never empty, never "general knowledge".
- `Validated-by` and `Validated-on`: the person who confirmed it and the date, `YYYY-MM-DD`.
  On a `Proposed` entry both are `To be confirmed`.
- `Scope`: where the rule holds (an application, a library, a job class, all batch). A rule
  without a stated scope is over-general: ask.
- `History`: append-only, one line per change: `YYYY-MM-DD - <what changed> - <who>`.

## Evidence bar for proposing

Propose only when at least one holds:

- the convention appears in **two or more independent members** (copies of one member do not
  count), or
- **a named authoritative document or statement** says so.

Otherwise report it as an observation under the findings and do not propose it. Always state
the occurrence count and the search coverage behind it.

## The proposal block

One block per candidate, in the chat answer, after the findings:

```text
Proposed rule: JCLR-<CAT>-nnn (next free number in the category)
Category: <category>
Observed: "<the text as it appears>" - <JCL: MEMBER, line n> (+ each further citation)
Occurrences: <count> in <members searched>; coverage: <folders searched>
Rule: <one sentence, imperative>
Rationale: <why it matters; what breaks without it>
Scope: <where it holds, or "To be confirmed">
Existing entries: <matching or conflicting IDs, or "none found in <category>">
Label: Proposal - Not validated in the current environment.
To store it: reply "Confirm rule JCLR-<CAT>-nnn", or paste the template entry yourself.
To refuse it: reply "Reject rule JCLR-<CAT>-nnn".
```

Never emit a proposal block for a behaviour already in `jcl-rules.md`.

## Confirming: two paths, same result

The user chooses. Both end with one new entry in the store and nothing else changed.

1. **The user applies it.** Copy the template entry from the store file, fill it in, paste it
   under the category heading. No skill touches the file.
2. **The AI applies it.** The user replies `Confirm rule <ID>`. That is an explicit write
   request, so `documentation-generation` appends the entry, per its own guard and the narrow
   exception in `.github/skills/documentation-generation/SKILL.md`. It appends one entry and
   changes nothing else in the file.

`Confirm rule <ID>` is the only phrase that validates a rule. "Yes", "ok", "correct" and
silence do not: ask for the phrase. A confirmation names exactly one ID; confirming a list
means confirming each ID.

On `Reject rule <ID>` the entry is stored with `Status: Rejected`, so the same candidate is not
proposed again. Every mandatory field is still filled, with the meaning shifted: `Rule` holds
the candidate as it was proposed, `Rationale` holds the reason it was refused, and
`Validated-by` and `Validated-on` record who refused it and when. A `Rejected` entry never
guides analysis.

## Conflicts and supersedes

- Before proposing, search the store for the same subject. Report every matching ID.
- **Conflict** (an existing `Validated` entry says something incompatible): report both IDs
  side by side, state that they conflict, and stop. Never pick a winner, never overwrite, and
  never apply either until the user resolves it.
- A `Validated` entry is **never edited**. A change is a new entry whose `Supersedes` names
  the old ID; the old entry becomes `Status: Superseded` with `Superseded-by` set.
- Past `Review-by`: treat the entry as `Stale`, do not apply it, and report it for
  re-confirmation.

## Labels

- A `Validated` company rule supports **`Inference` at most, never `Confirmed`**. Confirmed
  means read in the analysed source this run; a rules file is documentation, however trusted.
  Cite the rule ID as the reason for the Inference.
- A `Proposed` entry supports `Unknown`, or `Inference` at most 40, and always carries
  `Proposal - Not validated in the current environment.`
- A rule that is not in the store is not a rule. Never invent one, never infer a company
  convention from a single job, and never state a convention as fact because it looks standard.
