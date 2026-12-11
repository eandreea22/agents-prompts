"""Builds the golden retro set for samples/retro-app/ into golden/retro/stk/ from the oracle rows and briefs.txt.

Test material: shows what a correct run should write, in the shapes of shared/templates/retro-code-rows.md and
shared/templates/consolidation-rows.md. Run: python -I make_golden.py
"""
import os, re, subprocess, sys, shutil, collections

here = os.path.dirname(os.path.abspath(__file__))
app = os.path.join(here, "..", "retro-app")
out = os.path.join(here, "golden", "retro", "stk")
DATE = "2026-12-11"

res = subprocess.run([sys.executable, "-I", os.path.join(here, "oracle.py"), app], capture_output=True, text=True, encoding="utf-8")
rows = []
for l in res.stdout.split("\n"):
    if l.strip():
        p = [x.strip().replace("|", "/") for x in l.split(" | ")]
        rows.append(dict(file=p[0], frm=p[1], edge=p[2], to=p[3], q=p[4], line=p[5], st=p[6], lab=p[7]))
briefs = {}
for l in open(os.path.join(here, "briefs.txt"), encoding="utf-8"):
    if l.strip() and not l.startswith("#"):
        k, v = l.split(" | ", 1)
        briefs[k.strip()] = v.strip()

TYPE = {"jcl": "JOB", "proclib": "PROC", "jclinc": "JCL include", "ctlcards": "Control card", "cobol": "COBOL",
        "copylib": "Copybook", "ddl": "DDL", "bms": "BMS", "misc": "Unknown - To be confirmed"}
members = []  # (member, type, file)
for d in ["jcl", "proclib", "jclinc", "ctlcards", "cobol", "copylib", "ddl", "bms", "misc"]:
    for f in sorted(os.listdir(os.path.join(app, d))):
        name = os.path.splitext(f)[0]
        t = TYPE[d]
        if d == "copylib":
            t = "DCLGEN" if name == "STKDCL" else "Copybook"
        members.append((name, t, f"{d}/{f}"))
assert len(members) == 31, len(members)
BATCH = {}
for m, t, f in members:
    BATCH[f] = "B001" if f.split("/")[0] in ("jcl", "proclib", "jclinc", "ctlcards") else (
        "B003" if m == "STKBIG01" else ("B002" if f.startswith("cobol/") else "B004"))
canon = lambda r: not r["file"].startswith("zowe-sim/")


