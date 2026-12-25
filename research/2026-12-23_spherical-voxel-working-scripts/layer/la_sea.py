"""What the strands' own sea says about the state between voxel and gap. Line Q585.

An endless stack of sheets with one store M all through, on the endless four-port net: the sheets of section 9AM (`coat` of ../coat/coat_tests.py)
with a port step of 0.1 and a through step of 0.5, and a phase t from sheet to sheet. Half full means that every level below nought is taken.
Two voxels in a repeat, so the energy for each voxel and sheet is half the sum of the four lowest levels. In hops.

sea <grid>    the energy at stores from 2.6 to 5.4, on a grid of so many points a side in the net's three directions and in depth.
one <grid>    the same for a single sheet with nothing next to it.
Writes <task>_<grid>.json into out/."""
import itertools, json, os, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "coat"), os.path.join(HERE, "..", "partner")]
from coat_tests import G, HAND, TZ, hops, matrix             # noqa: E402

C, W = .1, .5


def energy(M, n, c=C, w=W):
    u = (np.arange(n) + .5) / n - .5
    ks = np.array(list(itertools.product(u, repeat=3))) @ G
    hp = matrix(hops(1.), 0, ks)
    out = 0
    for t in (2 * np.pi * u if w or c else [0.]):
        T = (c * hp + w * TZ @ HAND) * np.exp(1j * t)
        e = np.linalg.eigvalsh(M * TZ + hp + T + np.conj(np.swapaxes(T, -1, -2)))
        out += e[:, :4].sum(1).mean() / (n if w or c else 1) / 2
    return float(out)


def table(n, c, w):
    M = [2.6, 2.9, 3.2, 3.6, 4., 4.4, 4.8, 5.1, 5.4]
    e = dict(zip(M, (energy(m, n, c, w) for m in M)))
    chord = lambda m: e[2.6] + (m - 2.6) / 2.8 * (e[5.4] - e[2.6])
    return {"energy by store": {str(m): v for m, v in e.items()}, "above the straight line from 2.6 to 5.4": {str(m): v - chord(m) for m, v in e.items()}, "at 4 above the average of 2.6 and 5.4": e[4.] - (e[2.6] + e[5.4]) / 2, "voxel less gap": e[5.4] - e[2.6]}


def sea(n):
    return table(n, C, W)


def one(n):
    return table(n, 0, 0)


if __name__ == "__main__":
    r = globals()[sys.argv[1]](int(sys.argv[2]))
    json.dump(r, open(os.path.join(HERE, "out", "_".join(sys.argv[1:]) + ".json"), "w"), indent=1)
    print(sys.argv[1:], json.dumps(r))
