"""Reference extractor for samples/retro-app/. Test material, never shipped to Copilot.

Implements shared/references/edge-types.md plus the batch rules, independently of the hand-written key
(expected-edges.txt). It never reads the key. Run:  python -I oracle.py <retro-app-dir>
Prints: file | from | edge | to | qualifier | line | status | label
"""
import os, re, sys

SYSTEM_PGMS = {"IEFBR14", "SORT", "ICEMAN", "IKJEFT01", "IKJEFT1A", "IKJEFT1B", "IDCAMS", "IEBGENER",
               "IEBCOPY", "DSNUTILB"}
SYSTEM_DSN = re.compile(r"\b(SDSNLOAD|SCSQLOAD)\b")
SYSTEM_COPY = {"SQLCA", "SQLDA"}
MQ_VERBS = {"MQCONN", "MQOPEN", "MQGET", "MQPUT", "MQPUT1", "MQCLOSE", "MQDISC"}


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read().split("\n")[:-1] if path else []


def member_name(path):
    return os.path.splitext(os.path.basename(path))[0]


def type_of(lines):
    t = "\n".join(lines)
    if re.search(r"^//\S+\s+JOB\b", t, re.M):
        return "JOB"
    if re.search(r"^//\S*\s+PROC\b", t, re.M) and "PEND" in t:
        return "PROC"
    if re.search(r"IDENTIFICATION DIVISION|PROGRAM-ID", t):
        return "COBOL"
    if re.search(r"EXEC SQL DECLARE\s+\S+\s+TABLE", t):
        return "DCLGEN"
    if re.search(r"^\s*CREATE\s+(TABLE|VIEW|UNIQUE INDEX|INDEX)", t, re.M | re.I):
        return "DDL"
    if "DFHMSD" in t:
        return "BMS"
    if re.search(r"^\s+0?1\s+\S+\.", t, re.M) and "PIC" in t and "PROCEDURE DIVISION" not in t:
        return "COPYBOOK"
    if re.search(r"^\s+(SORT FIELDS|REPRO\b)", t, re.M):
        return "CTLCARD"
    if re.search(r"^//\S*\s+(DD)\b", t, re.M):
        return "JCLINC"
    return "UNKNOWN"


# ---------------------------------------------------------------- JCL
def jcl_logical(lines):
    """Yield (first_line_no, text, instream_flag) with continuation lines joined and instream data separate."""
    out, i = [], 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("//*"):
            i += 1
            continue
        if ln.startswith("/*"):
            i += 1
            continue
        if ln.startswith("//"):
            start, text = i + 1, ln.rstrip()
            while text.rstrip().endswith(",") and i + 1 < len(lines) and lines[i + 1].startswith("//"):
                i += 1
                text = text + lines[i][2:].strip()
            out.append((start, text, False))
            if re.search(r"\sDD\s+\*", ln) or re.search(r"\sDD\s+DATA", ln):
                j = i + 1
                while j < len(lines) and not lines[j].startswith("/*"):
                    out.append((j + 1, lines[j], True))
                    j += 1
                i = j
        i += 1
    return out


