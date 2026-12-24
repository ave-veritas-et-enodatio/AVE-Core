"""writes the test note of the step on a boundary that differs from place to place.
Usage: va_mkprereg.py <out note> <template> <repository root> <clock> <expected.json>"""
import os, sys, re, glob, json, numpy as np
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
g = [(one("2026-12-24_the-boundary-alone-carries*_result.md"), "The weight is the mean bend to 0.003,"), (one("2026-12-24_a-melted-skin-does-not*_result.md"), "carried light at speeds that differ by more than two parts in $10^{13}$, light of 2.5 PeV")]
E = json.load(open(sys.argv[5])); P = E["fit"]; bends = "| Mean bend | " + " | ".join("%.3f" % np.polyval(P, c) for c in (.1, .2, .3, .4, .5)) + " |"
rows = [c for c in E["cases"] if (c["c0"], c["c1"], c["edges"]) in ((.25, .25, 4), (.15, .15, 2), (0, .25, 4))]; assert len(rows) == 3; L = "\n".join("| %.2f | %.2f | %d | %.3f | %.3f | %.3f | %.3f | %.3f |" % (c["c0"], c["c1"], c["edges"], abs(c["mean"]), c["low"] + 0.0, c["high"], abs(c["line"][0]), abs(c["line"][2])) for c in rows).replace("-0.000", "0.000")
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in g)).replace("<<CLOCK>>", sys.argv[4]).replace("<<BENDS>>", bends).replace("<<LINE>>", L); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 6 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T.rstrip("\n") + "\n"); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
