"""Checks the derived facts of expected-other.md against the oracle's rows. Not run by Copilot."""
import sys, subprocess, os, collections
here = os.path.dirname(os.path.abspath(__file__))
res = subprocess.run([sys.executable, "-I", os.path.join(here, "oracle.py"), os.path.join(here, "..", "retro-app")], capture_output=True, text=True, encoding="utf-8")
rows = []
for l in res.stdout.split("\n"):
    if l.strip():
        p = [x.strip() for x in l.split(" | ")]
        rows.append(dict(file=p[0], frm=p[1], edge=p[2], to=p[3], q=p[4], line=p[5], st=p[6], lab=p[7]))
bad = 0
def chk(ok, m):
    global bad; print(("ok   " if ok else "FAIL ") + m); bad += not ok
canon = [r for r in rows if not r["file"].startswith("zowe-sim/") and r["file"] != "INSTANCE"]
# 1. targets that are not Resolved/System
unres = sorted({r["to"] for r in canon if r["st"] in ("Unresolved", "Dynamic-unknown")})
chk(unres == ["STKLOST", "STKMISS1", "STKPROC9", "WS-PGM2"], f"canonical non-resolved targets {unres}")
old = sorted({r["to"] for r in rows if r["file"].startswith("zowe-sim/") and r["st"] == "Unresolved"})
chk(old == ["STKUTIL1"], f"the non-canonical STKVAL01 adds only {old}")
# 2. System set
sysx = sorted({r["to"] for r in canon if r["st"] == "System"})
chk(sysx == ["IDCAMS", "IEBGENER", "IEFBR14", "IKJEFT01", "SORT", "SQLCA", "SYN.DB2.SDSNLOAD", "SYN.MQ.SCSQLOAD"], f"System targets {sysx}")
# 3. reverse index = inversion of forward rows; spot facts
fwd = [r for r in rows if r["file"] != "INSTANCE" or True]
rev = collections.defaultdict(set)
for r in rows:
    rev[r["to"]].add((r["frm"], r["edge"]))
users = lambda t, only=None: {f for f, e in rev[t] if only is None or e in only}
chk({"STKJOB02/STEP010", "STKPROC2/PS1", "STKRPT01", "STKDYN01", "STKJOB07/STEP010/PS1"} <= users("STKFMT01"), "STKFMT01 users include job, proc, dynamic caller and the job-07 instance")
chk(users("STKVAL01", {"CALL-static"}) >= {"STKUPD01", "STKBIG01"} and any(f == "STKVAL01" for f in users("STKVAL01")) is False, "STKVAL01 called statically by STKUPD01 and STKBIG01")
chk({f for f, e in rev["STKDATE"]} == {"STKREC"}, "STKDATE used by STKREC only (nested)")
chk(users("STKREC", {"COPY"}) == {"STKUPD01", "STKVAL01"}, "STKREC copied by STKUPD01 and STKVAL01 (canonical + old copy are the same name)")
chk(users("STKMAP1") == {"STKCICS1"}, "STKMAP1 used by STKCICS1 only")
tw = {f for f, e in rev["STK.ITEM"] if e == "TABLE-write"}; tr = {f for f, e in rev["STK.ITEM"] if e == "TABLE-read"}
chk(tw == {"STKUPD01"} and tr == {"STKINQ01", "STKBIG01"}, "STK.ITEM written by STKUPD01, read by STKINQ01 and STKBIG01")
ts = {f for f, e in rev["SYN.STK.TRANS.SORTED"] if e == "DSN-read"}
chk(ts == {"STKJOB01/STEP040/TRANS", "STKJOB01/STEP050/INFILE", "STKJOB02/STEP010/FMTIN", "STKPROC2/PS1/FMTIN", "STKJOB07/STEP010/PS1/FMTIN"}, "TRANS.SORTED readers (jobs, PROC and the PROC instance)")
# 4. GDG facts
g = [(r["frm"], r["edge"], r["q"]) for r in rows if r["to"] == "SYN.STK.DAILY.GDG"]
chk(any(e == "IDCAMS-DEFINE" for _, e, _ in g) and any(e == "DSN-write" and "+1" in q for _, e, q in g), "GDG base defined by IDCAMS and written at +1")
chk(not any(r["to"] == "SYN.STK.DAILY.GDG" and r["file"] == "INSTANCE" for r in rows), "the STKJOB01 instance reads SYN.STKT.DAILY.GDG, a different base")
# 5. derived job-to-job edges
def job(frm): return frm.split("/")[0] if not frm.startswith("STKPROC") else None
writers, readers = collections.defaultdict(set), collections.defaultdict(set)
for r in rows:
    f = r["frm"]
    j = f.split("/")[0]
    if j.startswith("STKPROC"):
        continue
    if r["edge"] in ("DSN-write", "DSN-readwrite"): writers[r["to"]].add(j)
    if r["edge"] in ("DSN-read", "DSN-readwrite"): readers[r["to"]].add(j)
derived = {(w, rd, d) for d in writers for w in writers[d] for rd in readers[d] if w != rd and not d.endswith("KSDS")}
chk(derived == {("STKJOB01", "STKJOB02", "SYN.STK.TRANS.SORTED"), ("STKJOB01", "STKJOB07", "SYN.STK.TRANS.SORTED"),
                ("STKJOB02", "STKJOB03", "SYN.STK.DAILY.GDG"), ("STKJOB02", "STKJOB06", "SYN.STK.DAILY.GDG")}, f"derived job feeds {sorted(derived)}")
# 6. dynamic calls
rpt = [r for r in canon if r["frm"] == "STKRPT01" and r["edge"] == "CALL-dynamic"]
dyn = [r for r in canon if r["frm"] == "STKDYN01" and r["edge"] == "CALL-dynamic"]
chk(sorted((r["to"], r["st"], r["lab"]) for r in rpt) == [("STKFMT01", "Resolved", "C"), ("WS-PGM2", "Dynamic-unknown", "C")], "STKRPT01: one Confirmed target, one Dynamic-unknown")
chk(sorted((r["to"], r["lab"]) for r in dyn) == [("STKFMT01", "I"), ("STKVAL01", "I")], "STKDYN01: two candidates, both Inference")
# 7. symbolics
inst = {r["frm"]: r for r in rows if r["file"] == "INSTANCE"}
chk(inst["STKJOB01/STEP020/PSTEP1/RPTOUT"]["to"] == "SYN.STKT.REPORT.PROD" and inst["STKJOB01/STEP020/PSTEP1/RPTOUT"]["lab"] == "I", "RPTOUT = SYN.STKT.REPORT.PROD, Inference (SET order unverified)")
chk(inst["STKJOB01/STEP020/PSTEP1/STEPLIB"]["to"] == "SYN.STKT.LOADLIB" and inst["STKJOB01/STEP020/PSTEP1/STEPLIB"]["lab"] == "C", "HLQ override gives SYN.STKT.LOADLIB, Confirmed")
chk(inst["STKJOB07/STEP010/PS1/OUT1"]["to"] == "SYN.STK.STAGE.OUT", "the DD override wins in the job-07 instance")
chk(not any(r["to"] == "SYN.STK.STAGE.PROC" and r["file"] == "INSTANCE" for r in rows), "SYN.STK.STAGE.PROC is not written in the instance")
print("ALL PASS" if not bad else f"{bad} FAILED"); sys.exit(1 if bad else 0)
