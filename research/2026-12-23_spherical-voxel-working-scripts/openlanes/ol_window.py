"""Which of the rows of ol_rows.py can live with the jitter of light and of the other two forces? Added after. Gathers out/rows_*, out/lanes_* and out/loads_*.

Strength on one net. The voxels' net and the gaps' net run side by side and are joined in the middle of the row only, so a short wave of a force is held by
the line of its own net alone. With lines made of nothing but loads each net has the share of a force's line that its own waves load. Left halves cross on
the voxels' net and right ones on the gaps'. The strong force has half of its line on either net. The weak force has all of it on the voxels'. The rest of
the charge has 2/3 of a unit for each family on the voxels' and 8/3 on the gaps', by the squares of its charges, so 1/5 and 4/5.
A half with the charges C, w and Y feels  C 2 a_s + w a_w + Y^2 (5 or 5/4) a_y.
What a row can take: 2 (a b)^(1/2) for the full loss, a + b for a light half at all, with a and b its two steps.
[Put right, 2026-12-25, 19:24Z: the steps used below are wrong. They are .9 S and .9 S/R, and for all rows but the last with opposite signs. Then there is no window
 for the full loss, and .9 S - .9 S/R for a light half at all. ../barrier/br_miss.py has the right ones. This script is kept as it was when section 9DO landed.]
The jitter blurs the part of a step that goes through the ports and leaves the part inside the voxel alone. The two add up for one way along the row and
are set against each other for the other way. So where the part inside is the larger one the weak step grows and loss is given up. Where the part through
the ports is the larger one the weak step shrinks and the loss grows; the first order is then no guide for a quark.      Writes out/window.json."""
import json, math, os, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "ohms")]
from oh_ceiling import lines                                 # noqa: E402

get = lambda name: json.load(open(os.path.join(HERE, "out", name + ".json")))
SETS = {".02": ("8.358_1.34", 6), ".1": ("4.915_1.34", 8), ".25": ("3.575_1.339", 10), ".5": ("2.778_1.333", 12), ".75": ("2.373_1.318", (14, 16)),
        "1": ("2.099_1.293", (16, 18)), "2": ("1.482_1.132", (32, 34)),
        "1, most of the step through the ports": ("2.556_1.52", 14)}
MARK = .495

if __name__ == "__main__":
    rest, weak, strong, light = lines(3.5e-29)
    a = {"strong": 1 / strong, "weak": 1 / weak, "rest": 3 / 5 / rest}                  # `lines` gives the rest of the charge in the usual measure, 3/5 of it
    feel = lambda C, w, Y, left: C * 2 * a["strong"] + w * a["weak"] + Y * Y * (5 if left else 1.25) * a["rest"]
    halves = {"quark, left": feel(4 / 3, 3 / 4, 1 / 6, True), "up quark, right": feel(4 / 3, 0, 2 / 3, False), "down quark, right": feel(4 / 3, 0, 1 / 3, False),
              "electron, left": feel(0, 3 / 4, 1 / 2, True), "electron, right": feel(0, 0, 1, False)}

    def given(loss, kind):
        """What the first order takes off the loss of the kind's two sides; none if it eats a joint up."""
        both = [1 + loss * halves[k + side] for k, side in (("quark" if "quark" in kind else kind, ", left"), (kind, ", right"))]
        return None if min(both) <= 0 else sum(map(math.log, both))
    table = {}
    for s, (tail, n) in SETS.items():
        s0, more, end = s.split(",")[0], "ports" if "," in s else "wound", "_ports" if "," in s else ""
        row, S = get(f"rows_{s0}_{more}")["found"], float(s0)
        N, R = np.mean(list(row["waves a side"].values())), row["R"]
        steps = .9 * S * R / (1 + R), .9 * S / (1 + R)
        ring = get(f"lanes_{s0}_{tail}{end}_6_6")
        shift = get(f"loads_{s0}_{tail}_5{end}")["shift of the balance"]
        n = n if isinstance(n, tuple) else (n, n + 1e-9)
        loss = float(np.interp(N, n, [get(f"loads_{s0}_{tail}_{round(m)}{end}")["over the joint"] for m in n]))
        table[s] = {"waves a side": N, "R": R, "jitter through a ring, open lanes": ring["if nothing tied the lanes"] / N, "a lane for each depth": ring["a lane for each depth"], "shift for strength one": shift,
                    "shift": {k: shift * v for k, v in halves.items()}, "most for the full loss": 2 * math.sqrt(steps[0] * steps[1]), "most for a light half": sum(steps),
                    "change over the joint, for strength one": loss, "loss given up, nepers": {k: given(loss, k) for k in ("electron", "up quark", "down quark")}}
    # where a row begins to hold, between the strengths worked
    plain = [t for s, t in table.items() if "," not in s]
    S = np.log([float(s) for s in SETS if "," not in s])
    fine = np.linspace(S[0], S[-1], 20001)
    col = lambda f: np.interp(fine, S, [f(t) for t in plain])
    N = np.exp(col(lambda t: math.log(t["waves a side"])))
    R = np.exp(col(lambda t: math.log(t["R"])))
    shift, step = col(lambda t: t["shift for strength one"]), .9 * np.exp(fine)
    full = 2 * step * np.sqrt(R) / (1 + R)
    def begin(ok):
        i = np.argmax(ok)
        assert ok[i:].all()
        return {"step": float(np.exp(fine[i])), "waves a side": float(N[i])}
    lo, hi = min(halves.values()), max(halves.values())
    out = {"strengths far away": a | {"light": 1 / light}, "strength on its own net": halves, "rows": table,
           "from here on": {"light's line holds, by the mark": begin(col(lambda t: t["jitter through a ring, open lanes"]) < MARK),
                            "every half has its full loss with one trim for all": begin(shift * (hi - lo) / 2 < full),
                            "the electron's halves have their full loss untrimmed": begin(shift * halves["electron, left"] < full),
                            "every half has its full loss untrimmed": begin(shift * hi < full), "every half is light untrimmed": begin(shift * hi < step)}}
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(HERE, "out", "window.json"), "w"), indent=1)