def parse_jcl(path):
    lines = read(path)
    steps = []          # dict(name, kind, target, line, parms, dds[], cond, ifcond)
    meta = {"jcllib": [], "set": {}, "includes": [], "jclline": {}}
    cur, last_dd, instream = None, None, []
    pending_if = None
    for no, text, inst in jcl_logical(lines):
        if inst:
            if cur is not None and last_dd is not None:
                last_dd["data"].append((no, text))
            continue
        body = text[2:]
        m_if = re.match(r"\s+IF\s*\((.*?)\)\s*THEN", body)
        if m_if:
            pending_if = (m_if.group(1).strip(), no, text[2:].strip())
            continue
        if re.match(r"\s+ENDIF", body):
            pending_if = None
            continue
        m = re.match(r"\s+JCLLIB\s+ORDER=\((.*?)\)", body)
        if m:
            meta["jcllib"] += [(x.strip(), no) for x in m.group(1).split(",")]
            continue
        m = re.match(r"\s+SET\s+(\w+)=(\S+)", body)
        if m:
            meta["set"][m.group(1)] = m.group(2)
            continue
        m = re.match(r"\s+INCLUDE\s+MEMBER=(\w+)", body)
        if m:
            meta["includes"].append((m.group(1), no))
            continue
        m = re.match(r"(\S+)\s+JOB\b", body)
        if m:
            meta["job"] = m.group(1)
            continue
        m = re.match(r"(\S+)\s+PROC\b\s*(.*)", body)
        if m:
            defaults = {}
            for kv in m.group(2).split(","):
                if "=" in kv:
                    k, v = kv.split("=", 1)
                    defaults[k.strip()] = v.strip()
            meta["proc"], meta["defaults"] = m.group(1), defaults
            continue
        if re.match(r"\s+PEND", body):
            continue
        m = re.match(r"(\S*)\s+EXEC\s+(.*)", body)
        if m:
            name, rest = m.group(1), m.group(2)
            parms = {}
            for part in re.split(r",(?![^()]*\))", rest):
                if "=" in part:
                    k, v = part.split("=", 1)
                    parms[k.strip()] = v.strip()
            first = rest.split(",")[0].strip()
            if first.startswith("PGM="):
                kind, target = "PGM", first[4:]
            else:
                kind, target = "PROC", first[5:] if first.startswith("PROC=") else first
            cur = {"name": name, "kind": kind, "target": target, "line": no, "parms": parms, "dds": [],
                   "cond": parms.get("COND"), "ifc": pending_if}
            steps.append(cur)
            last_dd = None
            continue
        m = re.match(r"(\S*)\s+DD\s*(.*)", body)
        if m and cur is not None:
            ddname, rest = m.group(1), m.group(2)
            if ddname == "" and last_dd is not None:
                ddname = last_dd["name"]
                order = last_dd["order"] + 1
            else:
                order = 1
            dd = {"name": ddname, "line": no, "order": order, "raw": rest, "data": [],
                  "dsn": None, "disp": None, "dummy": rest.startswith("DUMMY"), "sysout": rest.startswith("SYSOUT"),
                  "instream": rest.strip() in ("*",) or rest.startswith("DATA")}
            mm = re.search(r"DSN=([^,\s]+)", rest)
            if mm:
                dd["dsn"] = mm.group(1)
            mm = re.search(r"DISP=(\([^)]*\)|\w+)", rest)
            if mm:
                d = mm.group(1).strip("()").split(",")[0]
                dd["disp"] = d
            cur["dds"].append(dd)
            last_dd = dd
    return meta, steps


def gdg(dsn):
    m = re.match(r"(.+)\(([+-]?\d+)\)$", dsn)
    if m and re.match(r"[+-]?\d+$", m.group(2)):
        return m.group(1), m.group(2)
    return dsn, None


def dsn_edge(dd, program_mode=None):
    d = dd["disp"]
    base, gen = gdg(dd["dsn"])
    if d in ("NEW", "MOD"):
        return "DSN-write", "I" if False else "C"
    if d == "SHR":
        return "DSN-read", "C"
    if d == "OLD":
        return "DSN-readwrite", "I"
    return None, None


def dsn_status(dsn):
    return "System" if SYSTEM_DSN.search(dsn) else "Resolved"


