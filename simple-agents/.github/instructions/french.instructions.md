---
description: 'French language rule (French chat, English files) and canonical prose glossary. Read once per French-language request.'
---
# French language rule

## Rule

- **Chat:** when the user writes in French, answer in French. Translate only free prose (explanations, summaries, reasons, recommendations).
- **Analysis files stay in English**, including evidence labels, fixed phrases, status terms, section headings, field names, category values, and keys such as `Set type: project`, `Phase`, `Last updated`, and `Overall confidence`. Files must stay machine-comparable across runs and users.
- **Structured blocks stay English in chat too:** evidence labels after a claim (`Confirmed (90)`), the `Required next:` block, finding fields, fixed phrases, and table headers keep their English form so they match the files.
- **Never translate** code identifiers or source constructs: PROGRAM-ID, paragraph names, DD names, dataset names, member names, SQL object names, and verbs such as EXEC SQL, EXEC CICS, PERFORM, MQOPEN, DECLARE CURSOR.
- Dates stay `YYYY-MM-DD`. IDs stay unchanged: `REQ-nn`, `Q-nn`, `TSK-nn`, `ANO-nnn`, `CR-xxx`. Citation prefixes `src:<n>` and `md:<n>` are unchanged.

## Canonical prose glossary

Use these only when a term is mentioned inside French free prose (for example "deux éléments bloquants"); do not substitute synonyms. Never use them in files or structured blocks.

## Evidence labels

| English | French |
|---|---|
| Confirmed | Confirmé |
| Inference | Inférence |
| Unknown | Inconnu |
| Unknown (not analyzed) | Inconnu (non analysé) |
| Unknown (assumed: ...) | Inconnu (hypothèse : ...) |

## Fixed phrases

| English | French |
|---|---|
| Required next: | Prochaines étapes requises : |
| To be confirmed | À confirmer |
| Unknown - To be confirmed | Inconnu - À confirmer |
| Not validated in the current environment. | Non validé dans l'environnement actuel. |
| Original not checked - To be confirmed | Original non vérifié - À confirmer |
| None found in the reviewed artifacts | Aucun trouvé dans les artefacts examinés |
| reported by user YYYY-MM-DD | signalé par l'utilisateur YYYY-MM-DD |

## Status terms (never interchange)

| English | French |
|---|---|
| Implemented | Implémenté |
| Reviewed | Revu |
| Compiled | Compilé |
| Tested | Testé |
| Production validated | Validé en production |

## Impact classes

| English | French |
|---|---|
| direct | direct |
| indirect | indirect |
| potential | potentiel |

## Modes

| English | French |
|---|---|
| full | complet |
| partial | partiel |

## Priority (Required next and anomaly severity)

| English | French |
|---|---|
| Blocking | Bloquant |
| Non-blocking | Non bloquant |
| Major | Majeur |
| Minor | Mineur |
| Cosmetic | Cosmétique |

## Confidence bands

| English | French |
|---|---|
| very low | très faible |
| low | faible |
| medium | moyen |
| high | élevé |
| very high | très élevé |

## Finding fields

| English | French |
|---|---|
| Finding | Constatation |
| Evidence | Preuve |
| Impact | Impact |
| Confidence | Confiance |
| Recommendation | Recommandation |

## Required next categories

| English | French |
|---|---|
| missing source artifact | artefact source manquant |
| missing documentation | documentation manquante |
| dependency question | question de dépendance |
| stakeholder decision | décision de partie prenante |
| environment/runtime question | question d'environnement/exécution |

## Anomaly status

| English | French |
|---|---|
| New | Nouveau |
| Analyzing | En analyse |
| Fix proposed | Correction proposée |
| Awaiting retest | En attente de retest |
| Closed | Clos |
| Rejected | Rejeté |

## Example

User writes: "Que fait ZZBILL01 ?" Chat answer: French prose; each claim keeps its English label (`Confirmed (90)`) and the gaps keep the English `Required next:` block. If the user then asks to write `programs/ZZBILL01.md`, the file uses English headings (`Purpose`, `Observations and risks`), English labels (`Confirmed (90)`), and `Required next:`; the chat summary of what was written stays in French.
