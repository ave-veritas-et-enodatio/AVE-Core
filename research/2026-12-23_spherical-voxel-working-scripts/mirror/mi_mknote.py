"""Fills the result note on the electron's two halves on the two sides of the boundary from the saved numbers in out/, and stops if a verdict
does not follow from them. Usage: mi_mknote.py <repository root> <clock> <test note> <its commit> <out>"""
import glob, json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
root, clock, first, commit, out = sys.argv[1:6]
load = lambda name: json.load(open(os.path.join(HERE, "out", name + ".json")))
V, R = {}, {}


def sci(x, n=0, up=False):
    """A number in powers of ten; up rounds away from nought, for a bound."""
    if up:
        p = math.floor(math.log10(x))
        x = math.ceil(x / 10 ** p) * 10. ** p
    a, b = (("%." + str(n) + "e") % x).split("e")
    return "%s\\times10^{%d}" % (a, int(b))


inside = lambda x, a, b: bool(a <= x <= b)
fixed = lambda v, n=4: ("%." + str(n) + "f") % v                             # inside a formula
minus = lambda v, n=4: fixed(v, n).replace("-", "−")
comma = lambda v: "{:,.0f}".format(float("%.1g" % v))
strand, cut, speeds, deeper, full = load("through_11.7315"), load("cut"), load("speeds"), load("deeper"), load("full_11.7315")
even, films = load("even"), [load("lopsided_" + s) for s in (".49", ".495", ".505", ".51")]
cubic, coat, gauges, finite, clocked, paper = load("cubic")["96"], load("join")["20"], load("gauges"), load("finite"), load("clock"), load("paper")
allowed = paper["halves may part by"]; assert abs(allowed / 4.7e-25 - 1) < 1e-3

# Q569: one strand through the boundary
L, G, C = strand["left half"], strand["right half"], strand["cut"]
place, spread = "middle and spread, sheets from the boundary", 1.
assert strand["levels under 1e-9 of a hop, left-handed and right-handed"] == [1, 1] and strand["lightest levels"][1] > .1
assert abs(L[place][0] - L["store passes 4.8 at"]) < spread and abs(G[place][0] - G["store passes 3.2 at"]) < spread and strand["mirror images to"] < 1e-9 and C["of the twin on the sheet next to the boundary"] > .95
assert G["beats from sheet to sheet"] and all(abs(q[s]["hand"] - h) < 1e-9 for q in (full["one and the same step"], full["the gaps' own ports on the gaps' side"]) for s, h in (("voxel's side", 1), ("gap's side", -1)))
V["Q569"] = ("**Holds.** At the electron's depth the two light waves lie at $%s$ of a hop and the next one at %.2f. The left-handed one has its middle %.1f sheets from the boundary on the voxel's side, where the store passes 4.8 at %.1f. "
             "The right-handed one is its mirror image to $%s$. After the cut %.1f per cent of each twin sits on the sheet next to the boundary. With 10 sheets in place of 11.7 the two would lie at $%s$, over my bound.") % (
    sci(strand["lightest levels"][0], 1), strand["lightest levels"][1], -L[place][0], -L["store passes 4.8 at"], sci(strand["mirror images to"], up=True), 100 * C["of the twin on the sheet next to the boundary"], sci(load("through_10")["lightest levels"][0], 1))

# Q570: the weight
el, thin = cut["electron"], cut["sheets of 9AM"]
off = max(abs(r["product over weight, less one"]) for r in cut["rows"])
n = "sheets between half and boundary"
assert off < .01 and inside(el[n], 10, 14) and inside(el["one sheet less, times"], 2, 4) and inside(el["one sheet more, over"], 2, 4) and inside(thin["port step wanted"], .055, .08) and abs(el["weight over level, whole matrix"] / el["share wanted"] - 1) < 1e-8
V["Q570"] = "**Holds.** The product gives the weight to $%s$ of itself. The electron's share comes with %.2f sheets between half and boundary. One sheet less or more on each side changes it by a factor of %.2f. With the sheets of section 9AM the port step has to be %.3f of a hop. By head I had %.0f sheets and 0.066." % (
    sci(off, up=True), el[n], el["one sheet less, times"], thin["port step wanted"], 12)