def jcl_rows(path, inv, procs, relpath):
    meta, steps = parse_jcl(path)
    rows = []
    job = meta.get("job") or meta.get("proc") or member_name(path)
    isproc = "proc" in meta
    for lib, no in meta["jcllib"]:
        rows.append((relpath, job, "JCLLIB-ORDER", lib, f"order {1 + [l for l, _ in meta['jcllib']].index(lib)}", no, "Resolved", "C"))
    for mem, no in meta["includes"]:
        rows.append((relpath, job, "JCL-INCLUDE", mem, "-", no, "Resolved" if mem in inv else "Unresolved", "C"))
    prev = None
    stepbyname = {}
    for s in steps:
        stepbyname[s["name"]] = s
        frm = f"{job}/{s['name']}"
        if s["kind"] == "PGM":
            st = "System" if s["target"] in SYSTEM_PGMS else ("Resolved" if s["target"] in inv else "Unresolved")
            rows.append((relpath, frm, "EXEC-PGM", s["target"], s["cond"] or "-", s["line"], st, "C"))
        else:
            ov = {k: v for k, v in s["parms"].items() if k != "COND"}
            st = "Resolved" if s["target"] in inv else "Unresolved"
            rows.append((relpath, frm, "EXEC-PROC", s["target"], ",".join(f"{k}={v}" for k, v in ov.items()) or "-", s["line"], st, "C"))
        # STEP-NEXT
        if s["cond"] and prev is not None:
            m = re.match(r"\((\d+),(\w+),(\w+)\)", s["cond"])
            q = s["cond"]
            if m and m.group(2) == "LT":
                q = f"COND={s['cond']}: {s['name']} bypassed when {m.group(3)} RC > {m.group(1)}"
            rows.append((relpath, f"{job}/{m.group(3)}" if m else f"{job}/{prev['name']}", "STEP-NEXT", f"{job}/{s['name']}", q, s["line"], "Resolved", "C"))
        if s["ifc"]:
            cond, ifno, iftext = s["ifc"]
            ref = re.match(r"(\w+)\.", cond)
            rows.append((relpath, f"{job}/{ref.group(1)}" if ref else f"{job}/{prev['name']}", "STEP-NEXT",
                         f"{job}/{s['name']}", f"IF ({cond}) THEN", ifno, "Resolved", "C"))
        order = 0
        for dd in s["dds"]:
            ddf = f"{frm}/{dd['name']}"
            if dd["name"] in ("STEPLIB", "JOBLIB") and dd["dsn"]:
                rows.append((relpath, ddf, "STEPLIB-JOBLIB", dd["dsn"], f"order {dd['order']}", dd["line"], dsn_status(dd["dsn"]), "C"))
                continue
            if "." in dd["name"] and not dd["name"].startswith("SYS"):
                # override of a PROC step DD: PROCSTEP.DDNAME
                ps, dn = dd["name"].split(".", 1)
                pname = None
                rows.append((relpath, ddf, "PROC-DD-override", f"{s['target']}/{ps}/{dn}", "override", dd["line"], "Resolved", "C"))
            if dd["dummy"] or dd["sysout"] or dd["instream"]:
                # in-stream utility cards and SYSTSIN
                for no, tx in dd["data"]:
                    mm = re.search(r"RUN\s+PROGRAM\((\w+)\)(?:\s+PLAN\((\w+)\))?", tx)
                    if mm:
                        rows.append((relpath, frm, "RUN-PROGRAM", mm.group(1), "SYSTSIN", no, "Resolved" if mm.group(1) in inv else "Unresolved", "C"))
                        if mm.group(2):
                            rows.append((relpath, frm, "USES-PLAN", mm.group(2), "SYSTSIN", no, "Resolved", "C"))
                    md = re.match(r"\s*DEFINE\s+(GDG|CLUSTER)\s*\(\s*NAME\(([^)]+)\)(.*)", tx)
                    if md:
                        kind, name, tail = md.groups()
                        q = (kind + " " + " ".join(re.findall(r"(INDEXED|KEYS\([^)]*\)|LIMIT\(\d+\))", tail))).strip()
                        rows.append((relpath, frm, "IDCAMS-DEFINE", name, q, no, "Resolved", "C"))
                continue
            if not dd["dsn"]:
                continue
            dsn = dd["dsn"]
            if dsn.startswith("*."):
                # backreference: *.STEP.DD or *.STEP.PROCSTEP.DD
                parts = dsn[2:].split(".")
                tstep = stepbyname.get(parts[0])
                target = None
                if tstep:
                    want = ".".join(parts[1:])
                    for d2 in tstep["dds"]:
                        if d2["name"] == want:
                            target = d2
                    if target is None and len(parts) == 2:
                        for d2 in tstep["dds"]:
                            if d2["name"] == parts[1]:
                                target = d2
                if target is not None and target["dsn"]:
                    base, gen = gdg(target["dsn"])
                    q = f"{'gen ' + gen + '; ' if gen else ''}DD-backref {dsn}"
                    rows.append((relpath, ddf, "DSN-read", base, q, dd["line"], "Resolved", "C"))
                continue
            m = re.match(r"(.+)\((\w+)\)$", dsn)
            if m and not re.match(r"[+-]?\d+$", m.group(2)) and dd["name"] == "SYSIN":
                rows.append((relpath, ddf, "CTL-CARD", m.group(2), dsn, dd["line"], "Resolved" if m.group(2) in inv else "Unresolved", "C"))
                continue
            edge, lab = dsn_edge(dd)
            base, gen = gdg(dsn)
            if edge:
                rows.append((relpath, ddf, edge, base, f"gen {gen}" if gen else f"DISP={dd['disp']}", dd["line"], dsn_status(base), lab))
        prev = s
    return rows, (meta, steps)


