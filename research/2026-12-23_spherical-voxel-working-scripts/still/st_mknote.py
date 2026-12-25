"""Fills the result note on the hard-to-shake boundary from the saved numbers in this folder, and stops if a verdict does not follow
from them. Usage: st_mknote.py <repository root> <clock> <test note> <its commit> <out>"""
import glob, json, math, os, re, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
root, clock, prereg, commit, out = sys.argv[1:6]
load = lambda name: json.load(open(os.path.join(HERE, name + ".json")))
paper, lag, last = load("paper"), load("lag_together"), load(os.path.join("..", "tremble", "sums"))
SURFACE, NUMBERS = 7.683, ("10", "20", "30", "40")
V, R = {}, {}


def sci(x, n=0):
    a, b = (("%." + str(n) + "e") % x).split("e")
    return "$10^{%d}$" % int(b) if n == 0 and a == "1" else "$%s\\times10^{%d}$" % (a, int(b))


row = lambda values, form: " | ".join(form(v) for v in values)
three, two = "{:.3f}".format, "{:.2f}".format
hundreds = lambda v: "{:,.0f}".format(round(v, -2))

# offsets on the three coverings: rows by kind, speed and lump
sets, at = {}, {}
for grid, pattern in ((14, "offsets_14_4_%d_4_1"), (20, "offsets_20_4_%d_4_1"), (28, "offsets_28_3_%d_4")):
    parts = [load(pattern % i) for i in range(4)]; at[grid] = parts[0]["numbers"]
    sets[grid] = {(r["kind"], r["speed"], r["lump"]): r for p in parts for r in p["rows"]}
off = lambda grid, *key: np.array(sets[grid][key]["offset"]); held = {g: off(g, "held", 0, 0) for g in sets}
share = lambda grid, *key: (off(grid, *key) / held[grid])[at[grid].index(20)]

# Q544
raw, clean = {}, {}
for grid in (14, 20, 28):
    s = load("strain_%d" % grid); cases = [v for k, v in s.items() if "0.02" in k]; assert len(cases) == 4
    raw[grid] = (max(c["largest bend times R"] for c in cases), s["level"]["largest bend times R"])
    clean[grid] = max(c["without the part that belongs to a slide of the whole film"] for c in cases)
slow = {(g, w): load("slow_%d_%d" % (g, w)) for g in (14, 20) for w in range(3)}; times = [x for v in slow.values() for x in v["slower by"]]
plain = [x for (g, w), v in slow.items() if w < 2 for x in v["slower by"]]
exact = load("exact")["polarizations part by, over the strain"]; part = {g: load("strain_%d" % g)["polarizations part by, over the strain"] for g in (20, 28)}
assert max(clean.values()) < 1e-12 and all(a < 1.1 * b for a, b in raw.values()) and min(times) >= 3.5 and min(plain) > 3.95 and all(.2 < -x < 2 for x in exact)
V["Q544"] = ("**Holds, after an error of the coverings is taken out.** On coverings of 14, 20 and 28 steps the largest bend left is %s, %s and %s over $R$, which by the letter is too much. It is as large with no strain at all, "
             "because a covering that is not alike on both sides pushes back a little when the whole film slides on it. Without that part it is under $10^{-12}$, and the exact films have none (*published formula*). The three slow ripples run %.2f to %.2f times slower along a cube edge and a face diagonal, "
             "and %.1f to %.1f times along the body diagonal on the finer covering, %.1f to %.1f on the coarser; there the coverings' own miss at a phase of nought is taken out. The polarizations part by %.2f of the strain.") % (
    *(sci(raw[g][0]) for g in (14, 20, 28)), min(plain), max(plain), *(f(slow[g, 2]["slower by"]) for g in (20, 14) for f in (min, max)), -exact[0])

s, d = load("strain_28"), np.ones(3) / 3 ** .5; store = lambda name, d: -(d @ (np.array(s[name + ", +0.02"]["Q"]) - np.array(s[name + ", -0.02"]["Q"])) @ d) / .04 / (2 / 3)
R.update(STOREA=two(store("cube edge", np.eye(3)[0])), STOREB=two(store("body diagonal", d)))    # change of light's store along a stretch, over the stretch

# Q545: the lump that gives half the offset, on a straight line between the two nearest
half = {}
for grid in sets:
    r = sorted((key[2], share(grid, *key)) for key in sets[grid] if key[0] == "lumps"); k = next(i for i, x in enumerate(r) if x[1] > .5)
    (a, p), (b, q) = r[k - 1:k + 1]; half[grid] = (a + (b - a) * (.5 - p) / (q - p)) / SURFACE