# Q571: equal speeds
one, two = speeds["one per cent unlike"]["0.01"], deeper["8"]
more, step, hop = "1 per cent more store on the gap's side parts them by", "the same for the port step", "for the hops"
assert abs(speeds["mirror images"]["parting"]) < 1e-12 and inside(one["port step"], 1.4e-3, 1.9e-3) and inside(one["hops"], .9e-2, 1.1e-2) and not inside(one["stores"], 1e-5, 1e-4) and inside(two[more], 1e-5, 1e-4)
assert abs(deeper["5.4"][more] - one["stores"]) < 1e-12 and inside(two[step], 1.4e-3, 1.9e-3) and inside(two[hop], .9e-2, 1.1e-2)
same = speeds["one strand with one and the same step, port by port"]; own = full["the gaps' own ports on the gaps' side"]
v = lambda side: own[side]["top speed over a single sheet's"][0]
assert abs(v("voxel's side") / v("gap's side") - 1) < 1e-12
V["Q571"] = ("**Fails in one size.** Mirror-image coats part the two halves by nothing, under both rules. With the gap's coat 1 per cent unlike they part by %.2f in 1,000 for the port step and by %.2f in 100 for the hops, as fixed. "
             "**For the stores it is %.0f in 100,000,** and I had fixed 1 to 10. The coat of section 9AM ends too early for that figure; on one that reaches deeper it is %.1f (*added after*). With the port step only inside the voxel all of it is nought but for the hops (*arithmetic*). "
             "And there is a condition that the line leaves out: on the gap's side the port step has to go through the gaps' own ports (section 4).") % (1e3 * one["port step"], 100 * one["hops"], 1e5 * one["stores"], 1e5 * two[more])

# Q572: films
gap = max(abs(even[k]["the two sides at BEND differ by"]) for k in ("exact film", "formula's film, one half"))
lop = [f["parting over the bend"] for f in films]
assert gap < 1e-6 and max(lop) - min(lop) < 2e-5 and not any(inside(abs(x), .02, 1) for x in lop)
V["Q572"] = "**The first half holds, the second fails in size.** On the exact film the two sides agree to $%s$. On the four lopsided films the halves part in proportion to the average bend, as fixed, but by %.4f times it, and I had said 0.02 to 1." % (sci(gap, up=True), max(abs(x) for x in lop))

# Q573 and Q574: the weak force on one half
one_side = paper["weak force on the left half only"]; a, b = one_side["cubic net"], one_side["half in its coat"]
rows = [x for k, x in gauges.items() if k.startswith("shift")]; slope = gauges["slope, 24 points an axis"]["gauges differ by"]
differ = max([abs(slope)] + [abs(x[2]) for x in rows])
part, over = "with the other part", "over what the magnet allows"
assert inside(abs(a["K"]), .01, .2) and differ < 1e-6 and inside(a[part], 1e-3, 2e-2) and inside(a[over], 2e21, 5e22) and a["K"] == cubic["K"]
V["Q573"] = ("**Holds.** $K=%s$, and the two gauges agree to $%s$. The left half is slower than the right one by %.2f per cent, $%s$ times what the magnet allows. That counts the other part of light as well, as the test note says. "
             "The weak force by itself would give %.2f per cent, just over the upper end.") % (fixed(a["K"]), sci(differ, up=True), 100 * a[part], sci(a[over], 1), 100 * a["halves part by, weak force alone"])
assert inside(b["K"] / a["K"], .2, 5) and b["K"] == coat["K"]
V["Q574"] = "**Holds.** $K=%s$, %.2f times that of Q573." % (fixed(b["K"]), b["K"] / a["K"])

# Q575: a second weak force, hidden
f = cubic["with a weight"]; g = coat["with a weight"]
fits = [abs(r["the formula over that, less one"]) for r in f["rows"] if .00099 < r["M"] < .1001]
assert len(fits) == 9 and max(fits) < .05 and inside(abs(f["B"]), .001, .05) and abs(f["A"]) < .5
V["Q575"] = "**Holds.** $A=%s$ and $B=%s$ fit to %.2f per cent over the whole range." % (fixed(f["A"]), fixed(f["B"]), 100 * max(fits))

