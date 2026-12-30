"""How fast does the order's hand fade when the links feel the keys less? Strengths = outline part (kept in full) times
(what the keys add)^f. The same three draws and the same boxes as in counter.py, case A."""
import sys, json, numpy as np; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from counter import *
seed, m = int(sys.argv[1]), int(sys.argv[2]); U = dirs(6, 7)
c0, l0 = outline_strengths(np.random.default_rng(seed)); r = np.random.default_rng(seed); c1, l1 = 2.0**r.uniform(-1, 1, (7, 6)), 2.0**r.uniform(-1, 1, (7, 12)); box = {g: labels(m, seed_cell=0, seed_turn=g)[:2] for g in range(0, 24, 4)}
for f in (1, .5, .25, .125):
    c, l = c0 * (c1 / c0)**f, l0 * (l1 / l0)**f; H = []
    for g, (a, p) in box.items(): b = build(a, p, c, l, 'x'); b.pace2(); x = tensor(b, U=U[:3]); H += list(x[:, 3] / (x[:, 0] + x[:, 1]))
    print(json.dumps(dict(seed=seed, m=m, keys=f, hand=float(np.mean(H)), error=float(np.std(H) / len(H)**.5))), flush=True)