# ---------------------------------------------------------------- instance expansion
def instance_rows(jobrel, jobmeta, jobsteps, procdata, inv):
    job = jobmeta.get("job")
    rows = []
    for s in jobsteps:
        if s["kind"] != "PROC" or s["target"] not in procdata:
            continue
        prel, (pmeta, psteps) = procdata[s["target"]]
        defaults = dict(pmeta.get("defaults", {}))
        overrides = {k: v for k, v in s["parms"].items() if k != "COND"}
        setvals = jobmeta["set"]
        def resolve(txt):
            used_set = False
            def sub(m):
                nonlocal used_set
                name = m.group(1)
                if name in overrides:
                    return overrides[name]
                if name in setvals:
                    used_set = True
                    return setvals[name]
                return defaults.get(name, m.group(0))
            out = re.sub(r"&(\w+)\.?", sub, txt)
            return out, used_set
        ddov = {}
        for dd in s["dds"]:
            if "." in dd["name"]:
                ps, dn = dd["name"].split(".", 1)
                ddov[(ps, dn)] = dd
        for ps in psteps:
            frm = f"{job}/{s['name']}/{ps['name']}"
            if ps["kind"] == "PGM":
                st = "System" if ps["target"] in SYSTEM_PGMS else ("Resolved" if ps["target"] in inv else "Unresolved")
                rows.append(("INSTANCE", frm, "EXEC-PGM", ps["target"], "-", f"{prel}:{ps['line']}", st, "C"))
            for dd in ps["dds"]:
                if not dd["dsn"] or dd["sysout"] or dd["dummy"]:
                    continue
                override = ddov.get((ps["name"], dd["name"]))
                dsn = override["dsn"] if override else dd["dsn"]
                txt, used_set = resolve(dsn)
                # '..' collapses to '.' after substitution
                txt = txt.replace("..", ".")
                if dd["name"] in ("STEPLIB", "JOBLIB"):
                    rows.append(("INSTANCE", f"{frm}/{dd['name']}", "STEPLIB-JOBLIB", txt, "-", f"{prel}:{dd['line']}", dsn_status(txt), "C"))
                    continue
                edge, lab = dsn_edge(dd if not override else {**dd, "disp": override["disp"] or dd["disp"]})
                base, gen = gdg(txt)
                if edge:
                    q = "overridden at %s:%d" % (jobrel, override["line"]) if override else ("symbolic from SET" if used_set else "-")
                    rows.append(("INSTANCE", f"{frm}/{dd['name']}", edge, base, q, f"{prel}:{dd['line']}", dsn_status(base), "I" if used_set else lab))
    return rows


# ---------------------------------------------------------------- COBOL
def cobol_clean(lines):
    out = []
    for i, ln in enumerate(lines, 1):
        if len(ln) > 6 and ln[6] == "*":
            continue
        out.append((i, ln[7:] if len(ln) > 7 else ln.strip()))
    return out


