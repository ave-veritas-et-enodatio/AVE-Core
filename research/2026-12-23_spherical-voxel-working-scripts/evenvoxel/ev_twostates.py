"""What two more half units may cost, on walls and along the seams, from two plain states of the vacuum. (Added after the lines Q2145 to Q2149.)

Usage: ev_twostates.py <walls|seams|along|ends|apart> <kelvin|seed> <voxels> <alike|area> <steps> <price over the electron's own> [draws] [links]
       ev_twostates.py table                                              all of them together, from out/
       ev_twostates.py speed                                              how fast a long wave runs against the half unit alone, with pairs alike, Kelvin's foam
Two more half units cost a place c, so every link that is lit costs c. Two states are compared, both worked in full:
  full    all signs right. A link is lit half of the time. What it wins by being lit a little less is added, each link for itself, as in ev_cost.py,
          but from what turning it over costs once the sea has settled
  other   all patterns of signs at once with equal shares, each with its own sea. Its level is the mean over all patterns, and a link is lit
          (1 - O) / 2 of the time, O being the overlap of two seas that differ in that one sign. A sea worked for a higher price holds fewer pairs:
          that costs level and leaves the links darker, so several are tried and the one that wins first counts
The floor is c = 2 D / L, with D the mean level of all signs at random over the right ones and L links, both a voxel. Up to there the full one lies
lower even if the other had its lit links for nothing and the first won nothing. With N kinds D counts N times, and the overlap is O to the power N.
Beyond a third of what turning a link over costs the sum for the full one is not to be trusted (ev_cost.py corner).
"""
import json
import sys
from collections import defaultdict

import numpy as np
from scipy.optimize import brentq

from ev_common import BEAT, KINDS, OUT, save                        # first: it knows where the other folders are
from ev_rings import NETS

OWN = dict(walls=1., seams=1., along=5 / 3, ends=1., apart=1.)      # so much stronger the electron's own pairs have to be for light's speed (along: corners/out/whole.json; the last two: ev_twostates.py speed)


def states(net, which, size, by_area, r, factor, draws, links, seed=11):
    sea = NETS[net](which, size, by_area, r)
    if net not in ("walls", "seams"):                               # large tables: one wave
        sea.phase = sea.phase[:1]
    E, n, rng, places = sea.price, sea.size, np.random.default_rng(seed), getattr(sea, "places", sea.n)

    def polar(u, ph, price):
        """The sea made for one price, and its level at the electron's own price E."""
        W, s, Vh = np.linalg.svd(sea.table(price, u, ph))
        Q = W @ Vh
        return Q, 2 * places * E - s.sum() - (E - price) * np.trace(Q).real

    def turn_over(u, w):
        return np.where(np.arange(sea.nw) == w, -u, u)

    one, over, overlap = np.ones(sea.nw), [], []
    right = [polar(one, ph, E)[1] for ph in sea.phase]
    for _ in range(draws):
        u, some = rng.choice((-1., 1.), sea.nw), rng.choice(sea.nw, links, replace=False)
        for ph, best in zip(sea.phase, right):
            Q, level = polar(u, ph, E * factor)
            over.append((level - best) / n)
            overlap += [np.exp(np.linalg.slogdet((Q + polar(turn_over(u, w), ph, E * factor)[0]) / 2)[1]) for w in some]
    turned = np.array([np.mean([polar(turn_over(one, w), ph, E)[1] - best for ph, best in zip(sea.phase, right)]) for w in rng.choice(sea.nw, 6, replace=False)])
    D, O, L = float(np.mean(over)), float(np.mean(overlap)), sea.nw / n
    joule, rows = float(sea.joule if net == "walls" else .75 * BEAT / sea.f.unit * OWN[net]), []
    for N in (1, KINDS):
        ahead = lambda c: N * D + L / 2 * float(np.mean(np.hypot(N * turned, c) - N * turned)) - c * L / 2 * O ** N
        top = float(np.median(N * turned))                          # beyond this the recipe says nothing
        level = brentq(ahead, 0, top) if ahead(top) < 0 else None
        rows.append(dict(kinds=N, floor=2 * N * D / L, level=level, share=level and level / top))
    out = dict(net=net, foam=which, voxels=n, by_area=by_area, steps=r, price=E, factor=factor, links=L, draws=draws, over_right=D, error=float(np.std(over) / np.sqrt(len(over))), overlap=O,
               turned=[float(turned.min()), float(turned.max())], pair_in_joules=joule, rows=rows)
    print("%-5s foam %-6s %2d voxels, %-5s, sea for %.2f of the price: %.3f +- %.3f pairs a voxel over the right signs, overlap %.3f, a link turned over costs %.2f to %.2f; floor for one kind %.0f J" % (
        net, which, n, "area" if by_area else "alike", factor, D, out["error"], O, turned.min(), turned.max(), rows[0]["floor"] * joule), flush=True)
    return out


def speed():
    """The lowest level of a long wave over the same of the half unit alone, both at the price at which they are light."""
    lowest = {}
    for net in ("seams", "along", "ends", "apart"):
        sea = NETS[net]("kelvin", 16, False, .75)
        way = np.array(sea.f.way)
        for part in (.1, .2):                                       # of a turn, in radian, once round the box
            s = np.linalg.svd(sea.table(sea.price, np.ones(sea.nw), np.exp(-1j * part * way[:, 0] / np.max(sea.f.side))), compute_uv=False)
            lowest[net, part] = s[-1]
        print("%-5s price %.4f, at rest %.0e; a long wave against the half unit alone: %.4f, %.4f" % (
            net, sea.price, np.linalg.svd(sea.table(sea.price, np.ones(sea.nw), np.ones(sea.nw)), compute_uv=False)[-1], *(lowest[net, p] / lowest["seams", p] for p in (.1, .2))), flush=True)
    save("speed.json", {"%s %g" % k: float(v / lowest["seams", k[1]]) for k, v in lowest.items()})


def table():
    got = defaultdict(list)
    for p in sorted(OUT.glob("twostates_*.json")):
        x = json.loads(p.read_text())
        got[x["net"], str(x["foam"]), x["voxels"], x["by_area"]].append(x)
    rank = dict(walls=0, seams=1, along=2, ends=3, apart=4)
    for (net, which, n, area), runs in sorted(got.items(), key=lambda x: (rank[x[0][0]], x[0][1] != "kelvin", x[0][1:])):
        joule, own, words = runs[0]["pair_in_joules"], next(x for x in runs if x["factor"] == 1), []
        for k, row in enumerate(own["rows"]):
            low = [(x["rows"][k]["level"], x["rows"][k]["share"], x["factor"]) for x in runs if x["rows"][k]["level"]]
            words.append("%2d kinds: floor %.0f J (%.2f beats), level %s" % (row["kinds"], row["floor"] * joule, row["floor"] * joule / BEAT,
                         "%.0f J, %.2f of a link turned over, sea for %.1f of the price" % (min(low)[0] * joule, *min(low)[1:]) if low else "not found"))
        print("   %-5s foam %-6s %2d voxels, %-5s, a pair %.0f J. " % (net, which, n, "area" if area else "alike", joule) + ". ".join(words))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] in ("table", "speed"):
        dict(table=table, speed=speed)[a[0]]()
    else:
        save("twostates_%s_%s_%s_%s_%s_%s.json" % tuple(a[:6]), states(a[0], a[1] if a[1] == "kelvin" else int(a[1]), int(a[2]), a[3] == "area", float(a[4]), float(a[5]),
                                                                    int(a[6]) if len(a) > 6 else 24, int(a[7]) if len(a) > 7 else 3))
