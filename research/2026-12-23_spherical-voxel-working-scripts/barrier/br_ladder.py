"""Is the thickness of the barrier a whole number of stages for each kind? Line Q942.

The nine isolations are the logarithms of 174 GeV over the weight at the voxel's level, from br_mix.py. If every kind had a whole number of stages of
one loss s, cos 2 pi (L - o) / s would be one for all nine, with one offset o for all or none. The mean of the cosines, the best over s from 0.19 to 1.4
nepers, is held against sets drawn by chance: nature's own nine each moved evenly by up to one neper either way, and nine drawn evenly from 0 to 13.
Added after: the same without the up quark, whose weight is known worst; and what the test can find, by sets that do have a common stage, blurred by the
errors of the nine weights.                                                                                              Writes out/ladder.json."""
import json, math, os

import numpy as np

from br_mix import NAMES, nature

HERE = os.path.dirname(os.path.abspath(__file__))
L = -nature()[1][:9]
ERROR = np.array([.024, .018, .009, .013, .013, .008, .0001, .0001, .0002])      # of the weights at that level, same table
LOW, HIGH, DRAWS = .19, 1.4, 20000
w = np.arange(1 / HIGH, 1 / LOW, .004)                       # stages for each neper; over 13 nepers the phase moves by a twentieth of a turn


def best(x, offset):
    """For each set the best mean cosine over s, and that s."""
    p = 2 * np.pi * x[..., None] * w
    c, s = np.cos(p).mean(-2), np.sin(p).mean(-2)
    q = np.hypot(c, s) if offset else c
    i = q.argmax(-1)
    return np.take_along_axis(q, i[..., None], -1)[..., 0], 1 / w[i]


rng, out = np.random.default_rng(942), {"isolations in nepers": dict(zip(NAMES, L.tolist()))}
for name, x in (("all nine", L), ("without the up quark", L[1:])):
    sets = {"nature's, moved by up to one": lambda n: x + rng.uniform(-1, 1, (n, len(x))), "even from 0 to 13": lambda n: rng.uniform(0, 13, (n, len(x)))}
    for offset in (True, False):
        q, s = best(x[None], offset)
        row = {"best mean cosine": float(q[0]), "at a stage of": float(s[0])}
        for k, f in sets.items():
            row["share of chance sets that do as well: " + k] = float(np.mean(np.concatenate([best(f(1000), offset)[0] for _ in range(DRAWS // 1000)]) >= q[0]))
        out[f"{name}, {'one offset for all' if offset else 'no offset'}"] = row
        print(name, offset, row)
found = {}
for stage in (.25, .35, .5, .72, 1., 1.3):                    # sets with a common stage, blurred: how often would p be under a twentieth?
    y = np.rint(L / stage + rng.uniform(-1, 1, (1000, 9))) * stage + ERROR * rng.normal(size=(1000, 9)) + rng.uniform(0, stage, (1000, 1))
    bar = np.quantile(np.concatenate([best(L + rng.uniform(-1, 1, (1000, 9)), True)[0] for _ in range(5)]), .95)
    found[stage] = float(np.mean(best(y, True)[0] >= bar))
out["sets with a common stage that the test would find, by stage"] = found
print(found)
json.dump(out, open(os.path.join(HERE, "out", "ladder.json"), "w"), indent=1)
