"""Sums: rings round full lines and tight knots, ports that are full or empty, what fast electrons would see, which cut of the four-port net shuts the fewest ports, the edges of a solid patch, and three corners set beside the proton, the neutron and the Delta.
Arithmetic on counted places and on published numbers. Writes sums.json here."""
import itertools, json, math, os
from fractions import Fraction as F
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); TIGHT = {"plain ring": 2 * math.pi, "two linked rings": 25.13, "(2,3)": 32.74, "(2,5)": 47.20, "Borromean rings": 58.01}      # lengths over radius, Ashton and others 2011


def ring(k):
    """The shortest ring round k full lines of the same width, over the radius: a band round their middles, two radii off."""
    middles = {1: [(0, 0)], 2: [(0, 0), (2, 0)], 3: [(0, 0), (2, 0), (1, 3 ** .5)], 4: [(0, 0), (2, 0), (2, 2), (0, 2)]}[k]; m = np.array(middles, float); band = sum(np.linalg.norm(m[i] - m[i - 1]) for i in range(len(m))) if k > 1 else 0.; return 4 * math.pi + band


def ports():
    """What goes in comes out, with three alike ports that carry one share or none and an odd port that carries three or none, either way."""
    out = [(a, b, c, d) for a, b, c in itertools.product((-1, 0, 1), repeat=3) for d in (-3, 0, 3) if a + b + c + d == 0]
    return {"fillings": len(out), "with the odd port shut, how many alike ports carry a share": sorted({abs(a) + abs(b) + abs(c) for a, b, c, d in out if d == 0}), "with the odd port full": sorted({abs(a) + abs(b) + abs(c) for a, b, c, d in out if d})}


def cuts():
    """Ports shut by a flat cut through the four-port net, for each square of the cube's edge, at the place where the cut shuts the fewest."""
    base = [np.array(b) for b in ((0, 0, 0), (0, .5, .5), (.5, 0, .5), (.5, .5, 0))]; arms = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / 4; out = {}
    for name, n in (("square to a port", (1, 1, 1)), ("square to a face's diagonal", (1, 1, 0)), ("square to a cube's edge", (1, 0, 0))):
        n = np.array(n) / np.linalg.norm(n); heights = []                                        # each port as the pair of heights it joins, over one repeat of the cube
        for b in base:
            for a in arms: heights.append(sorted((b @ n, (b + a) @ n)))
        period = {"square to a port": 1 / 3 ** .5, "square to a face's diagonal": 1 / 2 ** .5 / 2, "square to a cube's edge": .5}[name]; best = min(sum(math.floor((hi - z) / period - 1e-9) - math.floor((lo - z) / period - 1e-9) for lo, hi in heights) for z in np.linspace(0, period, 97)[:-1] + 1e-4)
        out[name] = best * period                                                                # ports cut by all planes a period apart, over the volume of one cube, times the period
    return out


def solid(n):
    """A solid patch with four faces, each square to a port: the charge when every unit passes from its voxel to a gap, with the four sets of places cut to the same middle."""
    t = lambda k: (k + 1) * (k + 2) * (k + 3) // 6; return t(n) + t(n - 1 + 4) - t(n - 2 + 4) - t(n - 3 + 4)


if __name__ == "__main__":
    r = {k: ring(k) for k in (1, 2, 3, 4)}; Q = lambda *q: sum(F(x) ** 2 for x in q) / len(q); s = [solid(n) for n in range(10, 60, 10)]
    three = [{"electrons on the three corners": k, "charges of the corners": [str(F(-1, 3))] * k + [str(F(2, 3))] * (3 - k), "sum": 2 - k, "particle with this charge": ["Delta++", "proton, Delta+", "neutron, Delta0", "Delta-"][k], "spin if only the electrons bring half a unit each": "half and odd" if k % 2 else "whole", "spin if every corner holds one electron or one neutrino": "half and odd"} for k in range(4)]
    out = {"shortest ring round 1, 2, 3 and 4 full lines, over the radius": r, "weights as length": {"Borromean rings over a plain ring": TIGHT["Borromean rings"] / TIGHT["plain ring"], "(2,5) over (2,3)": TIGHT["(2,5)"] / TIGHT["(2,3)"], "measured, proton over electron": 1836.15}, "full ports, three to one": ports(),
           "neutron over proton for fast electrons": {"three loops of +1/3, and of 0 in the neutron": str(Q(0, 0, 0) / Q(F(1, 3), F(1, 3), F(1, 3))), "least and most for up and down quarks": [str(Q(F(-1, 3)) / Q(F(2, 3))), str(Q(F(2, 3)) / Q(F(-1, 3)))], "measured at 0.195 and 0.825 of the momentum": [.724, .455]},
           "mean square charge of up and down": {"whole charges handed round three places": str(Q(1, 1, 0, 0, 0, -1)), "thirds": str(Q(F(2, 3), F(-1, 3)))}, "ports shut for each square of the cube's edge": cuts(), "solid patch, charge at edges of 10 to 50 steps": s, "of it for each step of each of its six edges": [(b - a) / 60 for a, b in zip(s, s[1:])], "three corners": three,
           "sizes": {"voxels across a proton of 0.84 fm at a spacing of 5e-28 m": .84e-15 / 5e-28, "an edge at the grain's own strength over the strong force's steady pull": 1.0545718e-34 * 2.99792458e8 / 5e-28 ** 2 / (.18 / .1973269804 * 1.602176634e-10 / 1e-15)}}
    json.dump(out, open(os.path.join(HERE, "sums.json"), "w"), indent=1); print(json.dumps(out, indent=1))
