# CUSTJOB

> **SYNTHETIC STAND-IN.** Hand-made for local testing (T-018). This is NOT output of the corporate source-to-Markdown converter, whose real format is Unknown (D-006, D-010). The authoritative source is `../programs/CUSTJOB.jcl`.

| Field | Value |
|---|---|
| Member | CUSTJOB |
| Type | JCL (job) |
| Library (synthetic) | SYN.CUST.JCL(CUSTJOB) |
| Source file | ../programs/CUSTJOB.jcl |

```jcl
//CUSTJOB  JOB (SYNACCT),'SYNTHETIC SAMPLE',CLASS=A,MSGCLASS=X,
//             NOTIFY=&SYSUID
//*-------------------------------------------------------------------
//* SYNTHETIC SAMPLE - NOT A REAL OR PRODUCTION JOB.
//* DAILY CUSTOMER STATUS UPDATE.
//* STEP010 : RUN CUSTBAT UNDER TSO BATCH (IKJEFT01) AGAINST DB2 DSYN.
//* STEP020 : PRINT THE DAILY REPORT IF STEP010 RC <= 4.
//*-------------------------------------------------------------------
//STEP010  EXEC PGM=IKJEFT01,DYNAMNBR=20
//STEPLIB  DD DSN=SYN.DB2.SDSNLOAD,DISP=SHR
//         DD DSN=SYN.CUST.LOADLIB,DISP=SHR
//SYSTSPRT DD SYSOUT=*
//SYSPRINT DD SYSOUT=*
//SYSOUT   DD SYSOUT=*
//CUSTIN   DD DSN=SYN.CUST.DAILY.TRANS,DISP=SHR
//RPTOUT   DD DSN=SYN.CUST.DAILY.REPORT,
//            DISP=(NEW,CATLG,DELETE),
//            UNIT=SYSDA,SPACE=(TRK,(5,5),RLSE),
//            DCB=(RECFM=FBA,LRECL=133,BLKSIZE=0)
//AUDITOUT DD DSN=SYN.CUST.AUDIT.LOG,DISP=MOD
//SYSTSIN  DD *
  DSN SYSTEM(DSYN)
  RUN PROGRAM(CUSTBAT) PLAN(CUSTPLAN) LIB('SYN.CUST.LOADLIB')
  END
/*
//STEP020  EXEC PGM=IEBGENER,COND=(4,LT,STEP010)
//SYSPRINT DD SYSOUT=*
//SYSIN    DD DUMMY
//SYSUT1   DD DSN=SYN.CUST.DAILY.REPORT,DISP=SHR
//SYSUT2   DD SYSOUT=*
```
