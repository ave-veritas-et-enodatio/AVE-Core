"""Fills the result note on the trembling boundary from the saved numbers in this folder, and stops if a verdict does not follow
from them. Usage: tm_mknote.py <repository root> <clock> <test note> <its commit> <out>"""
import glob, json, math, os, re, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
root, clock, prereg, commit, out = sys.argv[1:6]
load = lambda name: json.load(open(os.path.join(HERE, name + ".json")))
sums, paper, push = load("sums"), load("paper"), load("push")
V, R = {}, {}


def sci(x, n=0):
    a, b = (("%." + str(n) + "e") % x).split("e")
    return "$10^{%d}$" % int(b) if n == 0 and a == "1" else "$%s\\times10^{%d}$" % (a, int(b))


def signed(x, n=0):
    return ("%+." + str(n) + "f") % x if abs(x) >= .5 * 10 ** -n else "0"


# Q537
fits = {}
for grid in (14, 20, 28):
    rows = load("valley_%d" % grid)["rows"]
    for tension in ("0.0", "3.36"):
        r = [(float(k.split("off by ")[1]), v["energy over that of the level film"]) for k, v in rows.items() if k.startswith("tension %s," % tension)]
        x, e = np.array([q for q in r if q[0]]).T
        fits[grid, tension] = np.linalg.lstsq(np.stack([x ** 2, x ** 4], 1), e, rcond=None)[0]
assert all(abs(fits[g, "0.0"][0] / 47 - 1) < .03 and 110 < fits[g, "0.0"][1] < 170 and 50 < fits[g, "3.36"][1] < 110 for g in (14, 20, 28))
V["Q537"] = "**Holds.** $%.1f\\,x^2+%.0f\\,x^4$ on the finest covering. At the tension that flattens the valley $%.0f\\,x^4$ is left." % (
    *fits[28, "0.0"], fits[28, "3.36"][1])

# Q538
few = sums["sharp count, voxels held, grid 20: counts"]
hard = sums["sharp count, voxels held, grid 20: over x^2"]
at = lambda off, N: hard[off][few.index(N)]
inside = {(o, N): -6.5 <= at(o, N) / N <= -3 for o in ("0.05", "0.1") for N in (20, 30, 40)}
assert not inside["0.05", 20] and not inside["0.1", 20] and all(v for k, v in inside.items() if k[1] != 20)
V["Q538"] = "**Fails as worded, because of 20 ripples.** Off by 0.05 and 0.1 the change over $N$ is " + "; ".join(
    "$%s$ and $%s$ with %d" % (signed(at("0.05", N) / N, 1), signed(at("0.1", N) / N, 1), N) for N in (20, 30, 40)) + "."

# Q539
both = {}
for kind in ("light", "sea"):
    for grid in (14, 20):
        counts, rows = sums["%s, grid %d: counts, over x^2" % (kind, grid)]
        for off, v in rows.items():
            both[kind, grid, off] = dict(zip(counts, v))
assert all(abs(v[N]) < 20 and (k[0] == "light" or v[N] < 0) for k, v in both.items() for N in (20, 30))
span = lambda kind: "%.1f to %.1f" % tuple(f(both[kind, 20, o][N] for o in ("0.05", "0.1") for N in (20, 30)) for f in (min, max))
V["Q539"] = "**Holds.** Light $%s$ and the sea $%s$ times $x^2$." % tuple(span(k).replace(" to ", "$ to $") for k in ("light", "sea"))
R["SEA25"] = "$%s$" % signed(both["sea", 20, "0.05"][25])

# Q540
swing = sums["swing of a neck, over R, times the root of the stillness: 20_4_100_voxels"]["40"]
coarse = sums["swing of a neck, over R, times the root of the stillness: 14_4_100_voxels"]["40"]
assert abs(swing / coarse - 1) < .003
still = (3 * swing / .708) ** 2; soft = sums["count without an edge, grid 20, held: voxels"]
holds = 47.45 * still; takes = [-soft["over x^2"][o][soft["counts"].index(20.)] for o in ("0.05", "0.1")]
assert still < 1 and min(takes) > holds and -at("0.1", 20) > holds
V["Q540"] = ("**Fails in both halves.** The swing of a neck is $%.3f\\,R/\\sqrt S$. The necks stay open above a stillness of %.2f, which is under 1. The valley is worth $%.0f\\,x^2$ there, "
             "and 20 ripples take $%.0f\\,x^2$ at $x=0.1$, or $%.0f\\,x^2$ without an edge. (Counted sharply at $x=0.05$ they add.)") % (swing, still, holds, -at("0.1", 20), takes[1])
