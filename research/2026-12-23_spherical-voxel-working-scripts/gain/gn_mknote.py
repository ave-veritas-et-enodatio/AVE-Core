"""Writes the result note of the step on how the weights answer when the vacuum's coat ripples (section 9HE). Every figure comes from out/*.json, every verdict is
checked here before it is written, and every source line is looked up in the file it is quoted from.

Usage: gn_mknote.py HH:MMZ"""
import json, os, re, sys

from gn_mkprereg import OUT as PREREG, QUOTES, ROOT, lines

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = ("research/2026-12-25_when-the-vacuums-coat-ripples-the-weights-of-the-tau-the-muon-and-the-bottom-quark-follow-one-to-one-so-the-coat-turns-the-halves-and-something-else-"
       "holds-them-apart-for-the-electron-by-likeness_result.md")
J = lambda n: json.load(open(os.path.join(HERE, "out", n + ".json"), encoding="utf-8"))
K, W, P, C = J("link")["rows"], J("walls")["kinds"], J("paper"), J("check")
MORE = [("2026-12-25_a-layer-between-voxel-and-gap*_result.md", "one per cent more cost gives 7.9 per cent, as before"),
        ("2026-12-25_a-layer-between-voxel-and-gap*_result.md", "All share one layer. So each kind needs its own"),
        ("2026-12-25_an-electrons-charge-is-a-voltage*_result.md", "But the electron is not a break in it."),
        ("2026-12-25_an-electrons-hand-is-a-direction*_result.md", "An electron is not a knot in the coat that gives the weight"),
        ("2026-12-25_voxels-can-make-the-vacuums-coat*_result.md", "The faint coat lies at 174 GeV, and what keeps it so low is as open as before.")]
m = lambda s: s.replace("-", "−")                                          # a true minus sign in the text
f = lambda x, n=2: m("%.*f" % (n, x))
rng = lambda v: "%s to %s" % (f(v[0], 3), f(v[1], 3))
KIND = ("electron", "muon", "tau", "bottom")
NAME = {"tau": "tau", "bottom": "bottom quark", "muon": "muon", "top": "top quark", "electron": "electron"}
g = {k: v["gain"] for k, v in P["gains"].items()}
wide = P["one common make"]["wide"]; low = P["one common make"]["narrow"]; heavy = P["one common make"]["bottom quark at 2.8 GeV"]
bal, tw, li = P["balance"], P["twins"], P["light"]
gain = lambda kind, way: W[kind][way]["gain if the coat makes it"]

# ---- the verdicts, by the wording fixed beforehand
near = [x for x in K if x["ripple"] <= .033]; far = [x for x in K if x["ripple"] <= .34]
off = lambda rows: max(abs(y - 1) for x in rows for y in x["link over slope"])
assert near and off(near) < 1e-3 and off(far) < .05
want = {"layer": -1, "depths": -2, "sides": 1}
assert all(abs(W[k][w]["a"] / a - 1) < .2 for w, a in want.items() for k in ("electron", "muon", "tau"))
assert round(gain("tau", "layer")) == -4 and round(gain("tau", "depths")) == -8 and round(gain("tau", "sides")) == 6
rate, ratio = bal["rate at which the thickness has to follow, GeV"], bal["over the ripple's"]
assert 700 < rate["tau"] < 900 and 5 < ratio["tau"] < 7 and 3 ** .5 / 2 < 1
assert len(wide["windows"]) == 1 and -.04 < wide["windows"][0][0] < wide["windows"][0][1] < .04
assert .5 < wide["electron's gain"][0] < wide["electron's gain"][1] < 1.5 and 235 < P["the electron's own limit"] < 245
og = P["other gains"]
assert all(og[k][n] > 5 for k in ("tau", "bottom", "muon") for n in "234" if (k, n) != ("muon", "2")) and 3 < og["muon"]["2"] < 4
assert 7 < tw["seen as often, six"] < 11 and 2.5 < tw["seen as often, one"] < 3.5 and len(tw["sum of the gains, windows"]) == 2      # the second window is the clause that fails
assert 70 < li["1 per cent of coat changes 1/137 by, parts in a million"] < 80 and li["left for another way, parts in a million, at 95 in 100"][1] < 12
other = C["signs"]["light, the other sign: another way has to give, parts in a million"]; assert abs(other[1]) > 12                    # and here

