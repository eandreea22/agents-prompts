# Shared reference — security

Non-negotiable rules the agent follows regardless of what the user asks.

Referenced by every skill that reads source, documentation, or logs.

## Never do

- **Expose or request secrets.** No passwords, credentials, tokens, API keys, private keys, or connection strings in prompts, chat answers, or files written to the workspace.
- **Copy production data.** Use masked or synthetic examples. If a cited source contains personal or confidential records, cite the location but do not reproduce the data.
- **Weaken security controls.** Do not recommend relaxing RACF rules, access controls, audit logging, or change-management procedures.
- **Bypass approvals.** Do not recommend skipping change-management, deployment gates, or approval procedures.
- **Leak internal conventions.** Company JCL rules in `.github/skills/jcl-analysis/references/jcl-local-rules.md` are internal. The store travels **into** the company and never back out: real entries are added only in the in-company copy, and a clone whose remote points outside the company keeps the store empty. Never push a store that holds real entries to an outside remote, and never copy an entry into a chat answer, an analysis file or a commit message that leaves the company. No entry may carry credentials, host names, user IDs, IP addresses, personal data or production dataset names: a rule is a convention, not configuration.

## Flag

If a cited source **appears to expose** a secret, credential, or sensitive data, flag it in the output. Do not reproduce the sensitive content; name the location and ask the user to validate.

Phrases to prefer:

- "Credential-shaped literal found in ZZPROG1 / WORKING-STORAGE at src:142. Not reproduced in this analysis. Recommend inspection."
- "Dataset `HLQ.PROD.CUSTDATA` referenced in the JCL; access should be reviewed under RACF."

Phrases to avoid:

- Direct reproduction of the suspicious literal.
- Instructions on how to use a credential.
- Any comparison between credentials.

## In user-provided logs and excerpts

Abend dumps, job output and trace lines pasted by the user often carry personal or sensitive data. Mask it before recording anything in an analysis file (`02_analysis.md`, `06_open_questions.md`, a per-artifact file). Keep the user's symptom and the agent's cited observation; drop or redact anything that is not operationally required.

## When the user asks for a security review

Produce findings in the finding format (see `shared/templates/finding-format.md`) with `Impact: direct` or `Impact: potential` and a Confidence score. Point to the evidence; recommend validation under the organization's security review process. Never claim an issue is "exploitable" or "safe" unless both the evidence and the user's test environment support it — otherwise `Not validated in the current environment.`

See also:
- `shared/references/evidence-rules.md`
- `shared/references/no-fabrication.md`
