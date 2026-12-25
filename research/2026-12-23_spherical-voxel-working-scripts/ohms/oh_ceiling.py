"""How many waves light's line can bear, from the loads that oh_load.py saved. Lines Q915 to Q921 and what was only to be reported.

The line at the voxel's level, known particles taken off by the one-loop rule, is all there is to share out. The row's 2N waves a kind load it
with its own part of 2N times the load of one, an amount for its two ends, and the light wave's growth, which is the same as in open space.
Prints the numbers and writes them into out/ceiling.json."""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
read = lambda name: json.load(open(os.path.join(HERE, "out", name + ".json")))
SIDES = ("electric", "magnetic")
GROWTH, OPEN = 2 / (3 * math.pi), 5 / (9 * math.pi)          # the light wave's load per neper, and its offset in open space by the usual rule
AT91, SLOPE = (59.0, 29.57, 8.48), (4.1, -19 / 6, -7.)       # rest of the charge, weak, strong: one over the strength at 91.19 GeV; one loop
HOP = 1.973269804e-16                                        # GeV times meters
WEIGHT, COAT = 510998.95e-9, 174.1                           # GeV


def lines(spacing):
    """One over the strength of the rest of the charge, the weak force, the strong force, and light, at a level of one over the spacing."""
    x = math.log(HOP / spacing / 91.19) / (2 * math.pi)
    a = [s - b * x for s, b in zip(AT91, SLOPE)]
    return a + [a[1] + 5 / 3 * a[0]]


mid = read("middle")
one = {s: mid["along (1, 0, 0), field (0, 1, 0)"]["long waves"][s] for s in SIDES}
rows = {N: read(f"row_{N}") for N in range(2, 9)}
at01 = {s: mid["along (1, 0, 0), field (0, 1, 0)"]["q = 0.1"][s] for s in SIDES}
ends = {s: rows[6]["q = 0.1"][s] - 12 * at01[s] - GROWTH * math.log(10) for s in SIDES}
out = {"load of one wave": one, "ends": ends, "light on loads alone": math.sqrt(one["magnetic"] / one["electric"])}

lone = read("one")
out["Q915: added by each halving"] = {s: {f"{q:g} to {q / 2:g}": lone[f"q = {q / 2:g}"][s] - lone[f"q = {q:g}"][s] for q in (.4, .2, .1, .05)} for s in SIDES}
out["Q915: expected"] = GROWTH * math.log(2)
steps = {s: [(rows[N + 1]["q = 0.1"][s] - rows[N]["q = 0.1"][s]) / 2 for N in range(2, 8)] for s in SIDES}
out["Q916: added by each wave, third to eighth"] = steps
out["Q916: spread"] = {s: max(v) / min(v) - 1 for s, v in steps.items()}
out["second ways"] = {"electric, steady field": mid["along (1, 0, 0), field (0, 1, 0)"]["electric, steady field"], "magnetic, by energy": read("field")["load carried to no field"],
                      "three directions": {s: [w["long waves"][s] for k, w in mid.items() if k.startswith("along")] for s in SIDES}}


def ceiling(share, a=one, c=ends):
    """Waves a side at which the load is all of the line; `share` is the line over the kinds' squared charges."""
    return {s: (share + OPEN - c[s]) / (2 * a[s]) for s in SIDES}


def used(N, share, a=one, c=ends):
    return {s: (2 * N * a[s] + c[s] - OPEN) / share for s in SIDES}


