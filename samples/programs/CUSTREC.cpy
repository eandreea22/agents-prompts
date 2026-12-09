      ******************************************************************
      * COPYBOOK : CUSTREC                                             *
      * PURPOSE  : CUSTOMER RECORD LAYOUT (80 BYTES)                   *
      *            USED FOR DAILY TRANSACTION FILE (CUSTIN) AND FOR    *
      *            THE CUSTOMER MASTER VSAM KSDS (CICS FILE CUSTMST).  *
      * SYNTHETIC SAMPLE - NOT REAL OR PRODUCTION CODE.                *
      ******************************************************************
       01  CUST-RECORD.
           05  CUST-ID                 PIC X(08).
           05  CUST-NAME               PIC X(30).
           05  CUST-STATUS             PIC X(01).
               88  CUST-ACTIVE                   VALUE 'A'.
               88  CUST-SUSPENDED                VALUE 'S'.
               88  CUST-CLOSED                   VALUE 'C'.
           05  CUST-CREDIT-LIMIT       PIC S9(07)V99 COMP-3.
           05  CUST-LAST-UPD-DATE      PIC X(10).
           05  FILLER                  PIC X(26).