def stmt_blocks(cl, marker):
    """Join EXEC ... END-EXEC statements; returns (start_line, text)."""
    res, i = [], 0
    while i < len(cl):
        no, tx = cl[i]
        if re.search(rf"EXEC\s+{marker}\b", tx):
            text = tx
            j = i
            while "END-EXEC" not in text and j + 1 < len(cl):
                j += 1
                text += " " + cl[j][1].strip()
            res.append((no, " ".join(text.split())))
            i = j
        i += 1
    return res


def cobol_rows(path, inv, relpath):
    lines = read(path)
    cl = cobol_clean(lines)
    prog = None
    rows = []
    sel = {}
    section = ""
    for no, tx in cl:
        m = re.search(r"PROGRAM-ID\.\s+(\w+)", tx)
        if m:
            prog = m.group(1)
    me = prog or member_name(path)
    # file name -> DD
    for no, tx in cl:
        m = re.search(r"SELECT\s+(\S+)\s+ASSIGN\s+TO\s+(\w+)", tx)
        if m:
            sel[m.group(1)] = m.group(2)
            rows.append((relpath, me, "SELECT-ASSIGN", f"DD:{m.group(2)}", m.group(1), no, "Resolved", "C"))
    values = {}
    moves = {}
    for no, tx in cl:
        m = re.search(r"SECTION\.", tx)
        if m:
            section = tx.strip().rstrip(".")
        m = re.match(r"\s*\d+\s+(\S+)\s+PIC\s+\S+\s+VALUE\s+'(\w+)'", tx)
        if m:
            values[m.group(1)] = (m.group(2), no)
        m = re.match(r"\s*MOVE\s+'(\w+)'\s+TO\s+(\S+)", tx)
        if m and not m.group(2).startswith("MQOD"):
            moves.setdefault(m.group(2), []).append((m.group(1), no))
        m = re.match(r"\s*COPY\s+(\w+)(\s+REPLACING\s+==(\S+)==\s+BY\s+==(\S+)==)?", tx)
        if m:
            name = m.group(1)
            edge = "COPY-REPLACING" if m.group(2) else "COPY"
            q = (f"{m.group(3)} -> {m.group(4)}; " if m.group(2) else "") + section
            rows.append((relpath, me, edge, name, q, no, "Resolved" if name in inv else "Unresolved", "C"))
    for no, text in stmt_blocks(cl, "SQL"):
        m = re.search(r"INCLUDE\s+(\w+)", text)
        if m:
            nm = m.group(1)
            st = "System" if nm in SYSTEM_COPY else ("Resolved" if nm in inv else "Unresolved")
            rows.append((relpath, me, "SQL-INCLUDE", nm, "-" if st == "System" else "WORKING-STORAGE SECTION", no, st, "C"))
            continue
        m = re.search(r"DECLARE\s+(\S+)\s+TABLE", text)
        if m:
            rows.append((relpath, me, "DCLGEN-DECLARES", m.group(1), "-", no, "Resolved", "C"))
            continue
        m = re.search(r"\bUPDATE\s+(\S+)", text)
        if m:
            rows.append((relpath, me, "TABLE-write", m.group(1), "UPDATE", next(n for n, t in cl if n >= no and "UPDATE" in t), "Resolved", "C"))
            continue
        m = re.search(r"INSERT\s+INTO\s+(\S+)", text)
        if m:
            rows.append((relpath, me, "TABLE-write", m.group(1), "INSERT", next(n for n, t in cl if n >= no and "INSERT" in t), "Resolved", "C"))
            continue
        m = re.search(r"DELETE\s+FROM\s+(\S+)", text)
        if m:
            rows.append((relpath, me, "TABLE-write", m.group(1), "DELETE", no, "Resolved", "C"))
            continue
        m = re.search(r"\bSELECT\b.*?\bFROM\s+(\S+)", text)
        if m:
            rows.append((relpath, me, "TABLE-read", m.group(1), "SELECT", next(n for n, t in cl if n >= no and "SELECT" in t), "Resolved", "C"))
    for no, text in stmt_blocks(cl, "CICS"):
        if re.search(r"\b(SEND|RECEIVE)\s+MAP\('(\w+)'\)", text):
            mm = re.search(r"(SEND|RECEIVE)\s+MAP\('(\w+)'\)", text)
            rows.append((relpath, me, "CICS-MAP", mm.group(2), f"{mm.group(1)} MAP", no, "Resolved", "C"))
        mm = re.search(r"\b(LINK|XCTL)\s+PROGRAM\('(\w+)'\)", text)
        if mm:
            rows.append((relpath, me, "CICS-LINK" if mm.group(1) == "LINK" else "CICS-XCTL", mm.group(2), "-", no, "Resolved" if mm.group(2) in inv else "Unresolved", "C"))
        mm = re.search(r"\b(WRITEQ|READQ)\s+(TS|TD)\s+QUEUE\('(\w+)'\)", text)
        if mm:
            rows.append((relpath, me, f"CICS-{mm.group(2)}Q", mm.group(3), mm.group(1), no, "Resolved", "C"))
        mm = re.search(r"\bRETURN\s+TRANSID\('(\w+)'\)", text)
        if mm:
            rows.append((relpath, me, "CICS-RETURN-TRANSID", mm.group(1), "-", no, "Resolved", "C"))
        mm = re.search(r"\b(READ|WRITE|REWRITE|DELETE|STARTBR)\s+FILE\('(\w+)'\)", text)
        if mm:
            rows.append((relpath, me, "CICS-FILE", mm.group(2), mm.group(1), no, "Resolved", "C"))
    # CALLs
    lastq = None
    for idx, (no, tx) in enumerate(cl):
        m = re.match(r"\s*MOVE\s+'([\w.]+)'\s+TO\s+MQOD-OBJECTNAME", tx)
        if m:
            lastq = m.group(1)
        m = re.match(r"\s*CALL\s+'(\w+)'", tx)
        if m:
            nm = m.group(1)
            if nm in MQ_VERBS:
                if nm == "MQGET" and lastq:
                    rows.append((relpath, me, "QUEUE-get", lastq, "MQGET", no, "Resolved", "C"))
                if nm in ("MQPUT", "MQPUT1") and lastq:
                    rows.append((relpath, me, "QUEUE-put", lastq, nm, no, "Resolved", "C"))
                continue
            rows.append((relpath, me, "CALL-static", nm, "-", no, "Resolved" if nm in inv else "Unresolved", "C"))
            continue
        m = re.match(r"\s*CALL\s+([A-Z][\w-]*)", tx)
        if m:
            var = m.group(1)
            cands = []
            if var in values:
                cands.append(values[var][0])
            cands += [v for v, _ in moves.get(var, [])]
            uniq = list(dict.fromkeys(cands))
            if len(uniq) == 1 and var in values and not moves.get(var):
                rows.append((relpath, me, "CALL-dynamic", uniq[0], f"{var} VALUE", no, "Resolved" if uniq[0] in inv else "Unresolved", "C"))
            elif uniq:
                for u in uniq:
                    rows.append((relpath, me, "CALL-dynamic", u, f"{var} candidate", no, "Resolved" if u in inv else "Unresolved", "I"))
            else:
                rows.append((relpath, me, "CALL-dynamic", var, f"{var} no visible value", no, "Dynamic-unknown", "C"))
    # SORT USING / GIVING
    for idx, (no, tx) in enumerate(cl):
        if re.match(r"\s*SORT\s+\S+", tx):
            blob = " ".join(t for _, t in cl[idx:idx + 3])
            mu = re.search(r"USING\s+(\S+)", blob)
            mg = re.search(r"GIVING\s+(\S+)", blob)
            if mu and mu.group(1) in sel:
                rows.append((relpath, me, "SORT-USING-GIVING", f"DD:{sel[mu.group(1)]}", f"USING {mu.group(1)}", no, "Resolved", "C"))
            if mg and mg.group(1) in sel:
                rows.append((relpath, me, "SORT-USING-GIVING", f"DD:{sel[mg.group(1)]}", f"GIVING {mg.group(1)}", no, "Resolved", "C"))
    return rows


