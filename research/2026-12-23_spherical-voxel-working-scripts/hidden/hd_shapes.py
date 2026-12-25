"""Added after the lines were worked: does the lock's edge hang on how a pointer hands over to the next patch? Q957 and Q958 again.

SHARP is the number in the weights exp(-SHARP |r - R|^2 / s^2); the lines used 2. A larger number means patches of one direction with thin walls. With
`plain` the sum of the pointers is not brought to length one, so that the grip is weaker between patches. The pulls are left out then, since what a
weaker grip costs by itself is not worked here.
For each: the lowest level of a leftover half against KD/v (as hd_free.py), the pulls (as hd_pull.py shape), the pull over the lock's edge, and the band
if the opposite pull copies the filled levels' own pull in all three shells, (1 - 1 / r) to (1 + 1 / r').

hd_shapes.py SHARP [plain]          Writes out/shapes_SHARP[_plain].json."""
import json, math, os, sys, time

import numpy as np
import scipy.fft as sf

import hd_free, hd_pull
from hd_free import Waves, draw, patches

HERE = os.path.dirname(os.path.abspath(__file__))
SHARP, PLAIN = float(sys.argv[1]), "plain" in sys.argv


def spread(N, a):
    s2, x = 3 * a * a / 4, np.arange(N)
    g = sum(np.exp(-SHARP * (x + N * i) ** 2 / s2) for i in range(-2, 3))
    return sf.rfftn(g[:, None, None] * g[None, :, None] * g[None, None])


hd_free.spread = spread


def pattern(N, a, P, offset=False):
    f, size = hd_free.pattern(N, a, P, offset)
    if PLAIN:                                                # by the sum of the weights, so that like pointers give length one
        at, _ = patches(N, a)
        one = np.zeros((N, N, N)); one[tuple(at.T)] = 1
        f = [x * size / sf.irfftn(sf.rfftn(one) * spread(N, a), s=(N,) * 3) for x in f]
    return f, size


hd_pull.pattern = pattern

if __name__ == "__main__":
    start, out = time.time(), {"sharp": SHARP, "plain": PLAIN, "lowest level over D": {}}
    for N, a in ((16, 4), (24, 6), (24, 8), (24, 12)):
        low = []
        for d in range(2):
            rng = np.random.default_rng(1000 * a + d)
            f, _ = pattern(N, a, draw(len(patches(N, a)[0]), rng))
            low.append(Waves(N, 1., f).lowest(rng)[0])
        out["lowest level over D"][a / 2 ** (1 / 3)] = low
        print(SHARP, PLAIN, a / 2 ** (1 / 3), low, round(time.time() - start), flush=True)
    if not PLAIN:
        out["shape"] = hd_pull.shape(48 if SHARP > 2 else 24, 16 if SHARP > 2 else 8, 60 if SHARP > 2 else 160)
    json.dump(out, open(os.path.join(HERE, "out", f"shapes_{sys.argv[1]}{'_plain' if PLAIN else ''}.json"), "w"), indent=1)