assert all(.2 <= x <= 2 for x in half.values())
V["Q545"] = "**Holds.** It takes %.1f, %.1f and %.1f times the boundary's own mass on coverings of 14, 20 and 28 steps." % tuple(half[g] for g in (14, 20, 28))

# Q546
only = {g: share(g, "links on voxels", 1, 0) for g in sets}; kone = sets[28]["links on voxels", 1, 0]["link"]
assert all(.03 <= x <= .4 for x in only.values())
V["Q546"] = "**Holds, near its low end.** It is %.1f per cent, with $K=%.2f$, and %.1f and %.1f on the two coarser coverings." % (100 * only[28], kone, 100 * only[14], 100 * only[20])

# Q547
best = {g: max((share(g, *key), key[2], r["link"]) for key, r in sets[g].items() if key[0] == "links on both" and key[1] == 1) for g in sets}
assert all(.3 <= b[0] <= .9 for b in best.values()) and best[28][1] == 45
V["Q547"] = "**Holds.** It is %.2f, with a lump of $%.0f\\,\\sigma R^2$, %.1f times the boundary's own mass, and links of $K=%.1f$. On the coverings of 14 and 20 steps it is %.2f and %.2f." % (
    best[28][0], best[28][1], best[28][1] / SURFACE, best[28][2], best[14][0], best[20][0])


# Q548
def far(small, large, x):
    """Carried on from two coverings to endlessly many points, the miss going as one over their number."""
    a, b = (np.array(lag[n]["slowed, X/v"][x]) for n in (small, large)); p, q = (lag[n]["points"] for n in (small, large))
    return b + (b - a) * p / (q - p)


still = np.array([last["ripples alike in every repeat, grid 20, held: voxels"]["electron's speed lost, over itself"][n] for n in NUMBERS])
light = np.array([last["ripples alike in every repeat, grid 20, held: voxels"]["light's speed lost, over itself"][n] for n in NUMBERS])
fast, creep = (far("20_83_160_voxels", "28_83_160_voxels", x) for x in ("0.666", "0.00666")); more, same = fast / still, creep / still
assert ((1.15 <= more) & (more <= 1.9)).all() and ((.95 <= same) & (same <= 1.1)).all()
V["Q548"] = "**Holds in both parts.** It is %.2f, %.2f, %.2f and %.2f times for 10, 20, 30 and 40 ripples, and %.2f, %.2f, %.2f and %.2f times for the slow ones." % (*more, *same)
assert np.allclose(fast - light, paper["held"]["electron behind light, times S"], atol=1e-4)

# Q549
by = {k: paper[k]["by the average bend"] for k in ("held", "linked")}; over = by["held"]["over what light allows"]; near = by["held"]["no setting needed below a spacing of, m"]
sheds = {k: paper["sound at half of light's speed, medium as in: " + k] for k in ("held", "linked")}; many = sheds["held"]["times shed on the way"]
assert all(1e4 <= x <= 1e5 for x in over) and all(5e-33 <= x <= 5e-32 for x in near) and all(1e4 <= s["times shed on the way"] <= 1e7 for s in sheds.values())
V["Q549"] = "**Holds** (*arithmetic*). It is %s to %s times, the length is %s to %s m, and the light sheds sound %s times." % (hundreds(over[0]), hundreds(over[-1]), sci(near[-1], 1), sci(near[0], 1), sci(many, 1))

# sections 1 and 3
R.update(BEST="%.0f" % (100 * best[28][0]), KG="%.0f" % sheds["linked"]["kg a voxel"], KONE="%.1f" % kone, KBOTH="%.0f" % best[28][2], ONLY="%.2f" % only[28],
         MOST="%.2f" % share(28, "lumps", 0, 10000.), LOW="%.2f" % min(b[0] for b in best.values()), HIGH="%.2f" % max(b[0] for b in best.values()), LUMP="%.0f" % best[28][1])