def w(rel, text):
    p = os.path.join(out, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(text if text.endswith("\n") else text + "\n")


def table(head, body):
    return "| " + " | ".join(head) + " |\n|" + "---|" * len(head) + "\n" + "".join("| " + " | ".join(str(c) for c in r) + " |\n" for r in body)


if os.path.exists(os.path.join(here, "golden")):
    shutil.rmtree(os.path.join(here, "golden"))

# ---- edges, with IDs ------------------------------------------------------------------------------------------
edges = []   # dict + id + batch + file/line
counter = collections.Counter()
byfile_order = {f: i for i, (_, _, f) in enumerate(members)}
def rowkey(r):
    f = r["file"]
    if f == "INSTANCE":
        f = r["line"].split(":")[0]
    return (byfile_order.get(f, 999),)
canon_rows = [r for r in rows if canon(r)]
canon_rows.sort(key=rowkey)  # stable: oracle order inside a file
for r in canon_rows:
    if r["file"] == "INSTANCE":
        f, ln = r["line"].rsplit(":", 1)
        r = dict(r, file=f, line=ln, inst=True)
    b = BATCH[r["file"]]
    counter[b] += 1
    r = dict(r, batch=b, id=f"E-{b}-{counter[b]:03d}")
    edges.append(r)

for b in ("B001", "B002", "B003", "B004"):
    es = [e for e in edges if e["batch"] == b]
    mem = sorted({m for m, _, f in members if BATCH[f] == b})
    txt = f"# Edges - batch {b}\nBatch: {b}   Members: {', '.join(mem)}   Date: {DATE}\n\n"
    txt += table(["ID", "File", "From", "Edge", "To", "Qualifier", "Line", "Status", "Label"],
                 [[e["id"], e["file"], e["frm"], e["edge"], e["to"], e["q"], e["line"], e["st"], "Confirmed" if e["lab"] == "C" else "Inference (70)"] for e in es])
    w(f"edges/{b}.md", txt)

# ---- reverse --------------------------------------------------------------------------------------------------
SHARD = {}
for k, es in {
    "programs": "EXEC-PGM RUN-PROGRAM CALL-static CALL-dynamic CICS-LINK CICS-XCTL",
    "copybooks": "COPY COPY-REPLACING SQL-INCLUDE",
    "procs-includes": "EXEC-PROC JCL-INCLUDE PROC-DD-override",
    "datasets": "DSN-read DSN-write DSN-readwrite DSN-temp STEPLIB-JOBLIB JCLLIB-ORDER IDCAMS-DEFINE IDCAMS-DELETE SELECT-ASSIGN SORT-USING-GIVING",
    "tables": "TABLE-read TABLE-write DCLGEN-DECLARES DDL-INDEX-OF DDL-FK-REFERENCES DDL-VIEW-OF USES-PLAN",
    "queues-cics": "QUEUE-put QUEUE-get CICS-FILE CICS-TSQ CICS-TDQ CICS-MAP CICS-RETURN-TRANSID",
    "ctlcards": "CTL-CARD"}.items():
    for e in es.split():
        SHARD[e] = k
rev = collections.defaultdict(list)
for e in edges:
    if e["edge"] == "STEP-NEXT":
        continue
    rev[SHARD[e["edge"]]].append(e)
for shard, es in sorted(rev.items()):
    es = sorted(es, key=lambda e: (e["to"], e["edge"], e["frm"], e["id"]))
    counts = collections.Counter(e["to"] for e in es)
    txt = f"# Reverse index - {shard}\n\n" + table(["To", "Edge", "From", "Qualifier", "Edge ID"],
                                                    [[e["to"], e["edge"], e["frm"], e["q"], e["id"]] for e in es])
    txt += "\n## Referencers per target\n\n" + table(["To", "Referencers"], [[t, n] for t, n in sorted(counts.items())])
    txt += "\nA member in the inventory that is absent above has no referencer in the workspace; outside the workspace it is Unknown.\n"
    w(f"reverse/{shard}.md", txt)

# ---- inventory, coverage --------------------------------------------------------------------------------------
LIB = {"jcl": "jcl", "proclib": "proclib", "jclinc": "jclinc", "ctlcards": "ctlcards", "cobol": "cobol", "copylib": "copylib",
       "ddl": "ddl", "bms": "bms", "misc": "misc"}
inv = []
for m, t, f in members:
    other = "zowe-sim/STK.COBOL.OLD/STKVAL01.cbl (differs)" if m == "STKVAL01" else "-"
    lab = "Inference (60)" if t == "Unknown - To be confirmed" else "Confirmed"
    inv.append([m, t, LIB[f.split("/")[0]], f, other, briefs[m], lab, BATCH[f], "Carded"])
w("inventory.md", "# Inventory\n\n" + table(["Member", "Type", "Library", "Canonical file", "Other copies", "Brief", "Label", "Batch", "Status"], inv))
cnt = collections.Counter(t for _, t, _ in members)
cov = [[LIB[d], f"retro-app/{d}", "local", sum(1 for _, _, f in members if f.startswith(d + "/")), "Complete (local folder)", sum(1 for _, _, f in members if f.startswith(d + "/")), sum(1 for _, _, f in members if f.startswith(d + "/"))] for d in LIB]
cov.append(["zowe-sim/STK.COBOL.OLD", "retro-app/zowe-sim/STK.COBOL.OLD", "zowe-ds simulation", 1, "Unknown", 0, 0])
w("coverage.md", "# Coverage\n\n" + table(["Library", "Path or Zowe folder", "Kind", "Members", "Search coverage", "Extracted", "Carded"], cov) +
  "\nThe older STKVAL01 copy is listed under Other copies and not extracted: edges come from the canonical file only.\n")

# ---- cards ----------------------------------------------------------------------------------------------------
usedby = collections.defaultdict(list)
for e in edges:
    if e["edge"] != "STEP-NEXT":
        key = e["to"]
        usedby[key].append(e)
for m, t, f in members:
    ownrows = [e for e in edges if e["file"] == f and not e.get("inst")]
    if m == "STKDDL":
        ownrows = [e for e in edges if e["file"] == f]
    uses = [[e["edge"], e["to"], e["st"], e["id"]] for e in ownrows]
    ub = usedby.get(m, [])
    if m == "STKDDL":
        ub = []
    txt = f"# {m}\nType: {t}   Library: {LIB[f.split('/')[0]]}   File: {f}   Depth: inventory card   Batch: {BATCH[f]}\n\n## Brief\n{briefs[m]}\n\n## Uses\n"
    txt += (table(["Edge", "To", "Status", "Edge ID"], uses) if uses else "No forward edge.\n")
    txt += f"\n## Used by\n"
    if ub:
        txt += table(["From", "Edge", "Edge ID"], [[e["frm"], e["edge"], e["id"]] for e in ub]) + f"\n{len(ub)} referencer(s).\n"
    else:
        txt += "No referencer in workspace; outside Unknown.\n"
    unres = [e for e in ownrows if e["st"] in ("Unresolved", "Dynamic-unknown")]
    qmap = {"STKPROC9": "Q-01", "STKLOST": "Q-02", "STKMISS1": "Q-03", "WS-PGM2": "Q-04"}
    if unres:
        txt += "\n## Unresolved\n" + "".join(f"- {e['to']} ({e['edge']}, line {e['line']}): {qmap.get(e['to'], 'Q-??')}\n" for e in unres)
    txt += f"\n## Sources\n{f}" + (", zowe-sim/STK.COBOL.OLD/STKVAL01.cbl (older copy, differs)" if m == "STKVAL01" else "") + "\n"
    w(f"members/{t.replace(' ', '-')}/{m}.md", txt)

# ---- flows ----------------------------------------------------------------------------------------------------
def mer(job):
    nodes, links = {}, []
    def nid(label):
        if label not in nodes:
            nodes[label] = f"N{len(nodes)+1}"
        return nodes[label]
    rs = [e for e in edges if e["frm"].split("/")[0] == job and e["edge"] != "JCLLIB-ORDER" and e["edge"] != "STEPLIB-JOBLIB"]
    for e in rs:
        a = e["frm"]
        if e["edge"] in ("DSN-read", "DSN-readwrite"):
            step = "/".join(a.split("/")[:2]) if "/" in a else a
            links.append((nid(e["to"]), nid(step), "reads"))
        elif e["edge"] in ("DSN-write", "IDCAMS-DEFINE"):
            step = "/".join(a.split("/")[:2])
            links.append((nid(step), nid(e["to"]), "writes"))
        elif e["edge"] in ("EXEC-PGM", "EXEC-PROC", "RUN-PROGRAM", "CTL-CARD", "JCL-INCLUDE"):
            links.append((nid(a if e["edge"] != "CTL-CARD" else "/".join(a.split("/")[:2])), nid(e["to"]), e["edge"]))
        elif e["edge"] == "STEP-NEXT":
            links.append((nid(a), nid(e["to"]), "then"))
    return nodes, links, rs
for m, t, f in members:
    if t != "JOB":
        continue
    nodes, links, rs = mer(m)
    txt = f"# Flow - {m}\n\n## Steps\n\n"
    steps = []
    seen = []
    for e in rs:
        s = e["frm"].split("/")[1] if "/" in e["frm"] else None
        if e["edge"] in ("EXEC-PGM", "EXEC-PROC") and e["frm"].count("/") == 1:
            reads = sorted({x["to"] for x in rs if x["frm"].startswith(e["frm"] + "/") and x["edge"] in ("DSN-read", "DSN-readwrite")})
            writes = sorted({x["to"] for x in rs if x["frm"].startswith(e["frm"] + "/") and x["edge"] in ("DSN-write",)})
            cond = next((x["q"] for x in rs if x["edge"] == "STEP-NEXT" and x["to"] == e["frm"]), "-")
            steps.append([s, e["to"], e["edge"], cond, ", ".join(reads) or "-", ", ".join(writes) or "-"])
    txt += table(["Step", "Executes", "Kind", "Condition", "Reads", "Writes"], steps)
    txt += "\n## Diagram\n\n```mermaid\nflowchart LR\n" + "".join(f'  {i}["{l}"]\n' for l, i in nodes.items()) + "".join(f"  {a} -->|{lab}| {b}\n" for a, b, lab in links) + "```\n"
    w(f"flows/{m}.md", txt)

# network: derived job feeds
writers, readers = collections.defaultdict(set), collections.defaultdict(set)
for e in edges:
    j = e["frm"].split("/")[0]
    if j.startswith("STKPROC"):
        continue
    if e["edge"] in ("DSN-write", "DSN-readwrite"): writers[e["to"]].add(j)
    if e["edge"] in ("DSN-read", "DSN-readwrite"): readers[e["to"]].add(j)
links = sorted({(a, b, d) for d in writers for a in writers[d] for b in readers[d] if a != b and not d.endswith("KSDS")})
txt = "# Job network - stk\n\nDerived links; the scheduler order is Unknown without scheduler definitions.\n\n" + table(["From job", "To job", "Through", "Label"], [[a, b, d, "Inference (50)"] for a, b, d in links])
nn = {}
for a, b, d in links:
    for j in (a, b): nn.setdefault(j, f"J{len(nn)+1}")
txt += "\n```mermaid\nflowchart LR\n" + "".join(f'  {i}["{j}"]\n' for j, i in nn.items()) + "".join(f"  {nn[a]} -->|{d}| {nn[b]}\n" for a, b, d in links) + "```\n"
w("flows/_network-stk.md", txt)

# datasets
dsrows = collections.defaultdict(lambda: dict(p=[], c=[], d=[]))
for e in edges:
    if e["edge"] in ("DSN-write",): dsrows[e["to"]]["p"].append(e["frm"] + (f" ({e['q']})" if "gen" in e["q"] else ""))
    if e["edge"] in ("DSN-read",): dsrows[e["to"]]["c"].append(e["frm"] + (f" ({e['q']})" if "gen" in e["q"] else ""))
    if e["edge"] == "DSN-readwrite": dsrows[e["to"]]["p"].append(e["frm"]); dsrows[e["to"]]["c"].append(e["frm"])
    if e["edge"] == "IDCAMS-DEFINE": dsrows[e["to"]]["d"].append(e["frm"])
w("datasets.md", "# Datasets\n\n" + table(["Dataset", "Producers", "Consumers", "Definer", "Label"],
   [[d, "; ".join(v["p"]) or "-", "; ".join(v["c"]) or "-", "; ".join(v["d"]) or "-", "Confirmed"] for d, v in sorted(dsrows.items()) if not d.startswith("&")]))

# callgraph
cg = [[e["frm"], e["to"], e["edge"], e["st"], e["id"]] for e in edges if e["edge"] in ("CALL-static", "CICS-LINK") or (e["edge"] == "CALL-dynamic" and e["st"] == "Resolved" and e["lab"] == "C")]
w("callgraph/stk.md", "# Call graph - stk\n\nStatic calls, and dynamic calls only where resolved.\n\n" + table(["Caller", "Callee", "Edge", "Status", "Edge ID"], cg))

# ---- conflicts, required next, documents ----------------------------------------------------------------------
w("conflicts.md", "# Conflicts\n\n" + table(["ID", "Kind", "Side A", "Side B", "Severity", "Required next"], [
  ["CON-01", "differing copy", "cobol/STKVAL01.cbl: copies STKTMPL and STKLOST, no further call", "zowe-sim/STK.COBOL.OLD/STKVAL01.cbl: calls STKUTIL1 at line 12, no STKLOST", "Medium", "Q-05"],
  ["CON-02", "document against code", "docs-in/stk-description.md line 6: STKJOB02 keeps the generation with DISP=(NEW,KEEP)", "jcl/STKJOB02.jcl line 5: DISP=(NEW,CATLG,DELETE)", "Medium", "The code describes current behaviour; the document claim stays Inference"],
  ["CON-03", "document against code", "docs-in/stk-description.md line 7: STKJOB03 produces the report every day", "jcl/STKJOB03.jcl line 2: a comment says it runs weekly (Sunday); the frequency is a comment, so both sides are Inference", "Low", "Q-09"],
]))
def qitem(q, sev, typ, cat, reason, needed, retrieve):
    return f"{q} {sev}\n   Type: {typ}\n   Category: {cat}\n   Reason: {reason}\n   Needed to determine: {needed}\n   Retrieve: {retrieve}\n   Owner: Unknown\n   Status: Open\n   Answer:\n   Date: {DATE} (raised)\n\n"
rn = "# Required next\n\n"
rn += qitem("Q-01", "Blocking", "PROC: STKPROC9", "missing source artifact", "called from STKJOB03/STEP020 (jcl/STKJOB03.jcl:8)", "what the second step of STKJOB03 runs", "Unknown - To be confirmed")
rn += qitem("Q-02", "Blocking", "Copybook: STKLOST", "missing source artifact", "copied by STKVAL01 (cobol/STKVAL01.cbl:7)", "the layout the copy brings into STKVAL01", "Unknown - To be confirmed")
rn += qitem("Q-03", "Blocking", "COBOL: STKMISS1", "missing source artifact", "called from STKSUBX1 (cobol/STKSUBX1.cbl:6)", "what STKSUBX1 delegates", "Unknown - To be confirmed")
rn += qitem("Q-04", "Blocking", "COBOL: WS-PGM2 (dynamic call target)", "dependency question", "STKRPT01 calls the program named in WS-PGM2, set by READ INTO at line 22 (cobol/STKRPT01.cbl:24)", "which program STKRPT01 calls the second time", "Unknown - To be confirmed")
rn += qitem("Q-05", "Blocking", "COBOL: STKVAL01 (two differing copies)", "stakeholder decision", "cobol/STKVAL01.cbl and zowe-sim/STK.COBOL.OLD/STKVAL01.cbl differ (CON-01)", "which copy is the one that runs", "Unknown - To be confirmed")
rn += qitem("Q-06", "Non-blocking", "Decision: NOTES1 (type)", "missing documentation", "misc/NOTES1 has no content marker", "whether it is a member of the application", "Unknown - To be confirmed")
rn += qitem("Q-07", "Non-blocking", "JCL: STKJOB99", "missing source artifact", "named in docs-in/stk-description.md line 8 and absent from the inventory", "whether the job exists and what it purges", "Unknown - To be confirmed")
rn += qitem("Q-08", "Non-blocking", "Document: stk-annexe.docx", "missing documentation", "not Markdown or plain text, so not analyzed", "what the annex states", "a Markdown or plain-text conversion")
rn += qitem("Q-09", "Non-blocking", "Decision: STKJOB03 frequency", "environment/runtime question", "document says daily, a comment in the job says weekly (CON-03)", "the real schedule", "scheduler definition (Control-M, TWS or CA-7)")
w("required-next.md", rn)
w("documents-index.md", "# Documents index\n\n" + table(["DOC", "File", "Type", "Language", "Stated date or version", "Development", "Group", "Members mentioned", "Relation", "Basis", "Status"], [
  ["DOC-01", "docs-in/stk-description.md", "Other", "fr", "Unknown - To be confirmed", "Unknown", "G1", "STKJOB01, STKJOB02, STKJOB03, STKJOB99, STKUPD01", "-", "-", "Selected"],
  ["DOC-02", "docs-in/stk-annexe.docx", "Unknown", "-", "-", "Unknown", "-", "-", "-", "-", "Not analyzed"],
]))

# ---- scope, progress, index -----------------------------------------------------------------------------------
w("00-scope.md", f"# Scope\n\nApplication: stk   Task language: en\nDocument language: fr   Document use: check\nDocuments folder: retro-app/docs-in (a source folder; never written to)\n\n" +
  table(["Library", "Path", "Kind", "Members", "Search coverage"], [[r[0], r[1], r[2], r[3], r[4]] for r in cov]) + "\nSymbolic environment: PROD (SET ENV=PROD in STKJOB01); not verified on the system.\n")
w("progress.md", f"# Progress\n\nSet type: retro\nLanguage: en\nPhase: done\nWaiting for: nothing\n\n" +
  table(["Batch", "Members", "File", "Status"], [[b, sum(1 for _, _, f in members if BATCH[f] == b), f"edges/{b}.md", "Logged"] for b in ("B001", "B002", "B003", "B004")]) +
  "\n## Batch log\n\n" + table(["Date", "Phase", "Batch", "Files written"], [[DATE, "B2", b, f"edges/{b}.md"] for b in ("B001", "B002", "B003", "B004")]) +
  "\nNext action: answer the open questions in required-next.md and re-run /retro-continue app: stk to apply them.\n")
files = []
for d, _, fs in os.walk(out):
    for f in sorted(fs):
        files.append(os.path.relpath(os.path.join(d, f), out).replace(os.sep, "/"))
files = sorted(set(files + ["index.md"]))
nedges = len(edges)
stc = collections.Counter(e["st"] for e in edges)
w("index.md", f"# Retro set - stk\n\n## Mode and status\nSet type: retro\nLanguage: en\nDocument language: fr\nDocument use: check\nPhase reached: B7\n\n## Files\n\n" +
  table(["File", "Content", "Status"], [[f, "see the file", "Written"] for f in files]) +
  f"\n## Counts\n\nInventory: {len(members)} members; Extracted {len(members)}; Carded {len(members)}.\nEdges: {nedges}; " + "; ".join(f"{k} {v}" for k, v in sorted(stc.items())) +
  ".\nOpen conflicts: 3.\n\n## Required next\n\nBlocking: Q-01 STKPROC9; Q-02 STKLOST; Q-03 STKMISS1; Q-04 WS-PGM2; Q-05 STKVAL01 copies. Non-blocking: 4 (see required-next.md).\n\n## Version history\n\n" +
  table(["Date", "Reason", "Files", "Summary"], [[DATE, "/retro-start and /retro-continue app: stk", "all", "Golden set for the sample application"]]))
print(f"golden written: {sum(len(fs) for _, _, fs in os.walk(out))} files, {nedges} edges, {len(links)} derived links")
