//CUSTVDEF JOB (SYNACCT),'SYNTHETIC SAMPLE',CLASS=A,MSGCLASS=X,
//             NOTIFY=&SYSUID
//*-------------------------------------------------------------------
//* SYNTHETIC SAMPLE - NOT A REAL OR PRODUCTION JOB.
//* DEFINE THE CUSTOMER MASTER VSAM KSDS (KEY = CUST-ID, 8 BYTES).
//*-------------------------------------------------------------------
//STEP010  EXEC PGM=IDCAMS
//SYSPRINT DD SYSOUT=*
//SYSIN    DD *
  DELETE SYN.CUST.MASTER.KSDS CLUSTER PURGE
  SET MAXCC = 0
  DEFINE CLUSTER (NAME(SYN.CUST.MASTER.KSDS)  -
                  INDEXED                     -
                  KEYS(8 0)                   -
                  RECORDSIZE(80 80)           -
                  FREESPACE(10 10)            -
                  SHAREOPTIONS(2 3))          -
         DATA    (NAME(SYN.CUST.MASTER.KSDS.DATA) -
                  CYLINDERS(1 1))             -
         INDEX   (NAME(SYN.CUST.MASTER.KSDS.INDEX))
/*
