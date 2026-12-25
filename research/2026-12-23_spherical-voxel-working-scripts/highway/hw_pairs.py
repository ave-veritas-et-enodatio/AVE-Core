"""Q1207 and Q1208: which pair of halves could be light, and what holding it would cost.

A half is a weightless wave of one hand. Its antihalf has all labels turned over and the other sign of spin along the way.
Labels of the first family (standard): weak label T3, charge Q, strands' color. Pairs of any two kinds are taken, a half and an antihalf, no charge, no color, both running the same way.
"""
import itertools, json, os
import numpy as np
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
HBARC = 1.973269804e-7                                                                            # eV m

halves = [("nu L", -.5, .5, 0, 0), ("e L", -.5, -.5, -1, 0), ("e R", .5, 0, -1, 0), ("nu R", .5, 0, 0, 0), ("u L", -.5, .5, 2 / 3, 1), ("d L", -.5, -.5, -1 / 3, 1), ("u R", .5, 0, 2 / 3, 1), ("d R", .5, 0, -1 / 3, 1)]   # name, spin along the way, weak label, charge, strand of color
rows = []
for a, b in itertools.product(halves, halves):                                                    # half a and the antihalf of b
    q, s, t, col = a[3] - b[3], a[1] - b[1], a[2] - b[2], a[4] - b[4]
    if abs(q) < 1e-9 and col == 0:
        rows.append((a[0], "anti " + b[0], s, t))
one = [r for r in rows if abs(abs(r[2]) - 1) < 1e-9]; none = [r for r in rows if abs(r[2]) < 1e-9]; free = [r for r in rows if abs(r[3]) < 1e-9]
out = {"pairs without charge or color": rows, "with one unit of spin along the way": len(one), "of these with half a unit of the weak label": sum(abs(abs(r[3]) - .5) < 1e-9 for r in one),
       "without the label": len(free), "of these with any spin along the way": sum(abs(r[2]) > 1e-9 for r in free), "with the label and without spin": [r for r in none if abs(r[3]) > 1e-9]}

# Q1208
sun = 1.495978707e11
out["light's limit 1e-18 eV asks for halves farther apart than, m"] = HBARC / 1e-18; out["that is, distances to the sun"] = HBARC / 1e-18 / sun
out["held within 1e-10 m, eV"] = HBARC / 1e-10; out["held in a ball of 1e-10 m across, walls that let nothing out, both in the lowest state, eV"] = 2 * 2.0427869 * HBARC / .5e-10
out["miss allowed"] = 1e-18 / (HBARC / 1e-10)
# added: many light quanta in one state. A half of one hand can fill each state once, so N pairs in a volume need states up to k = (6 pi^2 N/V)^(1/3)
c, h = 2.99792458e8, 6.62607015e-34; f, U, V = 1.3e9, None, None
Eacc, L, RQ = 25e6, 1.038, 1036.; U = (Eacc * L) ** 2 / (2 * np.pi * f * RQ); N = U / (h * f); V = 9 * np.pi * .1033 ** 2 * L / 9
k = (6 * np.pi ** 2 * N / V) ** (1 / 3)
out["a filled accelerator cavity, 1.3 GHz"] = {"energy stored, J": U, "light quanta in the one mode": N, "volume, m^3": V, "energy of the highest filled half, eV": HBARC * k, "energy of one quantum, eV": h * f / 1.602176634e-19, "cancel to 1 part in": HBARC * k / (h * f / 1.602176634e-19)}
json.dump(out, open(os.path.join(OUT, "pairs.json"), "w"), indent=1, default=float)
print(json.dumps(out, indent=1, default=float))
