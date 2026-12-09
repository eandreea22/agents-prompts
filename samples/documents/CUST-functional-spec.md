# Customer Status Maintenance: Functional Specification

> **SYNTHETIC.** Made-up business document for local testing (T-018, D-010). Not a real or production specification.

| Field | Value |
|---|---|
| Application | Customer Status Maintenance (synthetic) |
| Version | 1.3 |
| Date | 2025-11-14 |

## Scope

Daily batch update of customer status from the daily transaction file, and an online inquiry for customer service operators.

## Business rules

| ID | Rule |
|---|---|
| BR-01 | A customer status is one of: `A` (active), `S` (suspended), `C` (closed). |
| BR-02 | A closed customer (`C`) must never be reactivated. A batch transaction that changes a closed customer to another status must be rejected and shown as rejected on the daily report. |
| BR-03 | The online inquiry (transaction CINQ) is strictly read-only. Operators cannot change customer data online; all status changes go through the daily batch. |
| BR-04 | The daily report lists, for each transaction, the customer ID, the old and new status, and the result. |

## Components

- Batch job CUSTJOB runs program CUSTBAT.
- Online transaction CINQ runs program CUSTINQ.
