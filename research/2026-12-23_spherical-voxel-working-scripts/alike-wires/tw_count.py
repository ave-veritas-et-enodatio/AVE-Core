"""Q1831 and Q1832: what a film run backwards allows, counted in whole numbers.

A thing has q line ends and m partner ends, one entry for each wire. Led once round b, a thing a sees q_a.m_b - m_a.q_b whole
turns, and it excludes its like if q.m is odd. A film run backwards makes q -> S q and m -> -S^T m, with S S = 1.
Everything is found by trying it out. Usage: tw_count.py. Writes out/count.json."""
import itertools
import json
import os
from math import gcd
from pathlib import Path

import numpy as np

OUT = Path(os.environ.get("TW_OUT", Path(__file__).resolve().parent / "out"))


def rows(k, most):
    return np.array(list(itertools.product(range(-most, most + 1), repeat=k)))


def swaps(S):
    """How many pairs of wires the film swaps: the rank of S - 1, read odd or even."""
    M, r = (S - np.eye(len(S), dtype=int)) % 2, 0
    for c in range(len(S)):
        p = next((i for i in range(r, len(S)) if M[i, c]), None)
        if p is not None:
            M[[r, p]] = M[[p, r]]
            for i in range(len(S)):
                if i != r and M[i, c]:
                    M[i] ^= M[r]
            r += 1
    return r


def films(k, entries, most):
    """Every S with entries up to `entries`, and every end with up to `most` ends of a sort in each wire."""
    v = rows(k, most)
    q, m = np.repeat(v, len(v), 0), np.tile(v, (len(v), 1))
    out = {}
    for x in itertools.product(range(-entries, entries + 1), repeat=k * k):
        S = np.array(x).reshape(k, k)
        if (S @ S != np.eye(k, dtype=int)).any():
            continue
        qf, mf = q @ S.T, -m @ S                                # the film image
        sees = (q * mf).sum(1) - (m * qf).sum(1)
        cq, cm = qf - q, mf - m                                 # the bundle by which the two differ
        own = (q * cm).sum(1) - (m * cq).sum(1) == 0            # the end does not notice it
        assert ((cq * cm).sum(1) == 0).all()                    # nor does the bundle exclude its like, so it can fill the vacuum
        odd = (q * m).sum(1) % 2 == 1
        r = out.setdefault(swaps(S), {"ways of the film": 0, "ways that let some end exclude": 0, "ends that are their own film image": 0, "of these exclude": 0, "an odd number of whole turns between a part and its film image": 0})
        r["ways of the film"] += 1
        r["ways that let some end exclude"] += int((own & odd).any())
        r["ends that are their own film image"] += int(own.sum())
        r["of these exclude"] += int((own & odd).sum())
        r["an odd number of whole turns between a part and its film image"] += int((sees % 2 != 0).sum())
    return {"%d pairs of wires swapped" % k: v for k, v in sorted(out.items())}


def bundles(most):
    """Two wires that the film swaps: all bundles that the film leaves as they are but for a sign, and what they leave loose."""
    X = rows(4, most)
    film = lambda x: np.stack([x[..., 1], x[..., 0], -x[..., 3], -x[..., 2]], -1)
    odd = (X[:, 0] * X[:, 2] + X[:, 1] * X[:, 3]) % 2 == 1
    out, least = {"neither": 0, "a line's end excludes": 0, "a partner's end excludes": 0, "both": 0}, {}
    for c in X:
        if not c.any() or gcd(*map(int, np.abs(c))) != 1 or c[np.nonzero(c)[0][0]] < 0:
            continue
        if not ((film(c) == c).all() or (film(c) == -c).all()):
            continue
        assert (c[0] * c[2] + c[1] * c[3]) % 2 == 0             # the bundle itself does not exclude
        loose = X[:, 0] * c[2] + X[:, 1] * c[3] - X[:, 2] * c[0] - X[:, 3] * c[1] == 0

        def whole(d):                                           # is each row a whole number of bundles?
            i = np.nonzero(c)[0][0]
            n = d[:, i] // c[i]
            return (d == n[:, None] * c).all(1)

        x = X[loose & odd]
        line, partner = bool(whole(film(x) - x).any()), bool(whole(film(x) + x).any())
        kind = ["neither", "a line's end excludes", "a partner's end excludes", "both"][line + 2 * partner]
        out[kind] += 1
        size = int(np.abs(c).sum())
        if size < least.get(kind, (99,))[0]:
            least[kind] = (size, c.tolist())
    return {"up to": most, "bundles": sum(out.values()), **out, "smallest, ends in all and which (line ends in wire 1 and 2, partner ends in wire 1 and 2)": least}


def loose(most):
    """What is loose if foursomes fill the vacuum, and if pairs of ends of one wire fill it too."""
    X = rows(4, most)
    four, pair = np.array([-1, 1, -1, -1]), np.array([2, 0, 2, 0])
    sees = lambda b: X[:, 0] * b[2] + X[:, 1] * b[3] - X[:, 2] * b[0] - X[:, 3] * b[1]
    alone, both = X[sees(four) == 0], X[(sees(four) == 0) & (sees(pair) == 0)]
    kinds = {(q1 + q2, m1 - q1) for q1, q2, m1, m2 in alone.tolist()}       # two whole numbers that adding a foursome leaves as they are
    ends = both[:, 0] + both[:, 1]                              # so many ends, of either wire
    wires = np.stack([both[:, 0], both[:, 1], both[:, 0], -both[:, 1]], 1)
    return {"ends of a sort in each wire up to": most, "foursomes alone: kinds that adding foursomes does not make alike": len(kinds), "with pairs as well: loose things": len(both),
            "each is a number of ends in wire 1 and in wire 2 and nothing else": bool((both == wires).all()),
            "it excludes its like just if the number of ends is odd": bool(((both[:, 0] * both[:, 2] + both[:, 1] * both[:, 3]) % 2 == ends % 2).all())}


if __name__ == "__main__":
    data = {"films": {"one wire": films(1, 2, 12), "two wires": films(2, 2, 4), "three wires": films(3, 1, 2)}, "bundles": [bundles(m) for m in (1, 2, 3, 4, 5)], "what is loose": loose(5)}
    # every way to write the same loose end counts the same: add the foursome any number of times
    data["the foursome added -9 to 9 times: the end still excludes"] = all(((1 - n) ** 2 - n * n) % 2 == 1 for n in range(-9, 10))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "count.json").write_text(json.dumps(data, indent=1) + "\n")
    for k, v in data["films"].items():
        print(k, v)
    for b in data["bundles"]:
        print(b)
    print(data["what is loose"])
    print(data["the foursome added -9 to 9 times: the end still excludes"])
