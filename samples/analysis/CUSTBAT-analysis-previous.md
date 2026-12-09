# CUSTBAT: Technical Analysis (previous version)

> **SYNTHETIC.** Made-up sample for local testing; not real system documentation.

| Field | Value |
|---|---|
| Analysed | 2026-03-02 |
| Inputs | CUSTBAT, CUSTREC, CUSTJOB, functional spec v1.3 |

## Findings

1. CUSTBAT reads the daily transaction file (DD CUSTIN) using the CUSTREC layout and calls CUSTVAL and CUSTDB2 for each record.
2. CUSTBAT writes an audit record for every status change to DD AUDITOUT (dataset SYN.CUST.AUDIT.LOG).
3. CUSTDB2 rejects any update of a closed customer (status `C`), as required by BR-02.
4. The customer status is `PIC X(01)` in CUSTREC and `CHAR(1)` in DB2 table SYNCUST.CUSTOMER.
5. The online inquiry CUSTINQ is read-only, as stated in BR-03.
6. The report is printed by step STEP030 of CUSTJOB.
