"""Skew and split at (ks)^2 in the one-shape order with lopsided parts. Averaged over directions that the cube's turns make
alike (3 axes, 6 face diagonals, 4 body diagonals), so that the border error of the small box drops out to first order."""
import sys, json, time; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from chair_light import *
def table(b, u, e1, q):
    """2x2 table in a named frame (e1 across u)"""
    u = u / np.linalg.norm(u); k = u * q; w, V = b.low(k); e2 = np.cross(u, e1)
    Dm = np.einsum('l,lp,li->ip', b.C * np.exp(-1j * b.mid @ k), V[:, :2], b.net.vec) / b.vol
    U, _, Vh = np.linalg.svd(np.array([e1 @ Dm, e2 @ Dm])); Q = U @ Vh; return (Q @ np.diag(w[:2]) @ Q.conj().T) / q**2
if __name__ == '__main__':
    seed, m = int(sys.argv[1]), int(sys.argv[2]); r = np.random.default_rng(seed); cap = 2.0**r.uniform(-1, 1, (7, 6)); coil = 2.0**r.uniform(-1, 1, (7, 12))
    if seed == 0: cap[:] = 1; coil[:] = 1
    a, p, _ = labels(m, seed_cell=int(r.integers(7)), seed_turn=int(r.integers(24))); b = build(a, p, cap, coil, 'x'); b.pace2(); e = np.eye(3)
    ax = [(e[i], e[(i + 1) % 3]) for i in range(3)]; fd = [(e[i] + s * e[j], e[3 - i - j]) for i, j in ((0, 1), (1, 2), (0, 2)) for s in (1, -1)]
    bd = [(np.array([1, x, y]), np.array([0, 1, -x * y]) / 2**.5) for x in (1, -1) for y in (1, -1)]; res = {}
    qs = (0.05, 0.25)
    for nm, D in (('axis', ax), ('face diagonal', fd), ('body diagonal', bd)):
        T = [np.mean([table(b, np.array(u, float), e1, q) for u, e1 in D], 0) for q in qs]; m0 = (T[0][0, 0] + T[0][1, 1]).real / 2
        d = (T[0] - T[1]) / (qs[1]**2 - qs[0]**2) / m0; res[nm] = (float((d[0, 0] + d[1, 1]).real / 2), float((d[0, 0] - d[1, 1]).real))
    print(json.dumps(dict(seed=seed, m=m, lag={k: round(v[0], 5) for k, v in res.items()}, split={k: round(v[1], 5) for k, v in res.items()}, skew=round(res['axis'][0] - res['body diagonal'][0], 5))), flush=True)
