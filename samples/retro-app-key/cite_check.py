"""Checks that the rows and citations typed by hand in shipped files match the key and the source.
python -I cite_check.py   (run from this folder)"""
import re, os, sys
here = os.getcwd(); app = "../retro-app"; root = "../.."
fails = []
def check(n, ok, d=""):
    print(("PASS  " if ok else "FAIL  ") + n + ((" - " + str(d)) if d and not ok else ""))
    if not ok: fails.append(n)

key = set()
for l in open("expected-edges.txt", encoding="utf-8"):
    if l.strip() and not l.startswith("#"):
        p = [x.strip() for x in l.rstrip("\n").split(" | ")]
        key.add((p[1], p[2], p[3], p[5], p[6]))          # from, edge, to, line, status

def example_rows(path):
    out = []
    for l in open(os.path.join(root, path), encoding="utf-8"):
        if l.startswith("| E-B"):
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            out.append((c[1], c[2], c[3], c[5], c[6], c[4]))
    return out
for path in (".github/skills/trace-dependencies/examples/example-01-batch.md", ".github/skills/trace-dependencies/references/batch-extraction.md"):
    rs = example_rows(path)
    bad = [r for r in rs if r[:5] not in key]
    check(f"{os.path.basename(path)}: {len(rs)} shipped rows each match a key row (from, edge, to, line, status)", rs and not bad, bad)
ex = "".join(open(os.path.join(root, p), encoding="utf-8").read() for p in (".github/skills/trace-dependencies/examples/example-01-batch.md", ".github/skills/trace-dependencies/references/batch-extraction.md"))
for m, n in re.findall(r"Member: (\w+).*?Lines: (\d+)", ex):
    f = [os.path.join(dp, x) for dp, _, fs in os.walk(app) for x in fs if os.path.splitext(x)[0] == m and "zowe-sim" not in dp][0]
    check(f"example says {m} has {n} lines", sum(1 for _ in open(f, encoding="utf-8")) == int(n), sum(1 for _ in open(f, encoding="utf-8")))

# hand-typed citations in make_golden.py: (file, line, token that must be on that line)
cites = [("cobol/STKVAL01.cbl", 7, "COPY STKLOST"), ("jcl/STKJOB03.jcl", 8, "STKPROC9"), ("cobol/STKSUBX1.cbl", 6, "STKMISS1"),
         ("cobol/STKRPT01.cbl", 22, "READ RPT-IN INTO WS-PGM2"), ("cobol/STKRPT01.cbl", 24, "CALL WS-PGM2"),
         ("zowe-sim/STK.COBOL.OLD/STKVAL01.cbl", 12, "STKUTIL1"), ("jcl/STKJOB02.jcl", 5, "DISP=(NEW,CATLG,DELETE)"),
         ("jcl/STKJOB03.jcl", 2, "WEEKLY"), ("docs-in/stk-description.md", 6, "DISP=(NEW,KEEP)"),
         ("docs-in/stk-description.md", 7, "STKJOB03"), ("docs-in/stk-description.md", 8, "STKJOB99")]
for f, n, tok in cites:
    ls = open(os.path.join(app, f), encoding="utf-8").read().split("\n")
    check(f"{f}:{n} contains {tok}", n <= len(ls) and tok.lower() in ls[n - 1].lower(), ls[n - 1] if n <= len(ls) else "past end")
# every file:line citation in make_golden.py is in the table above
mg = open("make_golden.py", encoding="utf-8").read()
cited = set(re.findall(r"((?:cobol|jcl|docs-in|zowe-sim/[\w.]+)/[\w.]+\.\w+)(?::| line )(\d+)", mg))
known = {(f, str(n)) for f, n, _ in cites}
check("make_golden.py cites no line that this script does not check", cited <= known, sorted(cited - known))
print("\n%d FAILED" % len(fails) if fails else "\nALL PASS"); sys.exit(1 if fails else 0)
