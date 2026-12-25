"""Fills the result note of the step on equal top speeds and 1/137, from the saved outputs in this folder. Usage: eq_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob
F, root, clock, prereg, commit, out = sys.argv[1:7]; J = lambda n: json.load(open(os.path.join(F, n + ".json")))
def find(f, exc): h = [i + 1 for i, l in enumerate(open(os.path.join(root, f), encoding="utf-8").read().split("\n")) if exc in l.replace("**", "")]; assert h, (f, exc); return h[0]
def one(p): r_ = glob.glob(os.path.join(root, "research", p)); assert len(r_) == 1, (p, r_); return os.path.relpath(r_[0], root)
S, N, G, M = J("sum"), J("nets"), J("rings"), J("matter"); nets = ("cubic", "four-port", "three-port"); sp = {int(k): v for k, v in S["top speeds over v"].items()}; fine = S["carried on to fine grains"]; need = [v[0] for v in S["stiffness needed over D"].values()]; T = S["shares of the sea, store and stiffness"]; A = S["all 24 ways"]; g = S["growth for each halving, mean of the two sides"]; side = S["growth for each halving, each side"]
assert all(N[n]["largest entry of places against rings"] == 0 and N[n]["entries of one contact's move"] == [-1, 1] for n in nets)
assert all(abs(N[n]["4 pi alpha over sqrt(U/J)"] - 1) < .01 and all(abs(v / N[n]["formula"] - 1) < .01 for v in N[n]["light's two speeds over d sqrt(UJ)"]) for n in nets)
assert .69 < sp[7] < .73 and all(.6 < v < .7 for v in fine.values()) and all(2.0 < v < 2.6 for v in need)
four = [x for s in T[".5"].values() for x in s]; assert max(four) > 1 and min(four) > .1 and max(x for s in A.values() for x in s) < 5; steps = [x for s in side.values() for q in s for x in q[:2]]; assert not all(abs(x / .1471 - 1) < .15 for x in steps)
assert G["four-port"]["stiffness over the move at V = ports t"] < .05 and G["four-port"]["one over the strength at equal speeds"] < 1.5 and 35 < M["without the W"] < 55 and 12 < M["with the W"] < 35
bulk = max(s[1] for s in A.values()); f = lambda x, n=2: (f"%.{n}f" % x).replace("-", "$-$")
V = dict(Q260="**Holds.** Nought in all entries on all three.", Q261="**Holds.** To 0.1 per cent.", Q262="**Holds.** %.3f; %.2f to %.2f; %.1f to %.1f." % (sp[7], min(fine.values()), max(fine.values()), min(need), max(need)),
  Q263="**Fails.** *Shares:* %.2f to %.2f, so one of four is over 1. *Halving:* **fails,** from %s to %s in place of 0.147. *All 24 ways:* holds, at most %.2f." % (min(four), max(four), f(min(steps)), f(max(steps)), bulk),
  Q264="**Holds.** %.3f, and %.2f." % (G["four-port"]["stiffness over the move at V = ports t"], G["four-port"]["one over the strength at equal speeds"]), Q265="**Holds.** %.0f and %.0f." % (M["without the W"], M["with the W"]))
fz = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    q = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', x)
    if q: fz.append('- Frozen (%s): "%s" %s' % (q.group(1), q.group(2), V[q.group(1)]))
assert len(fz) == 6
C = [(one("2026-12-25_one-supply-for-every-part-keeps*_result.md"), "Then two of the four parts are one, two ratios are left, and equal top speeds would fix 1/137 as a pure number of shape."), (one("2026-12-24_nothing-in-the-matched*_result.md"), "| Electric store at the electron's length, as inverse charge strength | 7.78 | 7.69 |"), (one("2026-12-24_nothing-in-the-matched*_result.md"), "| Kinds of whole charge needed for 1/137 | 18 | 18 |"),
     (one("2026-12-22_contact-pattern-medium-whole-turns-and-h_result.md"), "\\alpha_{\\text{cell}}\\;\\alpha_{\\text{sphere}}"), (one("2026-12-22_impedance-ratios*_note.md"), "that is the spin-ice case. Its value there is near 0.1".replace("that", "This")), ("manuscript/ave-kb/vol2/particle-physics/ch06-electroweak-higgs/q-g20f-vacuum-polarization.md", "returned WRONG-FORM")]
J3 = S["spread of lines on a contact"]; r3 = "root mean square at 1/137"; fast = [J(n)["speed of light fed by this sea alone, over v"] for n in ("sea_full_voxels_.5_13_.4", "sea_full_gaps_.5_13_.4")]; names = ("from 1/2 to 1/4", "to 1/8", "to 1/16", "to 1/32", "to 1/64"); lo, hi = M["with the W"], M["without the W"]
R = dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), SOURCES="\n".join('- `%s`:%d: "%s"' % (a, find(a, e), e) for a, e in C), NEED="%.1f to %.1f" % (min(need), max(need)), ALL="%.0f" % (bulk + 7.7), W="%.0f" % lo, NOW="%.0f" % hi, SPREAD="three",
  NETS="\n".join("| %s | %.3f | %.3f | %.4f |" % (n, N[n]["formula"], N[n]["light's two speeds over d sqrt(UJ)"][0], N[n]["4 pi alpha over sqrt(U/J)"]) for n in nets), SPEEDS="%.3f, %.3f and %.3f" % (sp[5], sp[6], sp[7]), FINE="%.2f" % fine["line through all three"], EQUAL="%.0f to %.0f" % (min(S["one over the strength if the stiffness were D itself, own part only"].values()), max(S["one over the strength if the stiffness were D itself, own part only"].values())),
  SMALL="%.2f" % G["four-port"]["one over the strength at equal speeds"], BULK="%.1f and %.1f" % (A["voxels"][1], A["gaps"][1]), ST="%.2f and %.2f" % (A["voxels"][1], A["gaps"][1]), SO="%.2f and %.2f" % (A["voxels"][0], A["gaps"][0]), FAST="%.1f to %.1f" % (min(fast), max(fast)), HALF="\n".join("| %s | %.3f | %.3f |" % (n, a, b) for n, a, b in zip(names, *g)),
  EDGE="%.0f to %.0f" % (5 + lo, 5 + hi), JIT="\n".join("| %s | %.1f | %.1f |" % (n, J3[n][r3], J3[n]["the same at 1/10"]) for n in nets)); assert all(2.9 < J3[n][r3] < 3.2 for n in nets)
X = open(os.path.join(F, "eq_note_template.txt"), encoding="utf-8").read()
for x, y in R.items(): assert "<<%s>>" % x in X, x; X = X.replace("<<%s>>" % x, y)
assert "<<" not in X, X[X.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(X.rstrip("\n") + "\n"); print("written", len(X.split("\n")), "lines")
