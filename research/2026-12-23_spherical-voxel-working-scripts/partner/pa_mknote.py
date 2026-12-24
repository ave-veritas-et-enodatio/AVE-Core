"""Fills the result note on the electron's partner from the saved outputs in this folder, and stops if a verdict does not follow from them.
Usage: pa_mknote.py <repository root> <clock> <test note> <its commit> <out>"""
import glob, json, math, os, re, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); root, clock, prereg, commit, out = sys.argv[1:6]
J = lambda name: json.load(open(os.path.join(HERE, name + ".json")))


def sci(x, n=0):
    a, b = (("%." + str(n) + "e") % x).split("e"); return "$10^{%d}$" % int(b) if n == 0 and a == "1" else "$%s\\times10^{%d}$" % (a, int(b))


V, R = {}, {}; paper, field, count, uneven = J("paper"), J("field"), J("count"), J("uneven"); sizes = {2: 10, 3: 14, 4: 18, 5: 22}; strong = {"A": .5, "B": 1.}

# Q527
cases = [(A, g, 1) for A in sizes.values() for g in strong.values()] + [(14, g, s) for g in strong.values() for s in (2, 3)]; side = {c: J("sides_%d_%s_%d" % c) for c in cases}; assert len(side) == 12
apart = max(max(d["eight levels, v/R"]) - min(d["eight levels, v/R"]) for d in side.values()); moved = max(max(d["the medium changes under each shift by"]) for d in side.values()); nxt = {g: [d["next level, v/R"] for c, d in side.items() if c[1] == g] for g in (.5, 1.)}
assert apart < 1e-6 and moved < 1e-13 and all(abs(d["share"] - .5) < 1e-9 for d in side.values()) and min(nxt[.5]) >= 1 and max(nxt[1.]) < 1
V["Q527"] = "**Fails as worded; the first half holds.** The eight lie within %s v/R of one another in all twelve cases. The next level is %.2f to %.2f v/R away with strength one half, but only %.2f to %.2f with strength one." % (sci(apart), min(nxt[.5]), max(nxt[.5]), min(nxt[1.]), max(nxt[1.]))

# Q528
part = {(A, g): J("share_%d_%s" % (A, g))["rows"] for A in sizes.values() for g in strong.values()}; rows = [r for v in part.values() for r in v]; assert len(rows) == 16 and all(r["above nought"] == 4 and r["largest less smallest of the eight sizes"] < 1e-6 for r in rows)
w = [r["weight for each unit of share"] for r in part[(22, 1.)]]; assert min(w) > 2.4
V["Q528"] = "**Fails as worded; the twin is there.** Always four above and four below, alike to %s v/R. With 5.5 grains and strength one the weight for each unit of share is %.2f and %.2f, well over 2.4." % (sci(max(r["largest less smallest of the eight sizes"] for r in rows)), *w)
for k, A in sizes.items():
    for s, g in strong.items(): R["N%s%d" % (s, k)] = "%.2f" % side[(A, g, 1)]["next level, v/R"]; R["T%s%d" % (s, k)] = "%.2f" % np.mean(side[(A, g, 1)]["top speed along each axis, v"]); R["W%s%d" % (s, k)] = " and ".join("%.2f" % r["weight for each unit of share"] for r in part[(A, g)])

# Q529
miss = [d["half step misses the hand by"] for c, d in side.items() if c[2] == 1]; group = [J("groups_%d_%s_%d" % c) for c in cases]; assert min(miss) > 1e-6
for d in group: a, b = d["times +i"], d["times -i"]; assert a["waves"] == b["waves"] == 4 and d["what the half step multiplies by, largest miss of +i or -i"] < 1e-12 and a["product of the three speeds, over i"] < 0 < b["product of the three speeds, over i"] and max(a["how far it is from one number for all four"], b["how far it is from one number for all four"]) < .1 * b["product of the three speeds, over i"]
V["Q529"] = "**Fails as worded, by my measure and not in substance.** The half step multiplies four of the waves by i and four by -i. The hand as I had measured it misses this by %.4f to %.3f. Taken as the sign of the product of the three speeds, the hand agrees in every case (section 5)." % (min(miss), max(miss))
aniso = max(max(p["speeds along the three best axes, v"]) / min(p["speeds along the three best axes, v"]) - 1 for d in group for p in (d["times +i"], d["times -i"])); assert .05 < aniso < .15; R["ANISO"] = "%.0f" % (100 * aniso)

# Q530
e = field["for each factor of e, over alpha/pi"]; me = [k for k in field["grain of two waves"] if k.endswith("e-15")]; assert len(me) == 1; all_ = field["grain of two waves"][me[0]]["change of the weight"]; own = field["grain of one wave"]; assert all(abs(x - 1) < .03 for x in e.values()) and .07 <= all_ <= .10 and own["in electrons"] >= 1e11
V["Q530"] = "**Holds.** %.4f times $\\alpha/\\pi$. In all it is %.1f per cent. In the grain of one wave it is %s electrons." % (e["1e-2 to 1e-4"], 100 * all_, sci(own["in electrons"], 1))
R.update(FIELD="%.1f" % (100 * all_), OWN=sci(own["in electrons"], 1), OWNVA="%.4f" % abs(own["weight of its own, v/a"]), WEIS="%.0f" % (100 * field["with the moving part, standard, 3 alpha/2 pi for each factor of e"]))