# Q576 and Q577: arithmetic
hid = paper["a second weak force, hidden at a level"]; ca, cb = hid["cubic net"], hid["half in its coat"]
most, far = "carriers may weigh at the most, GeV", "largest voxel for 6.4 TeV, m"
old, planck, sheet = "voxels of 5e-28 m", "voxels as small as the Planck length", "sheets as thin as the Planck length"
assert all(c[most][old] < 10 and c[far] < 1e-30 and inside(c[most][planck], 1e7, 1e9) for c in (ca, cb))
V["Q576"] = "**Holds** (*arithmetic*). At $5\\times10^{-28}$ m the carriers may weigh %.1f GeV. For 6,400 GeV the voxel has to be smaller than $%s$ m, and for voxels as small as the Planck length the carriers may weigh up to $%s$ GeV." % (ca[most][old], sci(ca[far], 1), sci(ca[most][planck], 1))
pair = paper["partners at the voxel's scale"]; nu = pair["neutrino held like its partner, eV"]["tau"]
assert inside(pair["up over down"], .4, .6) and inside(pair["charm over strange"], 8, 15) and inside(pair["top over bottom"], 50, 100) and nu > .45
V["Q577"] = "**Holds** (*arithmetic*). %.2f, %.1f and %.0f. The third neutrino would weigh %.0f eV." % (pair["up over down"], pair["charm over strange"], pair["top over bottom"], nu)

