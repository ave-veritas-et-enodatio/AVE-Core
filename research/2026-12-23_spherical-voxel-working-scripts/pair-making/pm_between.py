"""Added after: does the plain part of a pair go through nought anywhere between a draw of 1000 and a push of 1000?

For each of the four pieces the lowest pair that is even under the trade of light's signs and under the half turn that swaps its ends.
Usage: pm_between.py. Writes out/between.json."""
import numpy as np

import pm_common as pm
import pm_pairs as pp
from pm_common import te

if __name__ == "__main__":
    foam = te.Foam(*te.kelvin(4))
    U = pp.push(foam)
    size = np.geomspace(.03, 1000, 60)
    strengths = np.r_[-size[::-1], 0, size]
    data = {}
    for name, rows in (("seam, walls alike", pp.round_a_seam(foam, 0, False, strengths)), ("seam, walls by area", pp.round_a_seam(foam, 0, True, strengths)),
                       ("large wall", pp.across_a_wall(foam, int(np.argmax(foam.area)), strengths[::4], U)), ("small wall", pp.across_a_wall(foam, int(np.argmin(foam.area)), strengths[::4], U))):
        out = []
        for r in rows:
            a = np.array([complex(*x) for x in r["half-turned"]])
            n = np.array(r["way"]) / np.linalg.norm(r["way"])
            even = r["when light's plus and minus trade places"] > .9 and max(abs(r["plain"]), abs(a @ n)) > 1e-3
            out.append((r["push"], bool(even), r["plain part"], r["plain"]))
        good = [x for x in out if x[1]]
        data[name] = {"push, even kind, plain part, plain": out}
        print("%-20s even kind from a draw of %.0f to a push of %.2f: plain part %.4f to %.4f, plain number %.3f to %.3f" %
              (name, -good[0][0], good[-1][0], min(x[2] for x in good), max(x[2] for x in good), min(x[3] for x in good), max(x[3] for x in good)))
    pm.save("between.json", data)
