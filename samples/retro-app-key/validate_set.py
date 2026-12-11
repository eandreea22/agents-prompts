"""Gates for a retro set: python -I validate_set.py <path to retro/<APP>> [<path to the retro-app folder>]
Checks the invariants of graph-assembly.md and retro-code-rows.md on any set (the golden one, or one a run produced)."""
import os, re, sys, glob, collections

root = sys.argv[1]
fails = []
def check(name, ok, detail=""):
    print(("PASS  " if ok else "FAIL  ") + name + ((" - " + detail) if detail and not ok else ""))
    if not ok: fails.append(name)

def rows(path):
    out = []
    for l in open(path, encoding="utf-8"):
        if l.startswith("|") and not l.startswith("|---"):
            out.append([c.strip() for c in l.strip().strip("|").split("|")])
    return out[1:] if out else out

edges = []
for f in sorted(glob.glob(os.path.join(root, "edges", "B*.md"))):
    for r in rows(f):
        edges.append(r)
ids = [e[0] for e in edges]
check("edge IDs are unique", len(ids) == len(set(ids)), str([i for i, n in collections.Counter(ids).items() if n > 1][:5]))
check("edge ID shape E-Bnnn-nnn", all(re.fullmatch(r"E-B\d{3}-\d{3,}", i) for i in ids))
check("every edge file is named by its batch", all(e[0].split("-")[1] == os.path.basename(f)[:-3]
      for f in glob.glob(os.path.join(root, "edges", "B*.md")) for e in rows(f)))

# reverse rows invert forward rows
fw = {e[0]: e for e in edges}
rv = []
for f in glob.glob(os.path.join(root, "reverse", "*.md")):
    hdr = None
    for l in open(f, encoding="utf-8"):
        if not l.startswith("|") or l.startswith("|---"):
            hdr = None if not l.startswith("|") else hdr
            continue
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if c[:1] == ["To"]:
            hdr = c
        elif hdr and hdr == ["To", "Edge", "From", "Qualifier", "Edge ID"]:
            rv.append(c)
rv = [r for r in rv if r and r[0] != "To"]
bad = [r for r in rv if r[4] not in fw or fw[r[4]][4] != r[0] or fw[r[4]][3] != r[1] or fw[r[4]][2] != r[2]]
check("every reverse row inverts a forward row", not bad, str(bad[:2]))
rvids = {r[4] for r in rv}
missing = [e[0] for e in edges if e[3] != "STEP-NEXT" and e[0] not in rvids]
check("every forward row (but STEP-NEXT) has a reverse row", not missing, str(missing[:3]))

# inventory = extracted = carded
inv = rows(os.path.join(root, "inventory.md"))
members = [r[0] for r in inv]
check("inventory has no duplicate member", len(members) == len(set(members)))
cards = [os.path.basename(p)[:-3] for p in glob.glob(os.path.join(root, "members", "*", "*.md"))]
cardpath = {os.path.basename(p)[:-3]: p for p in glob.glob(os.path.join(root, "members", "*", "*.md"))}
check("inventory = carded", sorted(members) == sorted(cards), f"{len(members)} vs {len(cards)}")
check("every inventory status is Carded in a finished set", all(r[8] == "Carded" for r in inv))
files_with_edges = {e[1] for e in edges if not e[2].startswith("STK") or True}
canon = {r[3] for r in inv}
check("every edge file value is a canonical file", {e[1] for e in edges} <= canon, str(sorted({e[1] for e in edges} - canon)))
no_edge = [r[0] for r in inv if r[3] not in {e[1] for e in edges}]
leaf_ok = all(r[1] in ("Copybook", "Control card", "BMS", "Unknown - To be confirmed", "DCLGEN") and "No forward edge." in open(cardpath[r[0]], encoding="utf-8").read() for r in inv if r[3] not in {e[1] for e in edges})
check("a member with no edge is a leaf type and its card says so; JOB/PROC/COBOL/DDL members always have edges", leaf_ok, str(no_edge))

