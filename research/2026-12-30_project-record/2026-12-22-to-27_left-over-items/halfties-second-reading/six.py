import sys, time
import numpy as np
from mk import Piece
name, make, draws = sys.argv[1], sys.argv[2], int(sys.argv[3]); steps = [float(z) for z in sys.argv[4].split(",")]
t0 = time.time()
p = Piece(name, make).build(2)
nS, nW = len(p.seams), len(p.walls)
print(name, make, "states", p.size, "entries", len(p.D), "built in %.0f s" % (time.time() - t0), flush=True)
rng = np.random.default_rng(int(sys.argv[5]) if len(sys.argv) > 5 else 6)
cnt = lambda e: int(np.sum(e < e[0] + 1e-6 * max(1, abs(e[0]))))
for s in steps:
    for n in range(draws):
        g = rng.uniform(.5, 1.5, nS); t = s * rng.uniform(.5, 1.5, nW)
        a = p.levels(g, t); b = p.levels(g, t, True); c = p.levels(g, -t, True)
        x = min((b, c), key=lambda e: e[0])
        print("steps %5.2f: lowest %.4f holds %d, next %.4f; extra minus %.4f holds %d (same sign %.4f holds %d, other %.4f holds %d), lift %.2f in 100   %.0f s" % (
            s, a[0], cnt(a), a[cnt(a)], x[0], cnt(x), b[0], cnt(b), c[0], cnt(c), 100 * (x[0] - a[0]) / abs(a[0]), time.time() - t0), flush=True)