for name, spacing in (("5.5e-31 m", 5.5e-31), ("5e-28 m", 5e-28)):
    y, w, g, light = lines(spacing)
    top = {"light": ceiling(light / 8), "strong force": ceiling(g / 3), "weak force": ceiling(w / 3), "rest of the charge": ceiling(y / 3)}
    six = used(6, light / 8)
    own = {s: light * (1 - six[s]) for s in SIDES}
    out[name] = {"one over the strength": {"rest of the charge": y, "weak force": w, "strong force": g, "light": light}, "waves a side at most": top,
                 "three forces, most over least": max(top[k]["magnetic"] for k in list(top)[1:]) / min(top[k]["magnetic"] for k in list(top)[1:]) - 1,
                 "light's line taken up by six": six, "own part with six": own, "its speed against the electron's": math.sqrt(own["magnetic"] / own["electric"]),
                 "ohms": {"whole line": 376.730 * 137.036 / light, "own part with six": 376.730 * 137.036 / math.sqrt(own["electric"] * own["magnetic"])}}
    # what the electron's weight asks of each step at the ceiling
    n, coat = top["light"]["magnetic"], math.log((HOP / spacing) ** 2 / (WEIGHT * COAT))
    out[name]["steps at the ceiling"] = {"nepers for the weight": math.log(COAT / WEIGHT), "right hand to wrong, at least": math.exp(math.log(COAT / WEIGHT) / n),
                                         "coat alone joins the two in the middle": {"nepers": coat, "waves at nine to one": coat / math.log(9), "right to wrong, at least": math.exp(coat / n)}}

lowest = {}                                                  # of the four lines, for spacings from 5e-28 m down to Planck's length
for i in range(201):
    spacing = 5e-28 * (1.616e-35 / 5e-28) ** (i / 200)
    y, w, g, light = lines(spacing)
    lowest[spacing] = min(ceiling(x)["magnetic"] for x in (light / 8, g / 3, w / 3, y / 3))
most = max(lowest, key=lowest.get)
out["lowest line, any spacing"] = {"least": min(lowest.values()), "most": lowest[most], "most at, m": most, "at Planck's length": lowest[spacing]}

share = lines(5.5e-31)[3] / 8
dials = {}
for d in ("ports .05", "ports .2", "wound .25", "wound 1", "store 3.7", "store 4.3", "ports .025", "wound .08", "tied 1.2", "tied 1.35", "tied 1.4", "tied 1.5", "j .5", "j 2"):
    r = read("dial_" + d.replace(" ", "_"))
    a, b = one, at01
    if "middle" in r:
        (m,) = [v for k, v in r["middle"].items() if k.startswith("along")]
        a, b = m["long waves"], m["q = 0.1"]
    c = {s: r["six a side"]["q = 0.1"][s] - 12 * b[s] - GROWTH * math.log(10) for s in SIDES}
    n = min(ceiling(share, a, c).values())
    total = {s: 2 * n * a[s] + c[s] for s in SIDES}
    dials[d] = {"load of one wave": {s: a[s] for s in SIDES}, "ends": c, "waves a side at most": ceiling(share, a, c), "light on loads alone": math.sqrt(a["magnetic"] / a["electric"]),
                "the same with the ends, at the ceiling": math.sqrt(total["magnetic"] / total["electric"]), "level at rest": r["six a side"]["level at rest"]}
out["one setting changed"] = dials
out["Q921: electric load against the trial's"] = {d: dials[d]["load of one wave"]["electric"] / one["electric"] for d in ("ports .025", "wound .08")}
weak = {s: read("strength_" + s) for s in ("4", "2", "1", ".5", ".25", ".1", ".05", ".03", ".02", ".01")}
out["all steps weaker or stronger"] = {s: {"load of one wave": r["one"], "waves a side at most": ceiling(share, r["one"], r["ends"]), "taken up by six": used(6, share, r["one"], r["ends"]),
                                           "light on loads alone": math.sqrt(r["one"]["magnetic"] / r["one"]["electric"])} for s, r in weak.items()}
out["a line of loads alone, light as fast as the electron"] = {
    n: {k: read("settle_" + n.replace(" ", "_"))[k] for k in ("tied", "waves a side", "nepers over the row")}
    for n in ("wound 2 9", "wound 1 9", "wound 1 2.25", "ports 1 9", "ports 1 2.5", "wound .25 9", "wound .1 9", "wound .03 9", "wound .02 9")}

if __name__ == "__main__":
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(HERE, "out", "ceiling.json"), "w"), indent=1)