def copybook_rows(path, inv, relpath):
    rows = []
    me = member_name(path)
    for no, ln in enumerate(read(path), 1):
        m = re.match(r"\s*COPY\s+(\w+)\.", ln)
        if m:
            rows.append((relpath, me, "COPY", m.group(1), "nested", no, "Resolved" if m.group(1) in inv else "Unresolved", "C"))
    rows += cobol_rows(path, inv, relpath) if type_of(read(path)) == "DCLGEN" else []
    return rows


def ddl_rows(path, relpath):
    rows = []
    cur = None
    for no, ln in enumerate(read(path), 1):
        m = re.match(r"\s*CREATE\s+TABLE\s+(\S+)", ln, re.I)
        if m:
            cur = m.group(1)
        m = re.match(r"\s*CREATE\s+(UNIQUE\s+)?INDEX\s+(\S+)\s+ON\s+(\S+)", ln, re.I)
        if m:
            rows.append((relpath, m.group(2), "DDL-INDEX-OF", m.group(3), "UNIQUE" if m.group(1) else "-", no, "Resolved", "C"))
        m = re.search(r"REFERENCES\s+([\w.]+)", ln, re.I)
        if m and cur:
            rows.append((relpath, cur, "DDL-FK-REFERENCES", m.group(1), "-", no, "Resolved", "C"))
        m = re.match(r"\s*CREATE\s+VIEW\s+(\S+)\s+AS\s+SELECT.*?FROM\s+([\w.]+)", ln, re.I)
        if m:
            rows.append((relpath, m.group(1), "DDL-VIEW-OF", m.group(2), "-", no, "Resolved", "C"))
    return rows


