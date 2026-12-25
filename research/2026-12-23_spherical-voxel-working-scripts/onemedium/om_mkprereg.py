"""Fills the test note of the step that puts the whole list on one medium. Usage: om_mkprereg.py <template> <repository root> <clock> <out>"""
import sys, re, os, glob
tpl, root, clock, out = sys.argv[1:5]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
def find(f, exc): h = [i + 1 for i, l in enumerate(open(os.path.join(root, f), encoding="utf-8").read().split("\n")) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
S = [(one("2026-12-24_does-an-end-that-reaches*_prereg.md"), "An end costs $+\\frac12$ on one side of a wall and $-\\frac12$ on the other"), (one("2026-12-24_with-a-partner*_result.md"), "The two sides of the boundary can then be exactly alike."),
     (one("2026-12-24_half-spin-and-exclusion-both-come*_result.md"), "If one counts baryons plus leptons in place of charge, all fourteen fit"), (one("2026-12-24_stock-take-on-the-electrons-list*_note.md"), "both on one boundary has not been tried, and they may not fit"),
     (one("2026-12-24_one-electron-on-the-voxels-surface*_result.md"), "Electrons without weight then come in even numbers, never one.")]
t = open(tpl, encoding="utf-8").read().replace("<<CLOCK>>", clock).replace("<<SOURCES>>", "\n".join('- `%s`:%d: "%s"' % (f, find(f, e), e) for f, e in S)); assert "<<" not in t
fixed = [x for x in t.split("\n") if re.match(r'^- (Q\d+): "(.*)"\s*$', x)]; assert [x[2:6] for x in fixed] == ["Q%d" % n for n in range(246, 254)] and all(x.count('"') == 2 for x in fixed)
open(out, "w", encoding="utf-8").write(t.rstrip("\n") + "\n"); print("written", len(t.split("\n")), "lines")
