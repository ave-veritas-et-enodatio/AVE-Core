"""Has each sort of row only the light halves it should have? Added after the lines were fixed; section 9DL had found that plain steps soon bring others.

One side of a row, both ends open, over the whole zone of wave numbers on the four-port net. At rest there are four levels at nought: the half at the
outer end and its twin at the inner one, two spins each. For every other wave number the least level is held against the electron's top speed times the
wave number, folded back to the nearest point at which the net repeats. A second light wave would show as a level near nought away from there.
And both sides joined by a crossing of one hop at the inner ends: the levels at rest, where one light electron with two spins should be left.
Writes out/zone.json."""
import itertools, json, math, os
from multiprocessing import Pool

import numpy as np

from br_loads import inside
from oh_load import B, at, parts

HERE = os.path.dirname(os.path.abspath(__file__))
ROWS = {"wound": (2.05, 1.232, 16), "plain": (2.447, 1.236, 14), "ports": (2.556, 1.52, 14)}
M = 16


def fold(k):
    return min(np.linalg.norm(k - np.array(n) @ B) for n in itertools.product((-1, 0, 1), repeat=3))


def least(job):
    more, z, x = job
    r, tied, N = ROWS[more]
    T = parts(N, gap=False, **{k: y for k, y in inside(1., r, tied, more).items() if k != "j"})
    T[1:] *= z
    k = np.array(x) / M @ B
    return fold(k), float(np.sort(abs(np.linalg.eigvalsh(at(T, k))))[0])


if __name__ == "__main__":
    out, ks = {}, [x for x in itertools.product(range(M), repeat=3) if x <= tuple((-np.array(x)) % M)]
    with Pool(4) as pool:
        for more, (r, tied, N) in ROWS.items():
            for z in (1., .854):
                T = parts(N, gap=False, **{k: y for k, y in inside(1., r, tied, more).items() if k != "j"})
                T[1:] *= z
                e = np.sort(abs(np.linalg.eigvalsh(T.sum(0))))
                far, low = np.array(pool.map(least, [(more, z, x) for x in ks], chunksize=16)).T
                speed, o = 4 * tied / 3 * (1 if more == "ports" else z), far > 1e-9
                i = np.argmin(low[o] / far[o])
                out[f"{more}, crossings {z:g}"] = {"levels at rest": e[:6].tolist(), "least level over top speed times wave number": float((low[o] / far[o]).min() / speed), "at the wave number": float(far[o][i]),
                                                   "least level beyond a wave number of one": float(low[far > 1].min()), "largest wave number": float(far.max())}
                if z == 1:
                    e = np.sort(abs(np.linalg.eigvalsh(parts(N, j=1., **{k: y for k, y in inside(1., r, tied, more).items() if k != "j"}).sum(0))))
                    out[f"{more}, crossings {z:g}"]["both sides joined, levels at rest"] = e[:8:2].tolist()
                print(more, z, out[f"{more}, crossings {z:g}"], flush=True)
    json.dump(out, open(os.path.join(HERE, "out", "zone.json"), "w"), indent=1)