# Q531
two = {int(k.split(",")[1]): v for k, v in uneven["two"].items() if k.startswith("0.2,")}; alone = {int(k.split(",")[1]): v for k, v in uneven["one"].items() if k.startswith("0.2,")}; power = uneven["power of the box in the spread"]; assert sorted(two) == [8, 12, 16, 20] and sorted(alone) == [6, 8, 10]
assert abs(power + 1.5) <= .2 and all(abs(v["mean over standard error"]) < 3 for v in two.values()) and all(.15 <= abs(v["mean over unevenness squared"]) <= .5 for v in alone.values()) and min(v["draws"] for v in two.values()) >= 40
V["Q531"] = "**Holds.** The power is %.2f. The signed weight lies %s standard errors from nought in the four boxes. In the grain of one wave it is %s times the square." % (power, ", ".join("%.2f" % abs(two[L]["mean over standard error"]) for L in (8, 12, 16)) + " and %.2f" % abs(two[20]["mean over standard error"]), ", ".join("%.3f" % abs(alone[L]["mean over unevenness squared"]) for L in (6, 8)) + " and %.3f" % abs(alone[10]["mean over unevenness squared"]))
R.update(POWER="%.2f" % power, BOX="%.2f to %.2f" % (min(abs(v["mean over unevenness squared"]) for v in alone.values()), max(abs(v["mean over unevenness squared"]) for v in alone.values())))

# Q532
more = count["with a field on the number of quarks"]; assert count["how many"] == 16 and count["are they the all even and the all odd ones"] and count["smallest with one electron"] == [1, 1, 1] and count["nature's three of each passes"] and not more["any with an odd number of electrons"]
V["Q532"] = "**Holds,** over {:,} knots, and {:,} with a field on the number of quarks.".format(count["knots tried"], more["knots tried"])

# Q533 to Q536
p = paper["price"]; life, far = p["life at 5e-28 m, years"]["as it stands"], p["largest spacing, m"]; assert life < 1e20 and far["as it stands"] < 1e-31 and p["finer than the present ceiling by"] >= 5000
V["Q533"] = "**Holds.** %s years. The spacing has to be under %s m, %s times finer." % (sci(life, 1), sci(far["as it stands"], 1), "{:,.0f}".format(p["finer than the present ceiling by"])); R.update(LIFE=sci(life, 1), FINE=sci(far["as it stands"], 1), FINE3=sci(far["three times"], 1), FINER="{:,.0f}".format(round(p["finer than the present ceiling by"], -2)), SHORT=sci(p["too short by"]))
b = paper["one bend"]["5e-28 m"]; _, up, down = b["electron, up, down as measured, run up"]; gap = -b["neutron less proton, MeV"]; assert .7 <= gap <= 1.4 and 1.1 <= up <= 1.35 and 2.6 <= down <= 2.9 and b["energy set free when hydrogen turns into a neutron, MeV"] > 0
V["Q534"] = "**Holds.** %.2f MeV heavier, so hydrogen would set free %.2f MeV by turning into a neutron. The weights stand as 1 to %.2f to %.2f." % (gap, b["energy set free when hydrogen turns into a neutron, MeV"], up, down); R.update(GAP="%.2f" % gap, UP="%.2f" % up, DOWN="%.2f" % down)
t = paper["twin"]; assert t["over the agreement of 1e-12"] >= 1e4; twin = sci(t["shift of the magnetic moment by a loop of a twin"], 1); V["Q535"] = "**Holds.** %s of itself, %s times what the agreement leaves room for." % (twin, "{:,.0f}".format(round(t["over the agreement of 1e-12"], -3))); R.update(TWIN=twin, TWINX="{:,.0f}".format(round(t["over the agreement of 1e-12"], -3))); assert R["TWINX"] == "85,000"
g = paper["ring"]; r = g["45.6 GeV, 48 hours"]["random part allowed, over hbar c / spacing, at 5e-28 m"]; assert r <= 1.5e-10; V["Q536"] = "**Holds.** %s." % sci(r, 1); R.update(RAND=sci(r, 1), LEFT=sci(g["what a random part of the allowed size leaves on the average over them, over the electron's weight"]))

