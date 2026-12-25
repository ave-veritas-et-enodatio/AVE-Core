"""Second ways to the figures that carry this step: the linked loops' coupling from the closed form of a round loop's field, the second-order energy of a folded line from the full energy of
small bends, the holding of a pattern on longer chains, and the drawn ropes' links from Gauss's integral.  Prints and writes check.json"""
import json, math
import numpy as np
from scipy.spatial.transform import Rotation as Turn
from scipy.special import ellipe, ellipk
import tp_chain, tp_loops
from tp_ropes import strand

out = {}

# ------------------------------------------------------------------ 1. the coupling, from the vector potential of a round loop in closed form
def coupling(tilt, points=4000):
    one, two = tp_loops.loop(tilt, 0, points), tp_loops.loop(tilt, 2 * np.pi / 3, points)
    center, normal = np.array([math.sin(tilt), 0, 0]), np.array([0, -math.sin(tilt), math.cos(tilt)])
    d = two[0] - center[:, None]
    high = normal @ d
    flat = d - np.outer(normal, high)
    rho = np.linalg.norm(flat, axis=0)
    k2 = 4 * rho / ((1 + rho) ** 2 + high ** 2)
    k = np.sqrt(k2)
    size = 1 / (np.pi * k) * np.sqrt(1 / rho) * ((1 - k2 / 2) * ellipk(k2) - ellipe(k2))              # in units of mu0 times the current
    along = np.cross(normal, (flat / rho).T).T
    return float((size * (along * two[1]).sum(axis=0)).sum())


stored = {r["tilt"]: r["coupling"] for r in json.load(open("loops.json"))["tilts"]}
out["coupling"] = {d: [coupling(math.radians(d)), stored[d]] for d in (10, 30, 50, 70)}
print("coupling, closed form against double sum:", {d: ["%.8f" % x for x in v] for d, v in out["coupling"].items()})
assert all(abs(a - b) < 1e-6 for a, b in out["coupling"].values())

# ------------------------------------------------------------------ 2. the folded line: energy of small bends worked out in full, frame by frame
def energy(loops, own, b, c, ripple, a, d, points):
    """Energy of a closed line of length 1 in N flat loops after its frame at each place has been turned by small angles: a cos about the normal, d sin about the line."""
    angle = 2 * np.pi * loops * np.arange(points + 1) / points
    frame = Turn.from_euler("z", angle[:, None])                                                                # columns: line, normal; z is the one across
    p = ripple / loops
    tangent, normal = frame.apply([1, 0, 0]), frame.apply([0, 1, 0])
    small = Turn.from_rotvec(normal * (a * np.cos(p * angle))[:, None] + tangent * (d * np.sin(p * angle))[:, None])
    new = small * frame
    bend = (new[:-1].inv() * new[1:]).as_rotvec() * points                                            # turning per length, in the line's own frame: line, normal, across
    return float(((bend[:, 2] - 2 * np.pi * own) ** 2 + b * bend[:, 1] ** 2 + c * bend[:, 0] ** 2).sum() / points / 2)


b, c = 1.0, 0.75                                               # a round line, as in tp_fold.py
out["fold"] = []
for loops, own, ripple in ((1, 1.7, 2), (3, 2.0, 2), (3, 2.3, 2), (3, 3.7, 4), (3, 4.0, 4)):
    p, m, kappa = ripple / loops, 1 - own / loops, 2 * np.pi * loops
    table = np.array([[b * p * p + c - m, -p * (b + c - m)], [-p * (b + c - m), b + c * p * p - m]])
    small, way = np.linalg.eigh(table)
    a, d = way[:, 0]
    eps = 2e-3
    full = (energy(loops, own, b, c, ripple, eps * a, eps * d, 6000) - energy(loops, own, b, c, ripple, 0, 0, 6000)) / eps ** 2
    short = kappa ** 2 / 4 * small[0]
    out["fold"].append(dict(loops=loops, own=own, ripple=ripple, full=full, short=float(short)))
    print("fold: %d loops, own bend %.1f, ripple %d: full energy %+.5f, short form %+.5f" % (loops, own, ripple, full, short))
assert all(abs(x["full"] - x["short"]) < 2e-3 * abs(x["short"]) + 2e-3 for x in out["fold"])

# ------------------------------------------------------------------ 3. the chain, longer
rows = {r["width"]: r for r in json.load(open("chain.json"))["rows"]}
out["chain"] = {}
for width in (1.0, 2.0, 3.0):
    holds = [float(tp_chain.rest(width, True, half) - tp_chain.rest(width, False, half)) for half in (75, 90)]
    out["chain"][width] = holds + [rows[width]["holds"]]
    print("chain, width %.0f: held with" % width, ["%.6e" % x for x in out["chain"][width]])
    assert max(abs(x / rows[width]["holds"] - 1) for x in holds) < 1e-4


# ------------------------------------------------------------------ 4. the ropes as they are drawn
def with_steps(place):
    return place, (np.roll(place, -1, axis=1) - np.roll(place, 1, axis=1)) / 2


out["ropes"] = {}
for kind, steps in (("twisted", 3), ("plaited", 3)):
    lines = [with_steps(strand(kind, steps, j)) for j in range(3)]
    out["ropes"]["%s %d" % (kind, steps)] = [round(tp_loops.linking(lines[i], lines[j]), 4) + 0.0 for i, j in ((0, 1), (0, 2), (1, 2))]
    print("rope as drawn,", kind, steps, "steps: two lines linked", out["ropes"]["%s %d" % (kind, steps)])


def crossings(kind, steps, fine=24001):
    """The rope as drawn, read off crossing by crossing on its way once round: which two places, and which of the two lies on top."""
    rounds = 1 if steps % 3 == 0 else 3
    lines = [strand(kind, steps, j, fine) for j in range(1 if rounds == 3 else 3)]
    parts = [line[:, i * fine:(i + 1) * fine] for line in lines for i in range(rounds)]
    side, high = np.array([np.hypot(p[0], p[1]) for p in parts]), np.array([p[2] for p in parts])
    order, word = side.argsort(axis=0), []
    for i in np.flatnonzero((order[:, 1:] != order[:, :-1]).any(axis=0)):
        moved = np.flatnonzero(order[:, i] != order[:, i + 1])
        assert len(moved) == 2
        low, up = order[moved, i]
        word.append((int(moved[0]) + 1, 1 if high[low, i] > high[up, i] else -1))
    return word


out["crossings"] = {}
for kind, steps in (("plaited", 1), ("plaited", 3), ("twisted", 3)):
    word = out["crossings"]["%s %d" % (kind, steps)] = crossings(kind, steps)
    places, tops = [w[0] for w in word], [w[1] for w in word]
    assert len(word) == 2 * steps and all(a != b for a, b in zip(places, places[1:]))                 # inner pair and outer pair by turns
    assert all((a != b) if kind == "plaited" else (a == b) for a, b in zip(tops, tops[1:]))            # plaited: over and under by turns; twisted: always the same
    print("rope as drawn,", kind, steps, "steps, crossing by crossing:", word)
json.dump(out, open("check.json", "w"), indent=1)
