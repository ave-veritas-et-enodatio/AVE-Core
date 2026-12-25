"""Fills the test note of the step on the electron's latch. Usage: lt_mkprereg.py <template> <repository root> <clock> <out>"""
import sys, re, os, glob
tpl, root, clock, out = sys.argv[1:5]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
def find(f, exc): h = [i + 1 for i, l in enumerate(open(os.path.join(root, f), encoding="utf-8").read().split("\n")) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
S = [(one("2026-12-25_where-lines-break-by-themselves*_result.md"), "the lightest state of a plain end is single, has no spin and lies 3.515 lower than the lightest with the minus"), (one("2026-12-25_several-lines-on-every-contact*_result.md"), "One ring of four grains, all states of ends and lines, worked exactly."),
     (one("2026-12-25_an-end-that-reaches*_result.md"), "three more waves come only where an end costs −2.6."), (one("2026-12-25_data-sheet*_note.md"), "The count of exactly one electron (9CD) was made for one end at a time")]
t = open(tpl, encoding="utf-8").read().replace("<<CLOCK>>", clock).replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in S)); assert "<<" not in t
fixed = [x for x in t.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', x)]; assert [x[2:6] for x in fixed] == ["Q%d" % n for n in range(277, 281)] and all(x.count('"') == 2 for x in fixed)
open(out, "w", encoding="utf-8").write(t.rstrip("\n") + "\n"); print("written", len(t.split("\n")), "lines")
