# Traceability: CR-SYN-001

> SIMULATED OUTPUT (T-020 dry run). Not output of a real GitHub Copilot run.

| Req | Document | Program | Copybook | Data (DB2/VSAM/dataset) | Interface (CICS/MQ) | JCL/PROC | Task | Label (confidence) | Evidence / gap |
|---|---|---|---|---|---|---|---|---|---|
| CR-SYN-001 | documents/change-request.md; spec BR-01 | CUSTBAT | CUSTREC | SYN.CUST.DAILY.TRANS (CUSTIN) | - | CUSTJOB / STEP010 / DD CUSTIN | Unknown | Confirmed | CUSTBAT.md md:25, md:34; CUSTJOB.md md:27 |
| CR-SYN-001 | spec BR-04 | CUSTBAT | - | SYN.CUST.DAILY.REPORT (RPTOUT) | - | CUSTJOB / STEP010 / DD RPTOUT; STEP020 | Unknown | Confirmed | CUSTBAT.md md:63-65; CUSTJOB.md md:28, md:38 |
| CR-SYN-001 | spec BR-01, BR-02 | CUSTDB2 | DCLCUST | SYNCUST.CUSTOMER.CUST_STATUS | - | CUSTJOB / STEP010 (IKJEFT01, PLAN CUSTPLAN) | Unknown | Confirmed | CUSTDB2.md md:55-74; DCLCUST.md md:24 |
| CR-SYN-001 | - | CUSTBAT -> CUSTDB2 | - (hand-coded parameter area) | - | - | - | Unknown | Confirmed | CUSTBAT.md md:51-58; CUSTDB2.md md:31-37 |
| CR-SYN-001 | spec BR-03 | CUSTINQ | CUSTREC | CICS file CUSTMST | CICS transaction CINQ (spec and program comment) | - | Unknown | Confirmed | CUSTINQ.md md:17, md:63, md:81-82 |
| CR-SYN-001 | - | CUSTINQ | CUSTREC | SYN.CUST.MASTER.KSDS | CICS file CUSTMST | CUSTVDEF / STEP010 | Unknown | Inference (65) | Mapping CUSTMST -> dataset not visible; KEYS(8 0) RECORDSIZE(80 80) match CUSTREC |
| CR-SYN-001 | spec BR-02 | CUSTVAL | CUSTREC (passed) | Unknown | - | - | Unknown | Unknown | Not in workspace; Required next 1 |
| CR-SYN-001 | - | Unknown | - | SYN.CUST.AUDIT.LOG (AUDITOUT) | - | CUSTJOB / STEP010 / DD AUDITOUT | Unknown | Unknown | No SELECT in CUSTBAT; Required next 6 |
| CR-SYN-001 | - | Unknown (producer) | CUSTREC | SYN.CUST.DAILY.TRANS | - | Unknown | Unknown | Unknown | Upstream not visible; Required next 5 |
| CR-SYN-001 | - | CUSTBAT, CUSTDB2 | DCLCUST | Plan CUSTPLAN | - | CUSTJOB / STEP010 SYSTSIN | Unknown | Confirmed (plan name); Unknown (packages) | CUSTJOB.md md:35; Required next 7 |
| CR-SYN-001 | - | Unknown | - | SYNCUST.CUSTOMER DDL | - | - | Unknown | Unknown | Required next 3 |

Tasks are Unknown: no task breakdown was requested.