# ---------------------------------------------------------------- driver
def main(root):
    files = []
    for d, _, fs in os.walk(root):
        for f in sorted(fs):
            p = os.path.join(d, f)
            rel = os.path.relpath(p, root).replace(os.sep, "/")
            if rel.startswith("docs-in/"):
                continue
            files.append((rel, p))
    types = {}
    for rel, p in files:
        try:
            types[rel] = type_of(read(p))
        except UnicodeDecodeError:
            types[rel] = "BINARY"
    inv = set()
    for rel, p in files:
        if rel.startswith("zowe-sim/"):
            continue
        t = types[rel]
        if t in ("JOB", "PROC", "JCLINC", "COBOL", "COPYBOOK", "DCLGEN", "CTLCARD", "BMS", "DDL", "UNKNOWN"):
            inv.add(member_name(p) if t != "JOB" and t != "PROC" else member_name(p))
    rows, procdata, jobdata = [], {}, {}
    for rel, p in files:
        t = types[rel]
        if t in ("JOB", "PROC"):
            r, data = jcl_rows(p, inv, None, rel)
            rows += r
            (procdata if t == "PROC" else jobdata)[member_name(p)] = (rel, data)
        elif t == "JCLINC":
            for no, ln in enumerate(read(p), 1):
                m = re.match(r"//(JOBLIB|STEPLIB)\s+DD\s+DSN=([^,\s]+)", ln)
                if m:
                    rows.append((rel, f"{member_name(p)}/{m.group(1)}", "STEPLIB-JOBLIB", m.group(2), m.group(1), no, dsn_status(m.group(2)), "C"))
        elif t == "COBOL":
            rows += cobol_rows(p, inv, rel)
        elif t in ("COPYBOOK", "DCLGEN"):
            rows += copybook_rows(p, inv, rel)
        elif t == "DDL":
            rows += ddl_rows(p, rel)
    for name, (rel, (meta, steps)) in jobdata.items():
        rows += instance_rows(rel, meta, steps, procdata, inv)
    for r in rows:
        print(" | ".join(str(x) for x in r))
    sys.stderr.write("types: " + ", ".join(f"{k}={v}" for k, v in sorted(types.items())) + "\n")


if __name__ == "__main__":
    main(sys.argv[1])