# the rest
h = paper["heavy"]; R.update(CHARM="%.1f" % h["muon, charm, strange"][1], STRANGE="%.2f" % h["muon, charm, strange"][2], TOP="%.0f" % h["tau, top, bottom"][1], BOTTOM="%.2f" % h["tau, top, bottom"][2], TOPV=sci(h["top's weight there over the spacing's energy"], 1), TOPE="{:,.0f}".format(round(h["top over electron"], -4)))
flat = {n: max(J("flat_1.0_%s" % n)["lowest level by the wall's place, steps"].values()) for n in ("100", "110", "111")}; assert all(J("flat_%s_%s" % (s, n))["lowest level by the wall's place, steps"]["0.0"] < 1e-12 for s in ("0.5", "1.0") for n in flat); R.update(FLATA="%.2f" % flat["100"], FLATB="%.2f" % (math.ceil(100 * flat["110"]) / 100), FLATC="%.2f" % (math.ceil(100 * flat["111"]) / 100))
left = .3 * paper["ring"]["45.6 GeV, 48 hours"]["random part allowed, over hbar c / spacing, at 5e-28 m"] ** 2 / field["electron's weight at 5e-28 m, v/a"]; assert .9e-6 < left < 1.1e-6                                     # a millionth
mis = {s: [v["weight, half their spread, v/R"] for A in (12, 16, 20) for v in J("misfit_%d_%s" % (A, s))["by where the grain starts"].values()] for s in ("0.5", "1.0")}; assert all(min(v) < 1e-12 for v in mis.values()); R.update(MISA="%.2f" % max(mis["0.5"]), MISB="%.2f" % max(mis["1.0"]))
q = paper["tremble"]["5e-28 m"]; s, x = q["swing of the share at one voxel, rms"], q["swing over offset"]; assert 2.9e44 < q["voxels in the electron's own length cubed"] < 3.1e44 and 1.9e-8 < q["unsteadiness of the mean over them, over the offset"] < 2.1e-8 and 1e29 < q["stiffness needed to bring the swing under the offset, over the natural one"] < 1.5e29 and .07 < q["the same as a path of the boundary, over R"]["1"] and q["the same as a path of the boundary, over R"]["3"] < .14; R.update(SW1="%.2f" % s["1"], SW3="%.2f" % s["3"], SX1=sci(x["1"], 1), SX3=sci(x["3"], 1))
net, sums, boxes, index, units = (J("check_" + k) for k in ("net", "sums", "boxes", "index", "units")); assert len(net) == 4
R["CKNET"] = sci(max(v["largest difference, v/R"] for v in net.values())); R["CKSUM"] = "a part in a million"; assert max(abs(v[-1]) for k, v in sums.items() if isinstance(v, list)) < 1e-6 and abs(sums["sum of (+-1)/r, by cubes"] + 1.7475645946331822) < 1e-7
R["CKBOX"] = sci(max(v for k, v in boxes.items() if "in full" in k)); sec = boxes["one wave, box 10, second order over unevenness squared; drawn"]; R.update(SECOND="%.3f" % abs(sec[0]), DRAWN="%.3f" % abs(sec[1])); assert not index["count is the product of the units, but for one sign, except"] and index["up is electron and down together in all of them"]; R["KNOTS"] = "%d" % len(index["count and level nearest nought, by units through the two pairs"])
u = max(abs(v["ratio less one"]) for v in units.values()); assert u < 1e-8; R["CKUNIT"] = "a part in a hundred million"

lines = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', x)
    if m: lines.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(lines) == 10 and sum("**Holds" in x for x in lines) == 7 and sum("**Fails" in x for x in lines) == 3


def one_note(pattern):
    found = glob.glob(os.path.join(root, "research", pattern)); assert len(found) == 1, (pattern, found); return os.path.relpath(found[0], root)


def place(path, quote):
    text = open(os.path.join(root, path), encoding="utf-8").read().split("\n"); hits = [i + 1 for i, x in enumerate(text) if quote in x.replace("**", "")]; assert hits, (path, quote); return '- `%s`:%d: "%s"' % (path, hits[0], quote)


boil, states, push, film = one_note("2026-12-24_a-pot-at-the-boil-holds*_result.md"), one_note("2026-12-24_one-electron-on-the-voxels-surface*_result.md"), one_note("2026-12-24_a-steady-one-sided-push*_result.md"), one_note("2026-12-24_round-voxels-joined-by-smooth-necks*_result.md")
sources = [place(boil, "With a partner voxel and gap could be exactly alike after all."), place(boil, "Electrons without weight come in even numbers when voxel and gap are exactly alike and time has no direction."), place(states, "Electrons without weight then come in even numbers, never one."), place(push, "The size is still one calibrated number:"),
           place(push, "Where the two sides are alike, a gap starting in a voxel is just as likely, and the two cancel exactly."), place(push, "With tension alone, as in soap films and ordinary bubbles, the state in which voxel and gap are alike sits on a hilltop, and it runs away."), place(push, "The electron's own sea favors that state if its shortest wave is fixed."), place(film, "shifting by half the repeat trades voxels for gaps and turns every level into its opposite.")]
text = open(os.path.join(HERE, "pa_note_template.txt"), encoding="utf-8").read(); R.update(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(lines), SOURCES="\n".join(sources))
for k, v in R.items():
    assert "<<%s>>" % k in text, k
    text = text.replace("<<%s>>" % k, v)
assert "<<" not in text, text[text.index("<<"):][:40]
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n"); print("written", len(text.split("\n")), "lines")
