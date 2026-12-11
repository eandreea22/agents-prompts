"""Diff the oracle against the hand-written key on (file, from, edge, to, line, status, label); qualifiers are free text."""
import sys, subprocess, os
here = os.path.dirname(os.path.abspath(__file__))
def parse(lines):
    out = []
    for l in lines:
        l = l.rstrip("\n")
        if not l.strip() or l.startswith("#"): continue
        p = [x.strip() for x in l.split(" | ")]
        out.append((p[0], p[1], p[2], p[3], p[5], p[6], p[7]))
    return out
key = parse(open(os.path.join(here, "expected-edges.txt"), encoding="utf-8"))
res = subprocess.run([sys.executable, "-I", os.path.join(here, "oracle.py"), os.path.join(here, "..", "retro-app")], capture_output=True, text=True, encoding="utf-8")
if res.returncode: print(res.stderr); sys.exit(2)
orc = parse(res.stdout.split("\n"))
ks, os_ = set(key), set(orc)
print(f"key rows {len(key)} (unique {len(ks)}), oracle rows {len(orc)} (unique {len(os_)})")
print("--- in key, not in oracle:"); [print("  ", r) for r in sorted(ks - os_)]
print("--- in oracle, not in key:"); [print("  ", r) for r in sorted(os_ - ks)]
sys.exit(0 if ks == os_ and len(key) == len(ks) and len(orc) == len(os_) else 1)