hits = [abs(s * P["gains"][k]["gain"] - gain(k, w)) / P["gains"][k]["with all links free"] for k in ("tau", "muon") for w in want for s in (1, -1)]      # either sign of the measured gain
ppm = li["1 per cent of coat changes 1/137 by, parts in a million"]
left = li["left for another way, parts in a million, at 95 in 100"]
assert max(abs(ppm + x) for x in left + other) < 100                         # the whole change of 1/137, parts in a million, for either sign
dial = P["dials"]["layer: thickness"]; near_one = sorted(1 + dial["slopes"]["electron"] * x for x in dial["window"][0])
curve = [abs(y - 1) / x["ripple"] ** 2 for x in K if x["r"] < .9 and .03 < x["ripple"] < .4 for y in x["link over slope"]]
flat = [y for x in C["smooth"] for v in x["readings"].values() for y in v["link over slope, by ripple"].values()]
reach = [max(map(float, v["link over slope, by ripple"])) / x["next level"] for x in C["smooth"] for v in x["readings"].values()]
size = P["the electron's own limit"] / P["the turn's place, electron"]["part a quarter of a cycle off, under"]
free = P["part of the weight that does not hang on the coat, at 95 in 100"]
part = lambda k: "%s to %s" % (f(100 * free[k][0], 0), f(100 * free[k][1], 0))

LINES = [
    "**Q843 holds.** On the lane's sheets the link is the slope of the weight to %s parts in 10,000 for ripples up to 0.03 of a hop, and to %s per cent up to 0.3. The line allowed 10 and 5." % (f(1e4 * off(near), 1), f(100 * off(far), 1)),
    "**Q844 holds.** With $a$ of %s for the layer, %s for the two depths and %s for the two sides, each for electron, muon and tau. The line allowed a fifth round −1, −2 and +1. For the bottom quark, which the line did not name, they are %s, %s and %s."
    % tuple([", ".join(f(W[k][w]["a"]) for k in ("electron", "muon", "tau")) for w in want] + [f(W["bottom"][w]["a"]) for w in want]),
    "**Q845 holds** (*by head,* with a formula). The tau asks for a thickness that can follow at %.0f GeV, %s times the ripple's rate. The line said 700 to 900. The plain wall's own swing is slower than the ripple." % (rate["tau"], f(ratio["tau"], 1)),
    "**Q846 holds.** One window for the common share, from %s to %s, and the line allowed −0.04 to 0.04. The electron's gain would lie between %s and %s. The direct limit is %.0f." % (f(wide["windows"][0][0], 3), f(wide["windows"][0][1], 3), f(wide["electron's gain"][0]), f(wide["electron's gain"][1]), P["the electron's own limit"]),
    "**Q847 holds** (*arithmetic*). A gain of 2, 3 or 4 is off by %s, %s and %s uncertainties for the tau, by %s, %s and %s for the bottom quark, and by %s, %s and %s for the muon."
    % tuple(f(og[k][n], 1) for k in ("tau", "bottom", "muon") for n in "234"),
    "**Q848 fails in its last clause.** The numbers hold: %s times as often for all six twins and %s times for one. But that the gains of heavy twins add up to less than 0.1 does not follow. They may also add up to between %s and %s."
    % (f(tw["seen as often, six"], 1), f(tw["seen as often, one"], 1), f(tw["sum of the gains, windows"][0][0]), f(tw["sum of the gains, windows"][0][1])),
    "**Q849 fails in its last clause.** %.0f parts in a million hold, all by way of the W and the top quark. But less than 12 parts in a million for any other way holds for one sign only. With the other sign %.0f to %.0f would do as well." % (ppm, -other[1], -other[0])]
