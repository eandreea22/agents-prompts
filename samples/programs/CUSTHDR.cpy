      ******************************************************************
      * COPYBOOK : CUSTHDR                                             *
      * PURPOSE  : RUN HEADER FOR CUSTOMER UPDATE PROGRAMS.            *
      *            THE PROCESSING DATE FIELDS COME FROM THE NESTED     *
      *            COPYBOOK CUSTDATE.                                  *
      * SYNTHETIC SAMPLE - NOT REAL OR PRODUCTION CODE.                *
      ******************************************************************
       01  CUST-RUN-HEADER.
           05  HDR-PGM-ID              PIC X(08).
           05  HDR-RUN-TYPE            PIC X(01) VALUE 'B'.
               88  HDR-BATCH-RUN                 VALUE 'B'.
               88  HDR-ONLINE-RUN                VALUE 'O'.
           COPY CUSTDATE.
