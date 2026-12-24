"""Writes the test note of the added lines on expansion, churn and a twist at every contact.
Usage: linkage_mkprereg.py <out note> <template> <repository root> <clock>"""
import os, sys, re, glob
root = sys.argv[3]
def find(f, exc):
    L = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(L) if exc in l]; assert len(h) >= 1, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
HR = one("2026-12-23_both-hands-at-one-level-found*_result.md"); CR = one("2026-12-23_a-voxel-with-a-core-the-exchange*_result.md"); OR = one("2026-12-24_is-it-the-surface-that-fills-in-kind*_result.md")
FR = one("2026-12-24_can-the-contact-angles-alone*_prereg.md")
g = [(FR, "**The background.** Every ring at half a turn. Angles of nought and half a turn, laid on the contacts, do it on simple cubic and"),
     (HR, "ring comes back as itself with a minus sign, to $5.0\\times10^{-16}$ (*added after*). So these are"),
     (HR, "after*). It grows in proportion: 0.1047 and 0.0403 hops for each degree."),
     (CR, "a sphere carries a turn about the same line, in the same proportion, in every")]
src = ["Carried from the branch:", ""] + ['- `%s`:%d: "%s"' % (f, find(f, e), e.replace("**", "")) for f, e in g]
T = open(sys.argv[2], encoding="utf-8").read().replace("<<SOURCES>>", "\n".join(src)).replace("<<CLOCK>>", sys.argv[4]); assert "<<" not in T
fixed = [l for l in T.split("\n") if re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)]
assert len(fixed) == 7 and all(l.count('"') == 2 for l in fixed), len(fixed)
open(sys.argv[1], "w", encoding="utf-8").write(T); print("written", len(T.split("\n")), "lines;", len(fixed), "fixed lines")
