"""Which numbers of alike places the turns and mirrors of a repeating medium allow, in three dimensions and in one example in four; and the count of a knot of field for N copies of up and down.
Every kind of turn that a repeating medium in three dimensions can have is part of the turns of a cube or of a six-sided column, so all their subgroups are listed. Whole-number matrices, no fits. Writes turns.json here."""
import itertools, json, os
from fractions import Fraction
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); key = lambda m: tuple(int(round(x)) for x in np.asarray(m).ravel())


def closed(gens, n):
    """All products of some matrices."""
    one = key(np.eye(n)); have = {one}; new = [one]; gens = [np.array(g).reshape(n, n) for g in gens]
    while new:
        fresh = []
        for a in new:
            for g in gens:
                k = key(np.array(a).reshape(n, n) @ g)
                if k not in have: have.add(k); fresh.append(k)
        new = fresh
    return frozenset(have)


def parts(whole, n):
    """All subgroups, from nothing up, by adding one element at a time. With each, a few elements that make it."""
    have = {closed([], n): []}; new = list(have)
    while new:
        fresh = {}
        for g in new:
            for x in whole - g:
                h = closed(have[g] + [x], n)
                if h not in have: fresh.setdefault(h, have[g] + [x])
        have.update(fresh); new = list(fresh)
    return have


CUBE = closed([[0, 0, 1, 1, 0, 0, 0, 1, 0], [0, -1, 0, 1, 0, 0, 0, 0, 1], [-1, 0, 0, 0, -1, 0, 0, 0, -1]], 3); COLUMN = closed([[1, -1, 0, 1, 0, 0, 0, 0, 1], [0, 1, 0, 1, 0, 0, 0, 0, -1], [-1, 0, 0, 0, -1, 0, 0, 0, -1]], 3)
STEPS = {"cube": np.eye(3), "column": np.array([[1, -.5, 0], [0, 3 ** .5 / 2, 0], [0, 0, 1.3]])}                                       # the three steps of each kind of net, as columns

if __name__ == "__main__":
    kinds = {}; sizes = set(); half = set(); divide = set(); flat = True; threes = 0
    for net, whole in (("cube", CUBE), ("column", COLUMN)):
        S = STEPS[net]
        for g in parts(whole, 3):
            m = [np.array(x).reshape(3, 3) for x in g]; kind = tuple(sorted((round(np.linalg.det(a)), round(np.trace(a))) for a in m)); third = [a for a in m if key(a) != key(np.eye(3)) and key(a @ a @ a) == key(np.eye(3))]
            even = sum(np.trace(a) ** 2 + np.trace(a @ a) for a in m) / 2 / len(m); kinds.setdefault(kind, {"turns and mirrors": len(m), "kinds of speed left to long waves": int(round(even)), "has a turn of a third": bool(third)}); divide |= {d for d in range(1, len(m) + 1) if len(m) % d == 0}
            for p in itertools.product(range(-3, 4), repeat=3):
                o = {tuple(a @ np.array(p)) for a in m}; sizes.add(len(o))
                if len(o) == 3:
                    threes += 1; x = [S @ np.array(q) for q in o]; middle = sum(x) / 3; good = [a for a in third if {tuple(a @ np.array(q)) for q in o} == o and tuple(a @ np.array(p)) != p]
                    flat &= bool(good) and any(abs(S @ a @ np.linalg.inv(S) @ np.cross(x[1] - x[0], x[2] - x[0]) - np.cross(x[1] - x[0], x[2] - x[0])).max() < 1e-9 for a in good) and max(np.linalg.norm(q - middle) for q in x) - min(np.linalg.norm(q - middle) for q in x) < 1e-9
            for p in itertools.product((0, 1), repeat=3): half.add(len({tuple(a @ np.array(p) % 2) for a in m}))
    odd = lambda s: sorted(int(x) for x in s if x % 2)
    five = np.zeros((4, 4), int); five[1, 0] = five[2, 1] = five[3, 2] = 1; five[:, 3] = -1; four = closed([five], 4); o4 = {tuple(np.array(a).reshape(4, 4) @ np.array([1, 0, 0, 0])) for a in four}
    # the count: electron, N ups and N downs. Through one pair of directions a charge of one unit sees n, the downs see d with sum -s n, the ups d + n. Only odd and even matter
    count = {}
    for N in range(1, 9):
        for s in range(N + 1):
            seen = [(n, d) for n in (0, 1) for d in itertools.product((0, 1), repeat=N) if (sum(d) + s * n) % 2 == 0]; D = np.array([d for _, d in seen]); n = np.array([x for x, _ in seen]); U = (D + n[:, None]) % 2
            count.setdefault(N, []).append(bool(((np.outer(n, n) + D @ D.T + U @ U.T) % 2 == 0).all()))
    out = {"kinds found": len(kinds), "numbers of alike places about a middle": sorted(int(x) for x in sizes), "odd ones": odd(sizes), "odd numbers that divide a number of turns, so the only odd sets there can be anywhere in such a medium": odd(divide), "numbers of alike half-way places in the repeating cell": sorted(half), "odd ones among these": odd(half), "sets of three looked at": threes, "each three lies flat and even round a turn of a third": bool(flat),
           "kinds even enough for light": sum(k["kinds of speed left to long waves"] == 1 for k in kinds.values()), "all of these have a turn of a third": all(k["has a turn of a third"] for k in kinds.values() if k["kinds of speed left to long waves"] == 1), "numbers of turns and mirrors": sorted({k["turns and mirrors"] for k in kinds.values()}),
           "in four dimensions": {"turns in the example": len(four), "alike places": len(o4)}, "N copies can be exactly alike on both sides, for every whole share": {N: all(v) for N, v in count.items()}, "for any whole share at all": {N: any(v) for N, v in count.items()}, "charges that balance, for N copies": {N: [str(Fraction(N + 1, 2 * N)), str(Fraction(1 - N, 2 * N))] for N in range(1, 9)}}
    json.dump(out, open(os.path.join(HERE, "turns.json"), "w"), indent=1); print(json.dumps(out, indent=1))