RATES = {"tau": "0.91 ± 0.09", "bottom": "0.94 ± 0.11", "muon": "1.31 ± 0.29", "top": "0.91 (+0.20, −0.18)"}
NEPERS = {k: W[k]["nepers"] for k in KIND}; NEPERS["top"] = 0.0088
MEASURED = ["| %s | %s | %s | %s | %s | %s |" % (NAME[k], f(NEPERS[k], 1), RATES[k], f(g[k]), f(P["gains"][k]["from the rate alone"]), f(P["gains"][k]["with all links free"])) for k in ("tau", "bottom", "muon", "top")]
pick = []
for r, ripples in ((.95, (.0985, .3337)), (.85, (.0319, .319, .635)), (.75, (.0319, .319, .635))):
    for a in ripples:
        got = {x["reading"]: x for x in K if x["r"] == r and abs(x["ripple"] - a) < 6e-4}
        assert len(got) == 3, (r, a, len(got))
        w = got["joins"]["weight"]
        weight = "%.3f" % w if w > .01 else "$%.1f\\times10^{%d}$" % tuple(float(y) if i == 0 else int(y) for i, y in enumerate(("%.1e" % w).split("e")))
        pick.append("| %.0f per cent | %s | %s | %s |" % (100 * (1 - r), weight, f(a, 3), " | ".join("%.4f" % got[n]["link over slope"][0] for n in ("joins", "parts", "steps"))))
WHAT = {"layer": "the layer, if the coat also makes the wave's loss in it", "depths": "two depths, if it also makes the difference between the two stores", "sides": "two sides of a boundary, if it also makes the store's slope"}
WALLS = ["| %s | %s | %s to %s |" % (WHAT[w], " | ".join(f(gain(k, w), 1) for k in KIND), f(W["electron"][w]["a"]), f(W["bottom"][w]["a"])) for w in want]
DIAL = [("the layer", "its thickness, or the wave's loss in it", "layer: thickness"), ("the layer", "what the state in it costs", "layer: what the state between costs"),
        ("two depths", "the difference between the two stores", "depths: difference of the stores"), ("two depths", "both stores alike", "depths: both stores alike"),
        ("two depths", "the step from sheet to sheet that crosses", "depths: step that crosses"), ("two depths", "the step at the ports", "depths: port step"),
        ("two sides", "the store's slope", "sides: slope of the store"), ("two sides", "all stores alike", "sides: all stores alike"),
        ("two sides", "the step from sheet to sheet that crosses", "sides: step that crosses"), ("two sides", "the step at the ports", "sides: port step")]
DIALS = []
for pic, dial, key in DIAL:
    x = P["dials"][key]; s = x["slopes"]
    n = 2 if abs(s["tau"]) < .1 else 1
    if x["window"] is None:
        room = "no bound, it hardly matters"
    else:
        assert len(x["window"]) == 1, key
        d = 4 if abs(x["window"][0][1]) < .01 else 3
        room = "%s to %s" % (f(x["window"][0][0], d), f(x["window"][0][1], d))
    DIALS.append("| %s | %s | %s, %s, %s | %s |" % (pic, dial, f(s["tau"], n), f(s["muon"], n), f(s["electron"], n), room))

