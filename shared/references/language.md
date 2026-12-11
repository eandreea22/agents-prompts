# Shared reference - Language

Vocabulary and one worked example for writing narrative prose in the stated task language. Read it when the task language is not English.

## Where the rule lives

The governing rule is the `## Task language` block in `.github/copilot-instructions.md`. This file adds vocabulary only and never overrides it.

## Scope, in short

- **In the task language:** chat answers and explanations, and narrative prose inside generated files - objective and scope prose, flow and behaviour descriptions, summaries, finding sentences, the values of `Reason:`, `Needed to determine:` and `Recommendation:`, confidence justifications, and comments added to files.
- **Always English:** everything a later run or another reader matches on - section headings (single exception: the six section headings of `ctd.md`, per `.github/skills/documentation-generation/references/ctd-rules.md`), table headers, field names and keys, the label vocabulary and its bands, fixed phrases, status terms, impact classes, `Blocking` / `Non-blocking`, `Category:` and `Type:` values, `Status` / `Answer` / `Date`, reference-block keys, `src:` / `md:` prefixes, ID prefixes, `YYYY-MM-DD`, file and folder names, and the markers `Set type:`, `Mode:`, `Phase:`, `Language:`, `Writes files:`, `Required next:`, `Suggested next:`. This is the full list; the governing rule is in the core file above. Translating any of it breaks detection and cross-run comparison.
- **Never translated:** code identifiers and source constructs - PROGRAM-ID, paragraph names, DD names, dataset and member names, SQL object names, and verbs such as `EXEC SQL`, `EXEC CICS`, `PERFORM`, `MQOPEN`, `DECLARE CURSOR` - and quoted source lines, which are reproduced exactly. Excerpts quoted from application documents are also never translated: they stay in the document's language, which may differ from the task language. The stated fields `Document language:` and `Document use:` are markers like `Language:`, and the ID prefixes `DOC-`, `CE-` and `CON-` stay English.

## French glossary for narrative prose

Domain vocabulary for prose sentences only. Use these words rather than synonyms so French prose stays consistent between runs. No entry here may be used as a heading, a key, a label, a status term or a field value.

| English | French |
|---|---|
| program | programme |
| copybook | copybook |
| job / job step | job / étape de job |
| procedure | procédure |
| paragraph | paragraphe |
| dataset / member | dataset / membre |
| record | enregistrement |
| field | zone |
| cursor | curseur |
| queue | file d'attente |
| batch / online | batch / transactionnel |
| caller / called program | appelant / programme appelé |
| read / write / update | lecture / écriture / mise à jour |
| return code | code retour |
| error handling | gestion des erreurs |
| scope | périmètre |
| dependency | dépendance |
| source artifact | artefact source |
| open question | question ouverte |
| requirement | exigence |
| assumption | hypothèse |
| gap | manque |

## Worked example

French prose under an English heading, with every marker left in English:

```text
## Observations and risks

Le programme ZZBILL01 lit le fichier d'entrée CUSTFILE puis appelle ZZRATE02 pour le
calcul du tarif. Le traitement des codes retour de cet appel n'est pas visible dans la
source fournie - Confirmed (90) pour la lecture, Unknown pour le code retour.
Recommendation: tracer le code retour de ZZRATE02 avant la mise en production.
Not validated in the current environment.

Required next:

Blocking
1. COBOL: ZZRATE02
   Category: missing source artifact
   Reason: appelé depuis ZZBILL01 / 2100-CALC-AMOUNT
   Needed to determine: comportement du calcul de tarif et des codes retour
   Retrieve: Unknown - To be confirmed
   Owner: developer
```

English in that block: the heading, `Confirmed (90)`, `Unknown`, `Recommendation:`, `Not validated in the current environment.`, `Required next:`, `Blocking`, the `Type` value `COBOL`, the `Category:` value, the field names `Reason:` / `Needed to determine:` / `Retrieve:` / `Owner:`, the `Owner` value and `Unknown - To be confirmed`. French: the sentences and the values of `Reason:` and `Needed to determine:`.
