# CR-SYN-001: Extend customer status code to 2 characters

> **SYNTHETIC.** Made-up change request for local testing (T-018, D-010).

| Field | Value |
|---|---|
| Requested by | Customer Operations (synthetic) |
| Date | 2026-10-05 |
| Priority | Medium |

## Request

Extend the customer status code from 1 character to 2 characters, so that new statuses can be added later (for example `SD` = suspended for debt, `SF` = suspended for fraud). Existing values `A`, `S`, and `C` must keep their meaning; they become `A `, `S `, and `C ` (padded with a space) unless the analysis recommends otherwise.

## Ask

Before any development, produce an impact analysis: which programs, copybooks, JCL, datasets, DB2 objects, and online resources are affected (direct, indirect, potential), what is still missing, and what must be tested.
