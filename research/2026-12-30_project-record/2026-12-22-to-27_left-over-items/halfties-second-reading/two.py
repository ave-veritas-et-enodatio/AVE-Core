import sys, time
import numpy as np
import scipy.sparse as sp
from mk import Piece


def total_spin(p, vec):
    return None


def run(name, make, draws, steps, rng, k=6):
    p = Piece(name, make).build(2)
    nS, nW = len(p.seams), len(p.walls)
    out = []
    for step in steps:
        for _ in range(draws):
            g = rng.uniform(.5, 1.5, nS); t = step * rng.uniform(.5, 1.5, nW)
            a = p.levels(g, t, k=k); b = p.levels(g, t, True, k=k); c = p.levels(g, -t, True, k=k); d = p.levels(g, -t, k=k)
            cnt = lambda e: int(np.sum(e < e[0] + 1e-6 * max(1, abs(e[0]))))
            x = min((b, c), key=lambda e: e[0])
            out.append((step, a[0], cnt(a), a[cnt(a)] - a[0], x[0], cnt(x), b[0], cnt(b), c[0], cnt(c), d[0], cnt(d)))
    return p, np.array(out)


if __name__ == "__main__":
    name = sys.argv[1]; draws = int(sys.argv[2]); makes = sys.argv[3] if len(sys.argv) > 3 else "ABC"
    steps = [float(z) for z in sys.argv[4].split(",")] if len(sys.argv) > 4 else [.3, 1., 3.]
    rng = np.random.default_rng(20261226)
    for make in makes:
        t0 = time.time()
        p, o = run(name, make, draws, steps, rng)
        lift = (o[:, 4] - o[:, 1]) / np.abs(o[:, 1])
        for s in steps:
            q = o[:, 0] == s
            print("%s voxels, make %s, steps %4.1f: states %d, lowest level holds %s, gap over it %.3f to %.3f; extra minus lifts by %.1f to %.1f in 100, its lowest level holds %s (same sign of steps only: %s); steps of the other sign, no extra minus: lowest holds %s, level %.3f to %.3f against %.3f to %.3f" % (
                name, make, s, p.size, sorted(set(o[q, 2].astype(int))), o[q, 3].min(), o[q, 3].max(), 100 * lift[q].min(), 100 * lift[q].max(), {int(z): int((o[q, 5] == z).sum()) for z in sorted(set(o[q, 5]))},
                {int(z): int((o[q, 7] == z).sum()) for z in sorted(set(o[q, 7]))}, {int(z): int((o[q, 11] == z).sum()) for z in sorted(set(o[q, 11]))}, o[q, 10].min(), o[q, 10].max(), o[q, 1].min(), o[q, 1].max()), flush=True)
        print("  below 5 in 100: %d of %d, least %.2f   (%.0f s)" % ((lift < .05).sum(), len(lift), 100 * lift.min(), time.time() - t0), flush=True)
