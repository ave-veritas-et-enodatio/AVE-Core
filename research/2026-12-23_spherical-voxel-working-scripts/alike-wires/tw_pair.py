"""Q1833: the rule of flat media for a thing made of a part and its film image, in three dimensions.

Two different things a and b sit on two of seven points picked by chance. Each hops with strengths picked by chance, alike for
both, and sees the other as a pole of n whole turns. A film run backwards swaps the two. Are the levels equal two by two?
Usage: tw_pair.py. Writes out/pair.json."""
import json
import os
from pathlib import Path

import numpy as np

OUT = Path(os.environ.get("TW_OUT", Path(__file__).resolve().parent / "out"))
POINTS, SETS = 7, 10


def leaning(r):
    """The state of one half unit that leans along r."""
    x, y, z = r / np.linalg.norm(r)
    return np.array([1 + z, x + 1j * y]) / np.sqrt(2 * (1 + z))


def levels(n, rng, unlike=0.):
    x = rng.normal(size=(POINTS, 3))
    t = rng.normal(size=(POINTS, POINTS))
    t = (t + t.T) / 2
    u = rng.normal(size=(POINTS, POINTS))
    u = (u + u.T) / 2                                           # between the two, alike for both orders; levels at the points with it
    states = [(v, w) for v in range(POINTS) for w in range(POINTS) if v != w]
    at = {s: i for i, s in enumerate(states)}
    lean = {s: leaning(x[s[0]] - x[s[1]]) for s in states}
    H = np.diag([u[s] for s in states]).astype(complex)
    for (v, w), i in at.items():
        for p in range(POINTS):
            for to, strength in (((p, w), t[p, v]), ((v, p), t[p, w] * (1 + unlike))):
                if to in at and to != (v, w):
                    way = np.vdot(lean[to], lean[v, w])
                    H[at[to], i] += strength * (way / abs(way)) ** n
    assert np.abs(H - H.conj().T).max() < 1e-12
    e = np.linalg.eigvalsh(H)
    return e, states, H, lean


if __name__ == "__main__":
    data = {"points": POINTS, "sets": SETS, "levels": POINTS * (POINTS - 1), "turns": {}}
    for n in range(5):
        two, one, gone = [], [], []
        for k in range(SETS):
            e = levels(n, np.random.default_rng([7, k]))[0]
            two.append(float(np.abs(e[1::2] - e[::2]).max()))   # if equal two by two
            one.append(float(np.diff(e).min()))                 # the closest two of all
            f = levels(n, np.random.default_rng([7, k]), unlike=.01)[0]
            gone.append(float(np.median(f[1::2] - f[::2])))
        data["turns"][str(n)] = {"levels two by two apart by at most, over all sets": max(two), "the least that two neighboring levels are apart, over all sets": min(one),
                                 "sets where all come in equal pairs, to 1e-9": sum(x < 1e-9 for x in two), "sets where no two are equal, to 1e-9": sum(x > 1e-9 for x in one),
                                 "b hops one part in 100 stronger: pairs apart by, middle": float(np.median(gone))}
        print(n, data["turns"][str(n)])
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "pair.json").write_text(json.dumps(data, indent=1) + "\n")