R["OPEN"] = "%.1f" % still

# Q541
drawn = {g: sums["shapes drawn at a stillness of 10, grid %d" % g] for g in (14, 20)}
for d in drawn.values():
    assert d["drawn"] == 60 and d["level less bend, root mean square over the spread"] > .05 and abs(d["mean level"]) < 3 * d["its standard error"]
    assert .02 < d["spread"] < .1 and d["spread over the electron's own weight"] >= 1e13
key = "level less bend, root mean square over the spread"
V["Q541"] = "**Fails in its first part.** The level differs from the average bend by %.0f and %.0f per cent of its spread on the two coverings, not 5. The rest holds: the mean is $%.4f\\pm%.4f$, the spread %.3f $v/R$, %s times the electron's weight." % (
    100 * drawn[14][key], 100 * drawn[20][key], drawn[20]["mean level"], drawn[20]["its standard error"], drawn[20]["spread"], sci(drawn[20]["spread over the electron's own weight"], 1))
pair = [drawn[g]["half the sum of a shape and its opposite, mean and standard error"] for g in (14, 20)]
assert abs(pair[0][0] - pair[1][0]) < 1e-4 and all(abs(a) > 4 * b for a, b in pair)
R["PAIR"] = "$%.4f\\pm%.4f$" % tuple(pair[1])

# Q542
drag = [sums["for each further ripple between 10 and 40 a voxel, grid %d, held: voxels" % g] for g in (14, 20)]
assert all(.010 <= d["electron's speed lost"] <= .022 and abs(d["light's speed lost"]) < d["electron's speed lost"] / 3 for d in drag)
V["Q542"] = "**Holds.** The electron is slowed by $%.4f/S$ for each further ripple, light by %.4f to $%.4f/S$. The surface grows by $%.4f/S$; by head it was 0.0325." % (
    drag[1]["electron's speed lost"], *sorted(d["light's speed lost"] for d in drag), drag[1]["surface"])

# Q543
grain = push["one over the strength at the grain"]; hold = push["color takes hold at, GeV and m"]; weak = push["the weak push would take hold at, GeV and m"][0]
fade, grow = push["charge fades by, per cent"], push["color grows by, up to the point where its strength is one"]
assert 10 <= fade <= 25 and grow > 10 and .05 <= hold[0] <= 1 and weak < 1e-12
V["Q543"] = "**Holds.** Charge fades by %.1f per cent. Color grows %.0f-fold and takes hold at %.2f GeV. The weak push would take hold at %s GeV." % (fade, grow, hold[0], sci(weak))
R.update(FADE="%.0f" % fade, GROW="%.0f" % grow, HOLD=sci(hold[1], 1), CH0="%.1f" % grain["charge"], WE0="%.1f" % grain["weak"], CO0="%.1f" % grain["color"],
         CHS="%.4f" % (1 / grain["charge"]), WES="%.3f" % (1 / grain["weak"]), COS="%.3f" % (1 / grain["color"]))
need = push["strength at the grain that takes hold at the electron, by its step"].values()
R.update(NEEDLOW="%.3f" % min(need), NEEDHIGH="%.3f" % max(need), PERCENT="%.0f" % push["how much the electron's rate moves for one per cent in that strength, per cent"])

# section 3
for N in (10, 20, 30, 40):
    for tag, off in (("A", "0.05"), ("B", "0.1")):
        R["S%s%d" % (tag, N)] = "$%s$" % signed(at(off, N)); R["E%s%d" % (tag, N)] = "$%s$" % signed(soft["over x^2"][off][soft["counts"].index(N)])
    lost = [paper["stillness below which the level is lost, off by " + off][str(N)] for off in ("0.05", "0.1")]
    R["L%d" % N] = "%.1f to %.1f" % (min(lost), max(lost)) if "%.1f" % min(lost) != "%.1f" % max(lost) else "%.1f" % min(lost)
R.update(LOST20="1", LOST40="3"); assert R["L20"] in ("1.0 to 1.1",) and R["L40"] == "3.2 to 3.5"
trend = lambda held, off: "$%.1f$" % sums["count without an edge, grid 20, held: " + held]["straight lines"][off]["for each further ripple"]
R.update(TREND=trend("voxels", "0.1"), TRENDA=trend("voxels", "0.05"), TRENDB=trend("both", "0.1"), TRENDN=trend("none", "0.1"))
R["SLOW"] = "%.1f" % paper["slowest ripple with the voxels held, over the root of stiffness over mass, times R^2"]

