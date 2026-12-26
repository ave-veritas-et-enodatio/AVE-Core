"""Q1838 and Q1839: whole-number counts with gyrators.

A thing has q line ends and m partner ends, one entry for each wire. Its film image has S q + C m and -S^T m. It is its own film image
up to what the vacuum can take in if the difference b of the two does not exclude its like and the thing does not notice b.
Usage: fp_count.py"""
import itertools

import numpy as np

import fp_common as fp


def sees(q, m, Q, M):
    return (q * M).sum(-1) - (m * Q).sum(-1)


def own(q, m, S, C):
    bq, bm = q - (q @ S.T + m @ C.T), m + m @ S
    return ((bq * bm).sum(-1) % 2 == 0) & (sees(q, m, bq, bm) == 0)


def one_wire(most=6):
    v = np.arange(-most, most + 1)
    q, m = (x.reshape(-1, 1) for x in np.meshgrid(v, v, indexing="ij"))
    out = {}
    for units in (0, 2, 4, 6):
        for s in (1, -1):
            for c in {units, -units}:
                S, C = np.array([[s]]), np.array([[c]])
                assert ((q * m).sum(1) % 2 == ((q * s + c * m) * (-s * m)).sum(1) % 2).all()       # a film image excludes just as the thing does
                k = own(q, m, S, C)
                odd = (q * m).sum(1) % 2 == 1
                r = out.setdefault(str(units), [])
                r.append([int(k.sum()), int((k & odd).sum())])
    return {u: {"own film images": sorted({x[0] for x in r}), "of these exclude": sorted({x[1] for x in r})} for u, r in out.items()}


def strands(n, most=4, turns=3):
    """One strand's end beside partner ends that take all n strands alike."""
    q = np.zeros((1, n), int)
    q[0, 0] = 1
    one, tried = [], 0
    for z, x in itertools.product(range(-most, most + 1), repeat=2):        # z units on a strand, x between two strands
        if z % 2 or (n == 1 and x):
            continue
        tried += 1
        C = x + (z - x) * np.eye(n, dtype=int)
        for mu in range(-turns, turns + 1):
            m = np.full((1, n), mu)
            if own(q, m, np.eye(n, dtype=int), C)[0] and (q * m).sum() % 2:
                one.append([z, x, mu])
    two = []
    S = np.kron([[0, 1], [1, 0]], np.eye(n, dtype=int))
    for mu in range(-turns, turns + 1):                                     # two lanes that the film swaps, no gyrator
        Q, M = np.r_[q[0], 0 * q[0]][None], np.r_[np.full(n, mu), np.zeros(n, int)][None]
        if own(Q, M, S, 0 * S)[0] and (Q * M).sum() % 2:
            two.append(mu)
    return {"gyrators tried in one lane": tried, "one lane: on a strand, between strands, partner ends": one, "two lanes, no gyrator: partner ends": two}


if __name__ == "__main__":
    out = {"one wire, by the units that the gyrators bring": one_wire(), "strands": {str(n): strands(n) for n in (1, 2, 3, 4)}}
    fp.save("count.json", out)
    for k, v in out.items():
        for a, b in v.items():
            print(k, a, b)
