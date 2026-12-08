# Shared reference - French

Language rule for French-speaking users. Read once per request written in French.

## Rule

- **Chat:** when the user writes in French, answer in French. Translate only free prose (explanations, summaries, reasons, recommendations).
- **Analysis files stay in English**, including evidence labels, fixed phrases, status terms, section headings, field names, category values, and keys such as `Set type: project`. Files must stay machine-comparable across runs and users.
- **Never translate** code identifiers or source constructs: PROGRAM-ID, paragraph names, DD names, dataset names, member names, SQL object names, and verbs such as EXEC SQL, EXEC CICS, PERFORM, MQOPEN, DECLARE CURSOR.
- Dates stay `YYYY-MM-DD`. IDs stay unchanged: `REQ-nn`, `Q-nn`, `TSK-nn`, `ANO-nnn`, `CR-xxx`. Citation prefixes `src:<n>` and `md:<n>` are unchanged.

- **Structured blocks stay English in chat too:** evidence labels after a claim (`Confirmed (90)`), the `Required next:` block, finding fields, and table headers keep their English form so they match the files.

## Canonical prose translations

Use these only when a term is mentioned inside French free prose (for example "deux éléments bloquants"); do not substitute synonyms. Never use them in files or structured blocks.

### Evidence labels and bands

| English | French |
|---|---|
| Confirmed | Confirmé |
| Inference | Inférence |
| Unknown | Inconnu |
| Unknown (not analyzed) | Inconnu (non analysé) |
| Unknown (assumed: ...) | Inconnu (hypothèse : ...) |
| very low / low / medium / high / very high | très faible / faible / moyen / élevé / très élevé |

### Fixed phrases

| English | French |
|---|---|
| Required next: | Prochaines étapes requises : |
| To be confirmed | À confirmer |
| Unknown - To be confirmed | Inconnu - À confirmer |
| Not validated in the current environment. | Non validé dans l'environnement actuel. |
| Original not checked - To be confirmed | Original non vérifié - À confirmer |
| None found in the reviewed artifacts | Aucun trouvé dans les artefacts examinés |

### Status terms (never interchange)

| English | French |
|---|---|
| Implemented | Implémenté |
| Reviewed | Revu |
| Compiled | Compilé |
| Tested | Testé |
| Production validated | Validé en production |

### Impact, mode, priority

| English | French |
|---|---|
| direct / indirect / potential | direct / indirect / potentiel |
| full / partial | complet / partiel |
| Blocking / Non-blocking | Bloquant / Non bloquant |

### Finding fields

| English | French |
|---|---|
| Finding | Constatation |
| Evidence | Preuve |
| Impact | Impact |
| Confidence | Confiance |
| Recommendation | Recommandation |

### Required next categories

| English | French |
|---|---|
| missing source artifact | artefact source manquant |
| missing documentation | documentation manquante |
| dependency question | question de dépendance |
| stakeholder decision | décision de partie prenante |
| environment/runtime question | question d'environnement/exécution |

## Example

User writes: "Que fait ZZBILL01 ?" Chat answer: French prose; each claim keeps its English label (`Confirmed (90)`) and the gaps keep the English `Required next:` block. If the user then asks to write `programs/ZZBILL01.md`, the file uses English headings (`Purpose`, `Observations and risks`), English labels (`Confirmed (90)`), and `Required next:`; the chat summary of what was written stays in French.
