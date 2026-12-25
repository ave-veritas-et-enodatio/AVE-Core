"""Counting only. First: which sets of one to six quarks and antiquarks can load three strands alike (Q718). Second: for ten kinds of three, what the moves that nothing notices leave free (Q719).
A quark's load: up is a unit on two strands, down is a unit the other way on one. What is free is what no move changes; the number of ways is the average, over the moves, of the product of the characters."""
import itertools, json
from fractions import Fraction as F
import numpy as np

MOST = 6; w = np.exp(2j * np.pi / 3)

# ---- Q718: loads on three strands ----
up = [np.array(x) for x in ((1, 1, 0), (1, 0, 1), (0, 1, 1))]; down = [-np.array(x) for x in np.eye(3, dtype=int)]; LOADS = {"u": up, "d": down, "anti-u": [-x for x in up], "anti-d": [-x for x in down]}; SHARE = {"u": F(2, 3), "d": F(-1, 3), "anti-u": F(-2, 3), "anti-d": F(1, 3)}


def even_loads(kinds):
    """All loads k on every strand alike that a set can add up to."""
    sums = {(0, 0, 0)}
    for kind in kinds: sums = {tuple(np.array(s) + x) for s in sums for x in LOADS[kind]}
    return sorted({int(s[0]) for s in sums if len(set(s)) == 1})


sets = [c for n in range(1, MOST + 1) for c in itertools.combinations_with_replacement(LOADS, n)]; rows = []
for c in sets:
    extra = sum(1 if not k.startswith("anti") else -1 for k in c); charge = sum(SHARE[k] for k in c); rows.append((c, extra, charge, even_loads(c)))
balanced = [r for r in rows if r[3]]; loads = {"sets counted": len(sets), "sets that can load the three alike": len(balanced), "sets with quarks less antiquarks a multiple of three": sum(r[1] % 3 == 0 for r in rows), "the two are the same sets": all(bool(r[3]) == (r[1] % 3 == 0) for r in rows), "every one of them has a whole charge": all(r[2].denominator == 1 for r in balanced), "the even load is the charge": all(set(r[3]) == {int(r[2])} for r in balanced), "sets with a whole charge that cannot": sum(r[2].denominator == 1 and not r[3] for r in rows), "sizes": {n: [sum(len(r[0]) == n for r in rows), sum(len(r[0]) == n for r in balanced)] for n in range(1, MOST + 1)}, "proton, neutron, pion, one up, an up and a down": [even_loads(c) for c in (("u", "u", "d"), ("u", "d", "d"), ("u", "anti-d"), ("u",), ("u", "d"))]}


# ---- Q719: ten threes ----
def group(*generators):
    """All matrices that the generators make."""
    found = [np.eye(3, dtype=complex)]; fresh = list(found)
    while fresh:
        new = []
        for a in fresh:
            for g in generators:
                b = a @ g
                if not any(np.abs(b - x).max() < 1e-9 for x in found): found.append(b); new.append(b)
        fresh = new
    return np.array(found)


turn = np.eye(3)[[1, 2, 0]].astype(complex); swap = np.eye(3)[[1, 0, 2]].astype(complex); half = np.diag([1, -1, -1]).astype(complex); quarter = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]], complex); third = w * np.eye(3); steps = np.diag([1, w, w ** 2]); plain = lambda ms: (np.trace(ms, axis1=1, axis2=2), np.full(len(ms), 1 / len(ms)))


def phases(n, swaps=False):
    """A phase of its own for each strand, together nought; with the swaps, taken with the sign that keeps the whole the same."""
    a = 2 * np.pi * np.arange(n) / n; x, y = (q.ravel() for q in np.meshgrid(a, a)); chi = np.exp(1j * x) + np.exp(1j * y) + np.exp(-1j * (x + y)); W = np.full(len(chi), 1 / len(chi))
    if not swaps: return chi, W
    pair = -np.exp(1j * x)                                                                        # swapping two strands leaves one in place: entries a, b with the third fixed by the whole being kept, -ab times the third is 1
    return np.concatenate([chi, pair, np.zeros(1)]), np.concatenate([W / 6, W / 2, [1 / 3]])


def any_mixing(n):
    """All mixings of three, by their phases, weighted as such mixings are."""
    a = 2 * np.pi * np.arange(n) / n; x, y = (q.ravel() for q in np.meshgrid(a, a)); z = np.exp(1j * np.array([x, y, -(x + y)])); W = np.abs((z[0] - z[1]) * (z[1] - z[2]) * (z[2] - z[0])) ** 2; return z.sum(0), W / W.sum()


def any_turn(n):
    """All turns in space, by their angle."""
    a = 2 * np.pi * (np.arange(n) + .5) / n; W = 1 - np.cos(a); return 1 + 2 * np.cos(a) + 0j, W / W.sum()


THREES = [("the three ways, swapped by the voxel's turns", plain(group(turn))), ("three ports beside an odd one, swapped by turns about it", plain(group(turn))), ("the three ways, each with a sense, under the voxel's turns", plain(group(turn, half))), ("the voxel's three axes, free to point anywhere", any_turn(64)), ("a twist by a third, the same on all", plain(group(third))), ("that and a turn that swaps them", plain(group(third, turn))), ("that and a twist that steps by a third", plain(group(third, turn, steps))), ("a phase of its own for each", phases(24)), ("that and swapping them", phases(24, True)), ("any mixing of the three", any_mixing(32))]
CARRIERS = [(0, 0, 0), (0, 0, 0), (0, 0, 0), (3, .5, .5), (0, 0, 0), (0, 0, 0), (0, 0, 0), (2, 1 / 3, 0), (2, 1 / 3, 0), (8, 4 / 3, 3)]      # how many, the weight at a line's end, the weight with which they push on each other; unit weight a half for each load
MEASURED = {"end": (1.45, .27), "each other": (2.88, .27)}; table = []
for (name, (chi, W)), (many, end, other) in zip(THREES, CARRIERS):
    free = {}
    for n in range(1, MOST + 1):
        for q in range(n + 1):
            count = (W * chi ** q * chi.conj() ** (n - q)).sum(); assert abs(count - round(count.real)) < 1e-9, (name, q, n, count); free["%d,%d" % (q, n - q)] = int(round(count.real))
    whole = all(v == 0 for k, v in free.items() if (int(k.split(",")[0]) - int(k.split(",")[1])) % 3); six = 11 / 3 * other - 4 / 3 * .5 * 6
    table.append({"three": name, "one quark": free["1,0"], "two quarks": free["2,0"], "pions": free["1,1"], "protons": free["3,0"], "only whole charges free up to six": whole, "carriers": many, "weight at an end": end, "weight on each other": other, "as measured": bool(many and abs(end - MEASURED["end"][0]) < 2 * MEASURED["end"][1] and abs(other - MEASURED["each other"][0]) < 2 * MEASURED["each other"][1]), "how the hold grows on the way out with six kinds": six if many else None, "free": free})
json.dump({"loads": loads, "threes": table}, open("count.json", "w"), indent=1)
print(json.dumps(loads, indent=1))
for i, r in enumerate(table): print(i + 1, {k: v for k, v in r.items() if k != "free"})
