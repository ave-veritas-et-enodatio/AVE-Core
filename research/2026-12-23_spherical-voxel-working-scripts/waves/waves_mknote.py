"""Fills the result note of the step on the three extra waves, from the saved outputs in this folder.
Usage: waves_mknote.py <folder of outputs> <repository root> <clock> <prereg> <commit> <out>"""
import sys, re, os, json, glob
F, root, clock, prereg, commit, out = sys.argv[1:7]; t = json.load(open(os.path.join(F, "waves_tests.json")))
def find(f, exc):
    q = open(os.path.join(root, f), encoding="utf-8").read().split("\n"); h = [i + 1 for i, l in enumerate(q) if exc in l]; assert h, (f, exc); return h[0]
def one(p): r = glob.glob(os.path.join(root, "research", p)); assert len(r) == 1, (p, r); return os.path.relpath(r[0], root)
def sci(v, n=1): m, e = (("%." + str(n) + "e") % abs(v)).split("e"); return "$%s\\times10^{%d}$" % (m, int(e))
q = lambda n: t["Q%d" % n]; assert all(q(n)["holds"] for n in (21, 22, 23, 24, 25, 27)) and not q(26)["holds"]; sc = t["scale"]; r26 = q(26)["rows"]; assert [r["inside"] for r in r26] == [True, False, False]
V = dict(
 Q21="**Holds** (bookkeeping). Largest difference %s hops, with contacts up to %.0f degrees off." % (sci(q(21)["largest_difference_of_levels"]), q(21)["largest_misturn_degrees"]),
 Q22="**Holds** (algebra). In the voxels' own frames every hop is a plain sign to %s, and the rate term is half the rate to %s." % (sci(q(22)["hop_in_own_frames_less_a_sign"]), sci(q(22)["rate_term_against_half_the_rate"])),
 Q23="**Holds.** $C=%.4f$; the least $\\sqrt{KI}$ is %.1f $\\hbar$." % (q(23)["C"], q(23)["least_sqrt_KI_over_hbar"]),
 Q24="**Holds.** $f=%s$ GeV against $3.4\\times10^{9}$ GeV: %.0f times." % (sci(sc["f_GeV"]).strip("$"), q(24)["ratio"]),
 Q25="**Holds.** Lost in %s seconds at 40 TeV, unless the wave is slower by less than %s." % (sci(q(25)["seconds_to_lose_it"]), sci(q(25)["no_loss_if_slower_by_less_than"])),
 Q26="**Fails, narrowly.** The three add %.3f. Inside for one published total, outside for two (section 4)." % q(26)["three"],
 Q27="**Holds** (bookkeeping once the twelve turns are seen). All sixteen voxels of the block and all pairs of neighbors are among the twelve; no push at 120 degrees; least stiffness equal to $P$ for three sizes of $P$.")
fz = []
for l in open(prereg, encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', l)
    if m: fz.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(fz) == 7
nf = ["| heat of the early universe, %s | $%.2f\\pm%.2f$, up to %.2f at 95 per cent | 3.044 and 0.080 make %.2f | %s: %.1f standard errors high, against %.1f without them |" % (r["name"], r["value"], r["error"], r["upper95"], r["with_three"], "allowed" if r["inside"] else "just outside", r["sigmas_with_three"], r["sigmas_without"]) for r in r26]
A = one("2026-12-24_a-twist-at-every-contact*_result.md"); g = [(A, "- **Three soft waves.** Turning every sphere by one and the same amount costs nothing, so slow waves of turning cost little. There"), (A, "- **Four copies, not two** (*mine*, by count): the two-part unit has each level of the one-part hop twice."), (A, "decides which way a contact counts as turned, and the signs are not settled. On diamond the wobble has to reach 60 degrees.")]
S = "\n".join(["Carried from the branch:", ""] + ['- `%s`:%d: "%s"' % (f, find(f, e), e.replace("**", "")) for f, e in g])
T = open(os.path.join(F, "waves_note_template.txt"), encoding="utf-8").read()
for a, b in dict(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(fz), RSTAR="%.0f" % q(24)["ratio"], RSTRICT="%.0f" % q(24)["ratio_strictest"], HOLD=sci(t["hold"]["hold_over_grip"], 0), C="%.2f" % q(23)["C"], NEED="%.1f" % q(23)["least_sqrt_KI_over_hbar"], BETA="%.1f" % sc["inertia_over_hbar_d_over_c"],
                 KC="%.1f" % t["hold"]["K_in_hbar_c_over_d"], F=sci(sc["f_GeV"]).strip("$"), TL=sci(q(25)["seconds_to_lose_it"]), TPL="%.0f" % (round(q(25)["seconds_at_a_planck_length_grain"], -2)), NEFF="\n".join(nf), SOURCES=S).items(): T = T.replace("<<%s>>" % a, b)
assert "<<" not in T, T[T.index("<<"):][:40]; open(out, "w", encoding="utf-8").write(T + "\n"); print("written", len(T.split("\n")), "lines")
