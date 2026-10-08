---
description: 'Canonical French translations for fixed labels, phrases, status terms, section headings, and category values. Read once per French-language request; apply exactly, do not improvise.'
---
# French translation table

Apply these translations exactly when responding in French (rule in `copilot-instructions.md`). Do not substitute synonyms. Keep code identifiers (PROGRAM-ID, paragraph names, DD names, dataset names, SQL object names, EXEC SQL/CICS verbs) as they appear in the source.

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

## Project set labels

| English | French |
|---|---|
| Set type: project | Type d'ensemble : projet |
| Phase: Analysis | Phase : Analyse |
| Phase: Development | Phase : Développement |
| Phase: Testing | Phase : Test |
| Phase: Closed | Phase : Clos |
| Open anomalies | Anomalies ouvertes |
| Last updated | Dernière mise à jour |
| Overall confidence | Confiance globale |

## Section headings (analysis-index.md and per-program/per-job files)

| English | French |
|---|---|
| Request and scope | Demande et périmètre |
| Mode and status | Mode et statut |
| Summary | Résumé |
| Impact classification | Classification d'impact |
| Findings | Constatations |
| Sources | Sources |
| Traceability | Traçabilité |
| Required next | Prochaines étapes requises |
| Version history | Historique des versions |
| Purpose | Objectif |
| Role in the analyzed scope | Rôle dans le périmètre analysé |
| Inputs | Entrées |
| Outputs | Sorties |
| Called programs | Programmes appelés |
| Calling programs | Programmes appelants |
| Copybooks | Copybooks |
| Files, tables, and interfaces | Fichiers, tables et interfaces |
| Main processing flow | Flux de traitement principal |
| Key sections and paragraphs | Sections et paragraphes clés |
| Observations and risks | Observations et risques |
| Missing dependencies | Dépendances manquantes |
| Evidence | Preuves |
| Review areas | Points à revoir |
| Required modifications | Modifications requises |

## Project set section headings (01–07)

| English | French |
|---|---|
| Overview | Vue d'ensemble |
| Analysis | Analyse |
| Implementation plan | Plan d'implémentation |
| Tasks | Tâches |
| Progress | Avancement |
| Open questions | Questions ouvertes |
| Anomalies | Anomalies |

## Rules

- Dates stay in ISO form `YYYY-MM-DD` in both languages.
- IDs stay unchanged: `REQ-nn`, `Q-nn`, `TSK-nn`, `ANO-nnn`, `CR-xxx`.
- COBOL/JCL/DB2/VSAM/CICS/MQ technical verbs (EXEC SQL, EXEC CICS, PERFORM, MQOPEN, DECLARE CURSOR, etc.) stay in English; they are source-code constructs, not prose.
- Dataset names, member names, paragraph names, DD names stay as in the source.
- The citation prefixes `src:<n>` and `md:<n>` are unchanged.
