"""Foams without order: Voronoi cells of random points in a periodic box, two rounds of moving each point to the middle of its corners."""
from sea import *
from scipy.spatial import Voronoi
from scipy.optimize import minimize_scalar
def foam(n, seed, rounds=2):
    rng = np.random.default_rng(seed); Lb = n ** (1 / 3); P = rng.random((n, 3)) * Lb; sh = np.array(sorted(itertools.product((-1, 0, 1), repeat=3), key=lambda x: np.abs(x).sum()))
    for k in range(rounds + 1):
        X = (P[None] + sh[:, None] * Lb).reshape(-1, 3); vo = Voronoi(X)
        if k < rounds:
            P = np.mod(np.array([vo.vertices[vo.regions[vo.point_region[i]]].mean(0) for i in range(n)]), Lb)
    walls, nv, area, shift, look = [], [], [], [], {}
    for (a, b), rv in zip(vo.ridge_points, vo.ridge_vertices):
        if min(a, b) >= n or -1 in rv: continue
        i, j = (a, b) if a < n else (b, a); c = sh[j // n]; jj = j % n
        if (jj, i, tuple(-c)) in look or (i, jj, tuple(c)) in look: continue
        v = vo.vertices[rv]; mid = v.mean(0); ar = sum(np.linalg.norm(np.cross(v[k] - mid, v[k - 1] - mid)) / 2 for k in range(len(v)))
        look[i, jj, tuple(c)] = len(walls); walls.append((i, jj)); d = X[j] - X[i]; nv.append(d / np.linalg.norm(d)); area.append(ar); shift.append(c)
    def wall(a, b):
        ca, cb = sh[a // n], sh[b // n]; i, j = a % n, b % n
        return look.get((i, j, tuple(cb - ca)), look.get((j, i, tuple(ca - cb))))
    # seams: an edge (two vertices) shared by three walls
    edge = {}
    for (a, b), rv in zip(vo.ridge_points, vo.ridge_vertices):
        if -1 in rv or min(a % (n * 27), b) < 0: continue
        for x, y in zip(rv, rv[1:] + rv[:1]): edge.setdefault((min(x, y), max(x, y)), []).append((a, b))
    seams = set()
    for e, w in edge.items():
        if len(w) == 3 and any(min(p) < n for p in w):
            ids = [wall(*p) for p in w]
            if None not in ids: seams.add(tuple(sorted(ids)))
    seams = [x for x in seams if len(set(x)) == 3]
    return Net(n, walls, nv, np.array(area) / np.mean(area), seams, shift)
def price(net, r):
    one = np.ones(len(net.t)); f = lambda E: np.linalg.svd(net.q(one, r, E), compute_uv=False)[-1]
    top = r * 2 * net.t.sum() / net.n; Es = np.linspace(.85 * top, 1.1 * top, 60); v = [f(E) for E in Es]; k = int(np.argmin(v))
    o = minimize_scalar(f, bounds=(Es[max(k - 1, 0)], Es[min(k + 1, 59)]), method="bounded", options=dict(xatol=1e-6)); return o.x, o.fun
if __name__ == "__main__":
    for s in range(3):
        n = foam(64, s); print(n.n, len(n.t) / n.n, len(n.seams) / n.n, "walls and seams a voxel (Euler: seams = 6 walls/... = %.2f)" % (3 * (len(n.t) / n.n) - 0 - (len(n.t) / n.n - 1) * 1 - 0), "price", price(n, .849))
