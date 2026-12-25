"""Fills the test note of the step on equal top speeds and 1/137. Usage: eq_mkprereg.py <template> <repository root> <clock> <out>"""
import sys, re, os, glob
tpl, root, clock, out = sys.argv[1:5]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
def find(f, exc): h = [i + 1 for i, l in enumerate(open(os.path.join(root, f), encoding="utf-8").read().split("\n")) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
S = [(one("2026-12-25_one-supply-for-every-part-keeps*_result.md"), "light's stiffness"), (one("2026-12-24_nothing-in-the-matched*_result.md"), "| Electric store at the electron's length, as inverse charge strength | 7.78 | 7.69 |"),
     (one("2026-12-22_contact-pattern-medium-whole-turns-and-h_result.md"), "\\alpha_{\\text{cell}}\\;\\alpha_{\\text{sphere}}"), (one("2026-12-22_impedance-ratios*_note.md"), "1. **Only one energy scale.**".replace("**", "")),
     (one("2026-12-24_does-an-end-that-reaches*_prereg.md"), "$T=6$, $L=W=1$, $D=3$, $S=\\frac12$, so $M=\\sqrt2\\,T\\sin\\varphi=6$"), ("manuscript/ave-kb/vol2/particle-physics/ch06-electroweak-higgs/q-g20f-vacuum-polarization.md", "returned **WRONG-FORM**".replace("**", ""))]
t = open(tpl, encoding="utf-8").read().replace("<<CLOCK>>", clock).replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in S)); assert "<<" not in t
fixed = [x for x in t.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', x)]; assert [x[2:6] for x in fixed] == ["Q%d" % n for n in range(260, 266)] and all(x.count('"') == 2 for x in fixed)
open(out, "w", encoding="utf-8").write(t.rstrip("\n") + "\n"); print("written", len(t.split("\n")), "lines")