# the text
order = ["top", "tau", "bottom", "charm", "muon", "strange", "down", "up", "electron"]
nine = cut["nine, at the voxel's scale: weight over level, sheets between, or port step with the electron's sheets"]
assert [nine[k][1] for k in order] == sorted(nine[k][1] for k in order)
q = paper["added after: quarks, from the neutron"]; qa, qb = q["cubic net"], q["half in its coat"]
bare, alike = paper["a strand that is not cut"], paper["the two sides have to be alike to"]
span = lambda x, y, n=1: "$%s$ to $%s$" % tuple(sci(v, n) for v in sorted((x, y)))
last = paper["section 9DH"]["7 to 44 in 100,000, over what the magnet allows"]; assert inside(last[0], 1e20, 1e21) and inside(last[1], 1e20, 1e21)
steady, carriers, tick = paper["a steady push from one side"], paper["the weak force's carriers against the electron and light"], paper["a grain in time"]
K = dict(map(tuple, clocked["tick, in the time light takes for one spacing, and K"])); show = (.1, .25, .5, .75, .9, 1., 1.1, 1.5, 2.)
assert abs(K[1.]) < 1e-8 and abs(K[.01] / a["K"] - 1) < 2e-4 and all(abs(x[1] - K[x[0]]) < 1e-5 for x in clocked["with fewer waves and beats"]) and abs(finite["for long waves"] / a["K"] - 1) < 1e-4
ticks = load("ticks"); sorts = ticks["tables a push can set, the same without mirror images, number of moves"]; long_way = ticks["plain net in four directions, its long diagonal as time"]
walk, holes = ticks["published wave in ticks of real time"], ticks["voxels and gaps"]
assert [sorts[k][:2] for k in ("net with four ports that stands still, and a clock", "plain net in four directions", "five links to a place")] == [[2, 2], [1, 1], [1, 1]] and long_way["hops"] == long_way["sets of places before they repeat"] == 4
tickd = long_way["a tick, in the time light takes from voxel to voxel"]; assert abs(ticks["a pulse only handed on gets, away from a port, at the most, in hops a tick"][1] - 1 / 3) < 1e-12
assert all(abs(x - tickd) < 1e-4 for x in walk["top speed, in hops a tick, slowest and fastest of 200 directions"]) and [1, -1, False] in walk["light waves: the tick on them (1 or half a turn, -1), their hand, is it the wave itself"] and walk["hops through the four ports, and straight back from them"] == [4, 4]
assert max(abs(x - 1) for x in holes["from the middle of sets 2 and 3 to the nearest voxel"]) < 1e-9 and holes["farthest of 4,000 random places"] < 1 and holes["neighbors one hop away in the next set, for sets 0 and 2"] == [4, 4]
real, less, off_by = clocked["a clock that really ticks: tick and K"], clocked["with fewer waves"], clocked["its carrier's trembling over the closed form, less one"]
assert abs(real[0][1] / a["K"] - 1) < 1e-4 and all(x[1] > y[1] for x, y in zip(real, real[1:])) and all(abs(x[1] / y[1] - 1) < 1e-5 for x, y in zip(real, less)) and max(map(abs, off_by)) < 1e-12 and abs(real[-1][0] - tickd) < 1e-3
shown = [x for x in real if x[0] in (.1, .2, .3, .4, .5, .577)]
R.update(TICKD="%.2f" % tickd, PARTR="%.2f" % (100 * a[part] * real[-1][1] / a["K"]), TICKSR=" | ".join("%g" % x[0] for x in shown), BARSR="---|" * len(shown), KSR=" | ".join(minus(x[1]) for x in shown), TREMBLE=sci(max(map(abs, off_by)), up=True))
grids = load("join"); assert abs(grids["20"]["K"] / grids["16"]["K"] - 1) < 1e-5
ground = [c["energy of the voxel wanted if the ground of section 9GF tells left from right, over the Planck energy"] for c in (ca, cb)]
logs = [r["change of K over s, for each factor e"] for r in load("carriers")["rows"]]; assert abs(logs[-1] / load("carriers")["by head"] - 1) < 1e-3
assert abs(paper["the magnet's rule, exact levels over it, less one"]) < 1e-9 and qa[most][sheet] < 6400 and qb[most][sheet] < 6400
number = lambda v: "%g" % v
R.update(PARTA="%.1f" % (100 * a[part]), OVERA=sci(a[over]), LARGE=sci(ca[far], 1), MOSTE="$%s$" % sci(ca[most][planck]), LARGEQ=sci(qa[far], 1), PLANCKS="about %.0f" % float("%.1g" % qa["the same in Planck lengths"]), MOSTQ=comma(qa[most][planck]), LEFT="%.0f" % math.ceil(abs(K[1.]) * 1e9),
         STEP="%.3f" % thin["port step wanted"], SHEETS="%.1f" % el[n], SHEETSB="%.1f" % thin[n], EACH="%d" % el["sheets on each side"], EACHB="47", THICK="%.2f" % el["sheets of 9AM in it"], FACTOR="%.1f" % el["one sheet less, times"], TOUCHY="%.1f" % el["1 per cent more store on both sides changes the weight by"],
         BARE=sci(bare["the two halves meet on it by, hops"], 1), BAREGEV=comma(bare["so by about, GeV"]), TWIN="%.1f" % (100 * C["of the twin on the sheet next to the boundary"]), LEAK=sci(C["lightest levels on one side"][0]), NINE=", ".join("%s %.1f" % (k, nine[k][1]) for k in order),
         FILM=sci(gap, up=True), SAMEL="%.3f" % same["left half"], SAMER="%.3f" % same["right half"], SAMEGAP="%.0f" % (100 * same["parting"]), HEIGHT="%.0f" % (100 * deeper["5.4"]["height on the innermost sheet over the largest"]), SHEETSC="%.1f" % two[n], U1B="%.1f in 100,000" % (1e5 * two[more]), LOP="%.4f" % max(abs(x) for x in lop),
         U1="$%s$ | $%s$ | $%s$" % (sci(one["stores"], 1), sci(two[more], 1), sci(alike["stores"], 1)), U2="$%s$ | $%s$ | $%s$" % (sci(one["port step"], 1), sci(two[step], 1), sci(alike["port step"], 1)), U3="$%s$ | $%s$ | $%s$" % (sci(one["hops"], 1), sci(two[hop], 1), sci(alike["hops"], 1)),
         KROW="%s | %s" % (minus(a["K"]), minus(b["K"])), PARTROW="%.2f per cent | %.2f per cent" % (100 * a[part], 100 * b[part]), OVERROW="$%s$ | $%s$" % (sci(a[over], 1), sci(b[over], 1)), STRONGA="%.4f" % paper["at the voxel's scale, 5e-28 m"]["weak strength"], STRONGB="%.4f" % paper["at the voxel's scale, 5e-28 m"]["strength of the other part"],
         ALONE="%.1f" % (100 * a["halves part by, weak force alone"]), FITA=fixed(f["A"]), FITB=fixed(f["B"]), FITS="%.1f" % (100 * max(fits)), FITAC=minus(g["A"], 3), FITBC=minus(g["B"]),
         ALLOW="$%s$ | about $%s$" % (sci(allowed, 1), sci(q["parting allowed at the voxel, Planck length"])), BIGGEST="%s m | %s m" % (span(ca[far], cb[far]), span(qa[far], qb[far])), HEAVIEST="%s GeV | %s GeV" % (span(ca[most][planck], cb[most][planck]), span(qa[most][planck], qb[most][planck])),
         HEAVIESTB="%s GeV | %s GeV, so none" % (span(ca[most][sheet], cb[most][sheet]), span(qa[most][sheet], qb[most][sheet])), CARRY="0.12", WORN="%.2f" % q["left on the way down, Planck length"], SHARPER=comma(q["sharper than the electron's by"]), THIN="1/%.0f" % paper["one sheet"]["so many in R"],
         SHARPM=sci(ca["with a magnet ten times sharper"], 1), TICKS=" | ".join(number(x) for x in show), BARS="---|" * len(show), KNONE=minus(a["K"]), KS=" | ".join(minus(K[x]) if x != 1 else "0.0000" for x in show), TICKOFF=sci(tick["a tick may be off by"]),
         UD="%.2f" % pair["up over down"], CS="%.0f" % pair["charm over strange"], TB="%.0f" % pair["top over bottom"], NU="%.0f" % nu, NUWEAK="%.0f" % pair["so the joint has to hold it more weakly by"], NUWEAKQ="%.0f" % q["so the joint has to hold it more weakly by"],
         CARRIERS=sci(carriers["may be faster or slower by"]), GROUND="some " + comma(min(ground)), PUSH=sci(steady["average bend times the radius allowed"]), PUSHX=sci(steady["too much by"]), GAUGE=sci(differ, up=True), FINITE=minus(finite["for long waves"], 5), KFINE=minus(a["K"], 5), KTINY=minus(K[.01], 5), LOGS="%.5f" % logs[-1])

