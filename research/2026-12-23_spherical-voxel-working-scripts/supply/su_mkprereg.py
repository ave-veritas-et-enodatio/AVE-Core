"""Fills the test note of the step on one supply for every part. Usage: su_mkprereg.py <template> <repository root> <clock> <out>"""
import sys, re, os, glob
tpl, root, clock, out = sys.argv[1:5]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
def find(f, exc): h = [i + 1 for i, l in enumerate(open(os.path.join(root, f), encoding="utf-8").read().split("\n")) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
S = [(one("2026-12-25_the-whole-list-fits-on-one-medium*_result.md"), "A bridge fed from a single source does not care how the source drifts"), (one("2026-12-24_does-an-end-that-reaches*_prereg.md"), "$T=6$, $L=W=1$, $D=3$, $S=\\frac12$, so $M=\\sqrt2\\,T\\sin\\varphi=6$"),
     (one("2026-12-24_does-an-end-that-reaches*_prereg.md"), "The largest $K_n$ comes first"), ("manuscript/ave-kb/CLAUDE.md", "scale together by the same factor so $Z_0$ stays invariant"),
     ("manuscript/ave-kb/claim-quality.md", "(strong EM field only): only $\\varepsilon$ scales by $S$"), ("src/ave/core/constants.py", "E_YIELD: float = V_YIELD / L_NODE  # ≈ 1.13e17 V/m")]
t = open(tpl, encoding="utf-8").read().replace("<<CLOCK>>", clock).replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in S)); assert "<<" not in t
fixed = [x for x in t.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', x)]; assert [x[2:6] for x in fixed] == ["Q%d" % n for n in range(254, 260)] and all(x.count('"') == 2 for x in fixed)
open(out, "w", encoding="utf-8").write(t.rstrip("\n") + "\n"); print("written", len(t.split("\n")), "lines")