prereg = open(os.path.join(ROOT, PREREG), encoding="utf-8").read()
fixed = dict(re.findall(r'^- (Q\d+): "([^"]*)"$', prereg, re.M)); assert sorted(fixed) == ["Q%d" % n for n in range(843, 850)]
published = prereg.split("Published, looked up before this note was fixed, through a page reader that works from stored copies:")[1].strip()
fill = {"CLOCK": sys.argv[1], "PREREG": PREREG, "LINES": "\n".join("- " + x for x in LINES), "MEASURED": "\n".join(MEASURED), "LINK": "\n".join(pick), "WALLS": "\n".join(WALLS), "DIALS": "\n".join(DIALS),
        "SOURCES": lines(QUOTES + MORE), "PUBLISHED": published,
        "g_tau": f(g["tau"]), "g_muon": f(g["muon"]), "g_bottom": f(g["bottom"]), "g_top": f(g["top"]),
        "tl": f(gain("tau", "layer"), 1), "td": f(gain("tau", "depths"), 1), "ts": f(gain("tau", "sides"), 1), "ml": f(gain("muon", "layer"), 1), "md": f(gain("muon", "depths"), 1), "ms": f(gain("muon", "sides"), 1),
        "el": f(gain("electron", "layer"), 0), "ed": f(gain("electron", "depths"), 0), "es": f(gain("electron", "sides"), 0), "least": "%d" % min(hits),
        "e0": f(wide["electron's gain"][0]), "e1": f(wide["electron's gain"][1]), "en0": f(low["electron's gain"][0]), "en1": f(low["electron's gain"][1]),
        "q0": f(wide["windows"][0][0], 3), "q1": f(wide["windows"][0][1], 3), "n0": f(low["windows"][0][0], 3), "n1": f(low["windows"][0][1], 3),
        "chi": "%.0f" % (wide["least a tenth of the range or more away"] - wide["least"]), "chi2": "%.0f" % (heavy["least a tenth of the range or more away"] - heavy["least"]),
        "six": f(tw["seen as often, six"], 1), "onetwin": f(tw["seen as often, one"], 1), "x0": f(tw["sum of the gains, windows"][1][0]), "x1": f(tw["sum of the gains, windows"][1][1]),
        "f1": f(C["signs"]["two flashes over the expected if the twins' color gains add up to -2"]["all six alike"], 1), "f2": f(C["signs"]["two flashes over the expected if the twins' color gains add up to -2"]["down kinds only"], 1),
        "y0": f(near_one[0]), "y1": f(near_one[1]), "ppm": "%.0f" % ppm, "l0": f(left[0], 1), "l1": f(left[1], 1), "m0": f(other[0], 0), "m1": f(other[1], 0),
        "o_tau": part("tau"), "o_bottom": part("bottom"), "o_muon": part("muon"),
        "k0": f(min(curve), 2), "k1": f(max(curve), 2), "smooth": "%.0f" % (1e6 * max(abs(y - 1) for y in flat)), "top": f(min(reach), 1),
        "strong": f(next(x for x in K if x["r"] == .95 and x["reading"] == "joins")["gain of the weight"]),
        "flat": f(W["electron"]["layer"]["what the state between costs"], 1),
        "W_tau": "%.0f" % rate["tau"], "W_bottom": "%.0f" % rate["bottom"], "W_muon": "%.0f" % rate["muon"], "Wx": f(ratio["tau"], 1),
        "k_tau": f(bal["gain with the plain wall's own swing"]["tau"], 0), "k_muon": f(bal["gain with the plain wall's own swing"]["muon"], 0),
        "trim": f(P["the electron's own limit"] * .51099895e-3), "phase": "%.1f in 10,000" % (1e4 * P["the turn's place, electron"]["part a quarter of a cycle off, under"]), "times": "{:,.0f}".format(round(size, -5)),
        "b2": f(min(og["tau"]["2"], og["bottom"]["2"]), 1), "z_tau": f(abs(og["tau"]["0"]), 1), "z_bottom": f(abs(og["bottom"]["0"]), 1), "z_muon": f(abs(og["muon"]["0"]), 1), "m2": f(og["muon"]["2"], 1),
        "a_l": f(W["tau"]["layer"]["a, second way"]), "a_d": f(W["tau"]["depths"]["a, second way"]), "a_s": f(W["tau"]["sides"]["a, second way"]),
        "b_l": f(W["tau"]["layer"]["a"]), "b_d": f(W["tau"]["depths"]["a"]), "b_s": f(W["tau"]["sides"]["a"]),
        "f0": f(C["fit"]["share"][0], 3), "fz": f(C["fit"]["share"][1], 3), "w": f(C["widths"]["two flashes, keV"], 1), "wp": f(C["widths"]["published share of 4.1 MeV, keV"], 1)}

if __name__ == "__main__":
    assert len(os.path.basename(OUT).encode()) < 255
    t = open(os.path.join(HERE, "gn_note_template.txt"), encoding="utf-8").read()
    for k, v in fill.items():
        assert "{%s}" % k in t, k
        t = t.replace("{%s}" % k, v)
    left_over = [x for x in re.findall(r"\{[A-Za-z_][A-Za-z_0-9]*\}", t)]
    assert not left_over, left_over
    assert "—" not in t and "→" not in t
    open(os.path.join(ROOT, OUT), "w", encoding="utf-8").write(t.rstrip("\n") + "\n")
    print(len(t.split("\n")), "lines", len(t.split()), "words", len(os.path.basename(OUT)), OUT)