# section 4
left = {g: sums["average bend left over, all phases, grid %d: sharp count, count without an edge" % g] for g in (14, 20, 28)}; grids = []
for N in ("10", "20", "30", "40"):
    three = [-left[g][N][1] for g in (14, 20, 28)]; grids.append(max(abs(np.array(three) / np.mean(three) - 1)))
    R["CA" + N] = ", ".join("%.3f" % v for v in three); R["CB" + N] = ", ".join("%.3f" % -left[g][N][0] for g in (14, 20, 28))
R["GRIDS"] = "%.0f" % (100 * max(grids)); assert max(grids) < .12
c = [-left[28][N][1] for N in ("10", "40")]; R.update(CLOW="%.2f" % c[0], CHIGH="%.2f" % c[1])
tilt = sums["slope of the half quanta with the share, stiff films, voxels held, all phases"]; R.update(TILTB="%.1f" % -tilt["0.025"]["20"], TILTA="%.1f" % -tilt["0.05"]["20"])
ways = {g: sums["average bend left over, ripples alike in every repeat, grid %d: first way, second way" % g] for g in (14, 20)}
apart = max(abs(b / a - 1) for g in ways for N, (a, b) in ways[g].items() if int(N) >= 20); assert apart < .036
R["WAYS"] = "%.0f" % (math.ceil(100 * apart)); R["WAYSLIST"] = "%.3f and %.3f at 20, %.3f and %.3f at 40" % tuple(-v for N in ("20", "40") for v in ways[20][N])
none = [abs(v) for v in sums["the same with both sides held, and with neither"]]
turn = -ways[20]["20"][0] * 4 * 1.75 * 7.69; assert max(none) / turn < 1e-7; R["BOTH"] = "less than $10^{-7}$"
less = [m - b for g in (14, 20) for b, m in (sums["ripples alike in every repeat, grid %d, held: voxels" % g]["average bend and electron's level left over"][N] for N in ("10", "20", "30", "40"))]
assert min(less) > 0; R.update(LESSA="%.3f" % min(less), LESSB="%.3f" % max(less))

# sections 5 and 6
rows = {N: paper["rows"][N] for N in ("10", "20", "30", "40")}; here = {N: r["at 5.0e-28 m"] for N, r in rows.items()}; fine = {N: r["at 3.5e-29 m"] for N, r in rows.items()}
get = lambda name, table=here: [table[N][name] for N in ("10", "20", "30", "40")]
near = [rows[N]["spacing at which the slowing is allowed, m"] for N in rows]
for N, near_ in zip(rows, near):
    R.update({"S" + N: sci(here[N]["stillness"], 1), "K" + N: "%.1f" % here[N]["least weight of the boundary for each voxel, kg"],
              "O" + N: "{:,.0f}".format(round(here[N]["over what is allowed"], -2)), "N" + N: sci(near_, 1) + " m"})
R["WEIGHT"] = sci(paper["electron's weight, in v/R"], 1)
R.update(STILLLOW=sci(min(get("stillness"))), STILLHIGH=sci(max(get("stillness"))), KGLOW="2", KGHIGH="5", OVERLOW=R["O10"], OVERHIGH=R["O40"], NEARLOW=sci(min(near)), NEARHIGH=sci(max(near)))
assert ["%.0f" % f(get("least weight of the boundary for each voxel, kg")) for f in (min, max)] == ["2", "5"]
R.update(FINELOW=sci(min(get("stillness", fine))), FINEHIGH=sci(max(get("stillness", fine))))
mm = [1e3 * v for v in paper["cells of a sponge of cell skin with such a stillness, radius in m"].values()]; R.update(MMLOW="%.1f" % min(mm), MMHIGH="%.1f" % max(mm))
R["SKIN"] = "{:,.0f}".format(round(paper["stillness of cells of 1e-8 m of that skin"], -4))
assert all(.7e-8 < v < 1.4e-8 for v in get("swing of a neck, in R"))
too = [v for pair_ in paper["one-sided push of section 9DB, times too strong, at such a stillness"].values() for v in pair_]; assert .9 < min(too) < 1.1
R["PUSHHIGH"] = "{:,.0f}".format(round(max(too), -4))
hole = get("over a black hole of the voxel's radius"); R.update(HOLELOW="%.0f" % min(hole), HOLEHIGH="%.0f" % max(hole))
w = paper["electron's weight, in v/R"]; lag = get("electron slowed against light"); assert .9 < min(lag) / w < 1.1 and 1.9 < max(lag) / w < 2.1
R.update(RATIOLOW="1", RATIOHIGH="2", LAGLOW=sci(min(lag)), LAGHIGH=sci(max(lag)))
grav = get("stillness over (R over Planck's length)^2"); same = [rows[N]["spacing at which the stillness is (R over Planck's length)^2, m"] for N in rows]
R.update(GLOW="%.1f" % min(grav), GHIGH="%.1f" % max(grav), GSLOW=sci(min(same)), GSHIGH=sci(max(same))); assert min(same) > 3.5e-29 * 10