lines = []
for text in open(os.path.join(root, first), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- (Q\d+): "(.*)"\s*$', text)
    if m: lines.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(lines) == 9 and sum("**Holds" in x for x in lines) == 7 and sum("fails in size" in x or "**Fails" in x for x in lines) == 2


def one_note(pattern):
    found = glob.glob(os.path.join(root, "research", pattern)); assert len(found) == 1, (pattern, found)
    return os.path.relpath(found[0], root)


def quoted(path, quote):
    text = open(os.path.join(root, path), encoding="utf-8").read().split("\n")
    hits = [i + 1 for i, x in enumerate(text) if quote in x.replace("**", "")]; assert hits, (path, quote)
    return '- `%s`:%d: "%s"' % (path, hits[0], quote)


NAMES = {"FIRST": first, "LAST": one_note("2026-12-25_the-bend-by-itself-is-out-as-the-electrons-weight*_result.md"), "COAT": one_note("2026-12-24_one-smooth-surface-does-not-carry*_result.md"), "HIDE": one_note("2026-12-25_the-supply-that-gives-the-electron-its-weight-does-not-hide*_result.md"),
         "SEA": one_note("2026-12-25_line-ends-without-a-twist-can-hold-the-ground*_result.md"), "HALF": one_note("2026-12-25_half-of-an-electrons-charge-sits-on-the-twisted-end*_result.md"), "FACES": one_note("2026-12-25_one-boundary-can-have-two-slightly-different-sides*_result.md"),
         "PUSH": one_note("2026-12-24_a-steady-one-sided-push-gives-the-electrons-weight-its-form*_result.md")}
sources = [quoted(NAMES[k], e) for k, e in (x.split("|", 1) for x in open(os.path.join(HERE, "mi_result_sources.txt"), encoding="utf-8").read().strip().split("\n"))]
text = open(os.path.join(HERE, "mi_note_template.txt"), encoding="utf-8").read()
R.update(CLOCK=clock, FIRST=first, COMMIT=commit, FROZEN="\n".join(lines), SOURCES="\n".join(sources))
for k, x in R.items():
    assert "<<%s>>" % k in text, k
    text = text.replace("<<%s>>" % k, x)
assert "<<" not in text and "—" not in text and "→" not in text, text[text.index("<<"):][:40] if "<<" in text else ""
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines")