assert abs(share(28, "nothing", 0, 0)) < 1e-6
sound = load("check_sound_20")["speeds over X"]["phase: slowest sound, fastest sound, next rate"]; R.update(SOUNDA="%.3f" % sound["0.05"][0], SOUNDB="%.2f" % sound["0.4"][0])
assert sound["0.05"][0] >= 1 and .97 < sound["0.4"][0] ** 2 < .98
# what the square of the product of the two bends would have to weigh, in kappa R^2: a voxel's boundary has a whole product of -4 pi, its
# square is spread 1.219 times over the even one (published), and a stretch along a side changes the sum by 6.2 of itself (section 9EF)
R["NEXT"] = "%.1f" % (3 * (SURFACE / 3 + best[28][1]) / 6.2 / (1.219 * (4 * math.pi) ** 2 / SURFACE))
other = {x: max(share(28, *key) for key in sets[28] if key[0] == "links on both" and key[1] == x) for x in (.5, 2)}; R.update(HALF=two(other[.5]), TWICE=two(other[2]))

# section 4
pick = [at[28].index(int(n)) for n in NUMBERS]; whole, stands = held[28][pick], off(28, "links on both", 1, 45)[pick]
level = {k: np.array(paper[k]["electron's own level times S"]) for k in ("held", "linked")}; takes = {k: np.array(paper[k]["average bend times S"]) - level[k] for k in level}
assert np.allclose(whole, paper["held"]["average bend times S"]) and np.allclose(stands, paper["linked"]["average bend times S"]) and abs(level["linked"][0]) < .005
R.update(C1=row(whole, three), C2=row(stands, three), C3=row(stands / whole, two), E1=row(level["held"], three), E2=row(level["linked"], lambda v: three(v).replace("-", "&minus;")))
R.update(LESSA=three(min(takes["held"])), LESSB=three(max(takes["held"])), LESSC=three(min(takes["linked"])), LESSD=three(max(takes["linked"])))
flat = [share(28, "links on both", 1, m) for m in (8, 15, 30, 45, 60, 90, 120)]; R["FLAT"] = "%.0f" % math.floor(100 * min(flat))

# section 5
R.update(D1=row(still, three), D2=row(fast, three), D3=row(light, three), O1=row(over, hundreds), O2=row(by["linked"]["over what light allows"], hundreds),
         N1=row(near, lambda v: sci(v, 1)), N2=row(by["linked"]["no setting needed below a spacing of, m"], lambda v: sci(v, 1)))
wave = paper["wave number of that light, times R"]; stillness = by["linked"]["stillness"][1]
R.update(LEFT=sci(wave ** 2 / stillness), ALLOWED=sci(paper["light may be faster than the electron by"], 1), MISS="{:,.0f}".format(round(by["linked"]["over what light allows"][1], -3)))
ways = np.array([lag["28_83_160_voxels"]["slowed, by way, X/v 0.666"][w] for w in range(3)]); assert ((ways.max(0) - ways.min(0)) / ways.mean(0)).max() < .0015

# section 6
grain = paper["spacing, m"]; spacings = (grain, 3.5e-29, 5.5e-31); mass = lambda a: sheds["linked"]["kg a voxel"] * (grain / a) ** 2
R.update(SP1=row(spacings, lambda a: sci(stillness * grain / a, 1)), SP2=row(spacings, lambda a: "%.0f kg" % mass(a) if a == grain else sci(mass(a), 1) + " kg"),
         SP3=row(spacings, lambda a: hundreds(by["linked"]["over what light allows"][1] * a / grain) if a > 1e-30 else "%.0f" % (by["linked"]["over what light allows"][1] * a / grain)))
R.update(SEE="%.1f" % (1.5 * SURFACE * stands[1]), SHED=sci(sheds["linked"]["times shed on the way"], 1), SHEDA=sci(sheds["linked"]["allowed below a spacing of, m"]), PARTA=two(-exact[0]), PARTB=two(-exact[1]))
assert sheds["linked"]["allowed below a spacing of, m"] > 3.5e-29
own = paper["linked"]["by the electron's own level"]; R.update(LOWER="%.0f" % (100 * (1 - own["stillness"][1] / stillness)), HIGHER="%.0f" % (100 * (own["over what light allows"][1] / by["linked"]["over what light allows"][1] - 1)))
moved = (SURFACE / 3 + best[28][1]) / (SURFACE + best[28][1]) * sheds["linked"]["kg a voxel"]                   # what sound has to move: the boundary only along its normal
R["HARD"] = sci(moved * 299792458. ** 2 / (8 * paper["R, m"] ** 3))                                      # its mass in a voxel's share of space, 8 R^3, times c^2
size = paper["R, m"]; hole = size * 299792458. ** 2 / 2 / 6.6743e-11; R["HOLE"] = "%.0f" % (sheds["linked"]["kg a voxel"] / hole)