# section 10
ball = load("check_ball")[-1]; levels = ball["levels, least and most of each set (0, 0, 24, 120, 360)"]
assert max(abs(np.mean(v) / t - 1) for v, t in zip(levels[2:], (24, 120, 360))) < .015 and levels[1][1] < .03
R["BALL"] = ", ".join("%.2f" % np.mean(v) if v[1] < 1 else "%.1f" % np.mean(v) for v in levels); R["BALLE"] = "%.3f" % ball["energy over 8 pi"]
tube = load("check_tube"); miss = [abs(a / b - 1) for r in tube["rows"] for a, b in zip(r["found"], r["published"]) if b > .5]; R.update(TUBE="%.1f" % (100 * max(miss)), TUBEP="{:,}".format(tube["points"])); assert max(miss) < .026
R["LEVEL"] = "a part in $10^{11}$"; assert max(load("check_level_20")["largest difference over largest entry"]) < 1.05e-11
warm = sums["warm film: loss for each factor of e in the number of ripples, published 5.66"]; far = [warm[h][o] for h in warm for o in ("0.05", "0.1")]; near_ = [warm[h]["0.025"] for h in warm]
R["WARM"] = "%.1f to %.1f off by 0.05 and 0.1, and %.1f and %.1f off by 0.025," % (min(far), max(far), *near_)
a, b = (sums["sharp count, voxels held, grid 14, %s phases: over x^2, counts to 40" % k] for k in ("coarser", "finer"))
gap = max(abs(np.array(a[o]) - np.array(b[o])).max() for o in a); most = max(abs(np.array(b[o])).max() for o in b); R["PHASES"] = "at most %.0f, where the sums run up to %.0f" % (math.ceil(gap), most); assert gap < 5
R["HALF"] = "%.1f" % (100 * max(load("check_size_14")["largest change, over the largest entry of each"]))

lines = []
for x in open(os.path.join(root, prereg), encoding="utf-8").read().split("\n"):
    m = re.match(r'^- ([A-Z]\d+): "(.*)"\s*$', x)
    if m:
        lines.append('- Frozen (%s): "%s" %s' % (m.group(1), m.group(2), V[m.group(1)]))
assert len(lines) == 7 and sum("**Holds" in x for x in lines) == 4 and sum("**Fails" in x for x in lines) == 3


def one_note(pattern):
    found = glob.glob(os.path.join(root, "research", pattern)); assert len(found) == 1, (pattern, found)
    return os.path.relpath(found[0], root)


def place(path, quote):
    text = open(os.path.join(root, path), encoding="utf-8").read().split("\n")
    hits = [i + 1 for i, x in enumerate(text) if quote in x.replace("**", "")]; assert hits, (path, quote)
    return '- `%s`:%d: "%s"' % (path, hits[0], quote)


partner, steady, sides, speeds, size = (one_note("2026-12-24_%s*_result.md" % k) for k in (
    "with-a-partner", "a-steady-one-sided-push", "one-electron-on-the-voxels-surface", "nothing-in-the-matched-surface", "nothing-in-the-medium-sets"))
sources = [place(partner, "It might also do a job that I did by hand."), place(partner, "What makes the small difference is still open,"),
           place(steady, "the state in which voxel and gap are alike sits on a hilltop"), place(steady, "Nothing here says what would make the surface stiff."),
           place(sides, "it is $5\\times10^{14}$ times the push that the electron asks for if there is one grain to a voxel radius, and $2\\times10^{19}$ times if there are fourteen."),
           place(speeds, "light of 1.1 PeV arriving at all allows about $4\\times10^{-19}$"), place(size, "$3.5\\times10^{-29}$ on the four-port net"),
           place(prereg, "The average offset is nought, however hard the boundary shakes.")]
text = open(os.path.join(HERE, "tm_note_template.txt"), encoding="utf-8").read()
R.update(CLOCK=clock, PREREG=prereg, COMMIT=commit, FROZEN="\n".join(lines), SOURCES="\n".join(sources))
for k, v in R.items():
    assert "<<%s>>" % k in text, k
    text = text.replace("<<%s>>" % k, v)
assert "<<" not in text, text[text.index("<<"):][:40]
open(out, "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
print("written", len(text.split("\n")), "lines")