# unresolved targets: exactly one Q block names each (header layout free: "Q-04 Blocking" or "Q-04 [Blocking]")
rn = open(os.path.join(root, "required-next.md"), encoding="utf-8").read()
blocks = [b for b in re.split(r"\n\s*\n", rn) if re.match(r"\s*Q-\d+\b", b)]
unres = sorted({e[4] for e in edges if e[7] in ("Unresolved", "Dynamic-unknown")})
for t in unres:
    n = sum(1 for b in blocks if re.search(r"(?<![\w.-])" + re.escape(t) + r"(?![\w.-])", b))
    check(f"unresolved {t} has exactly one Q-nn", n == 1, str(n))
qids = [re.match(r"\s*(Q-\d+)", b).group(1) for b in blocks]
check("Q ids unique and ascending", qids == sorted(set(qids)) and len(qids) == len(set(qids)))
sev = [re.search(r"Non-blocking|Blocking", b).group(0) for b in blocks]
check("Blocking items first", sev == sorted(sev, key=lambda s: s != "Blocking"))
check("every Q item has Status and Answer and Date", all(all(k in b for k in ("Status:", "Answer:", "Date:")) for b in blocks))
# mermaid
def mer_nodes_edges(txt):
    blocks = re.findall(r"```mermaid\n(.*?)```", txt, re.S)
    out = []
    for b in blocks:
        n = re.findall(r'^\s+(\w+)\["([^"]+)"\]', b, re.M)
        e = re.findall(r"--[->|\w]*>", b)
        out.append((n, len(re.findall(r"-->", b))))
    return out
alltext = "\n".join(e[2] + " " + e[4] for e in edges)
nodebad = []
for f in glob.glob(os.path.join(root, "flows", "*.md")):
    for nodes, ne in mer_nodes_edges(open(f, encoding="utf-8").read()):
        if len(nodes) > 30 or ne > 50:
            nodebad.append((f, "size", len(nodes), ne))
        base = os.path.basename(f)
        for _, label in nodes:
            known = any(label == e[2] or label == e[4] or label == "/".join(e[2].split("/")[:2]) or label == e[2].split("/")[0] for e in edges)
            if not known and not base.startswith("_network"):
                nodebad.append((base, label))
            if base.startswith("_network") and not any(label in (e[2].split("/")[0],) for e in edges):
                nodebad.append((base, label))
check("every Mermaid node exists in the edge files; size within 30 nodes / 50 edges", not nodebad, str(nodebad[:3]))
jobs = [r[0] for r in inv if r[1] == "JOB"]
check("every job has a flow page", all(os.path.exists(os.path.join(root, "flows", j + ".md")) for j in jobs))

# label discipline
lab = [e[8] for e in edges]
check("no Confirmed label on an Inference edge shape", all(not (e[3] in ("JOB-FEEDS-JOB", "DOC-MENTIONS") and e[8].startswith("Confirmed")) for e in edges))
nets = glob.glob(os.path.join(root, "flows", "_network-*.md"))
links = [r for f in nets for r in rows(f) if len(r) == 4]
check("every derived job link is labelled Inference", all(r[3].startswith("Inference") for r in links), str(len(links)))
# sizes
big = [(p, os.path.getsize(p)) for p in glob.glob(os.path.join(root, "**", "*.md"), recursive=True) if os.path.getsize(p) > 40 * 1024]
check("no file over 40 KB", not big, str(big))
over = [os.path.basename(f) for f in glob.glob(os.path.join(root, "edges", "*.md")) if len(rows(f)) > 300]
check("no edge file over 300 rows", not over, str(over))
# fixed words / no forbidden labels
alltxt = "\n".join(open(p, encoding="utf-8").read() for p in glob.glob(os.path.join(root, "**", "*.md"), recursive=True))
check("every edge label is `Confirmed` (no score) or `Inference (n)`", all(l == "Confirmed" or re.fullmatch(r"Inference \(\d+\)", l) for l in lab), str([l for l in lab if not (l == "Confirmed" or re.fullmatch(r"Inference \(\d+\)", l))][:3]))
check("every Inference score is 0-100", all(0 <= int(re.search(r"\((\d+)\)", l).group(1)) <= 100 for l in lab if l.startswith("Inference")))
check("'unused' is never written", "unused" not in alltxt.lower().replace("never call", ""))
check("no source library path in the set (the set is never inside a source folder)", "/retro-app/" not in root.replace("\\", "/") + "/" or "retro/stk" in root.replace("\\", "/"))
print("\n%d FAILED" % len(fails) if fails else "\nALL PASS")
sys.exit(1 if fails else 0)