# sections 9 and 11
R.update(RATIOA=two(min(more)), RATIOB=two(max(more)), O1A=hundreds(over[0]), O1B=hundreds(over[-1]))
wholes = load("check_whole_14")["largest difference of the first 160 rates"]; stiff = [v for k, v in wholes.items() if "held fast" in k]; rest = [v for k, v in wholes.items() if "held fast" not in k]
R.update(CKA="%s" % sci(max(rest)), CKB="%s" % sci(max(stiff)))
R["CKC"] = ", ".join(three(v) for v in whole); R["CKD"] = ", ".join(three(-last["average bend left over, all phases, grid 28: sharp count, count without an edge"][n][1]) for n in NUMBERS)
R["CKE"] = "%.0f" % (100 * max(abs(same - 1)))
second = {g: load("check_second_%d" % g) for g in (14, 20)}; count = lambda g, n: [-second[g][w][second[g]["ripples a voxel"].index(n)] for w in ("first way", "second way")]
R["CKF"] = ", ".join("%.3f and %.3f" % tuple(count(20, n)) for n in (10, 20, 40)); apart = max(abs(b / a - 1) for g in second for n in (10, 20, 40) for a, b in [count(g, n)]); R["CKG"] = "%.0f" % (100 * apart); assert apart < .055
R["CKH"] = "%.1f" % (100 * max(abs(a / b - 1) for v in part.values() for a, b in zip(v, exact)))
R["CKI"] = "%d" % math.floor(-math.log10(max(abs(a / b - 1) for a, b in load("check_sheet")["steps by the sum and by hand"].values())))
R["RAWA"] = ", ".join(three(lag["%s_voxels" % n]["slowed, X/v"]["0.666"][1]) for n in ("14_83_120", "20_83_160", "28_83_160")); R["RAWB"] = " and ".join(three(lag["%s_linked" % n]["slowed, X/v"]["0.666"][1]) for n in ("14_83_120", "20_83_160"))

lines = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', x)
    if m:
        lines.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(lines) == 6 and all("**Holds" in x for x in lines)


def one_note(pattern):
    found = glob.glob(os.path.join(root, "research", pattern)); assert len(found) == 1, (pattern, found)
    return os.path.relpath(found[0], root)


def place(path, quote):
    text = open(os.path.join(root, path), encoding="utf-8").read().split("\n")
    hits = [i + 1 for i, x in enumerate(text) if quote in x.replace("**", "")]; assert hits, (path, quote)
    return '- `%s`:%d: "%s"' % (path, hits[0], quote)


before = one_note("2026-12-25_the-boundarys-own-shaking*_result.md")
sources = [place(prereg, "It drops out if no way of holding the voxels passes all three:"), place(before, "So stiff a boundary has a yield point."),
           place(before, "The electron's own level is 0.006 to 0.018 over $S$ smaller than the average bend."),
           place(one_note("2026-12-23_do-the-spheres-move*_note.md"), "Do the spheres move? Question mark."),
           place(one_note("2026-12-23_which-packing-gives-bulk-twice-shear*_prereg.md"), "we don't have a chosen lattice, we have a derived lattice from observed material"),
           place(one_note("2026-12-24_a-steady-one-sided-push*_result.md"), "that pressure of another one starting to form could always be there."),
           place(one_note("2026-12-24_with-a-partner*_result.md"), "The down quark has to feel it 2.73 times as strongly as the electron does."),
           place(one_note("2026-12-24_a-pot-at-the-boil*_result.md"), "Boiling holds the push, not the weight."),
           place(one_note("2026-12-25_light-does-not-survive*_result.md"), "The next order of the resistance to bending holds all three."),
           place(one_note("2026-12-25_light-does-not-survive*_result.md"), "Light's store changes with the stretch, so a field pulls on the pattern that carries it."),
           place(one_note("2026-12-25_a-vacuum-that-flows*_result.md"), "Such a stuff has no yield point."),
           place(one_note("2026-12-24_nothing-in-the-medium-sets*_result.md"), "$3.5\\times10^{-29}$ on the four-port net"),
           place(one_note("2026-12-24_on-the-matched-surface-two-photons*_result.md"), "which asks for neighbors closer than $5.5\\times10^{-31}$ m.")]
text = open(os.path.join(HERE, "st_note_template.txt"), encoding="utf-8").read()
R.update(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(lines), SOURCES="\n".join(sources))
for k, v in R.items():
    assert "<<%s>>" % k in text, k
    text = text.replace("<<%s>>" % k, v)
assert "<<" not in text, text[text.index("<<"):][:40]
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines")
