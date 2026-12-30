"""No pairs with both charges in one voxel, p2 = p4 = 1/3, the charge steps by itself as a bare one may (u = .0446): does any wave outrun light, and is there a second light state?"""
from neighbors import *
r, u = .7512, .0446; P = 3 * r + 3 * u; p = dict(p2=1 / 3, p4=1 / 3); rng = np.random.default_rng(3)
G = [2 * np.pi * np.array(g, float) for g in itertools.product((-1, 0, 1), repeat=3)]
worst = 0; ratio = 9; ph = 0
for k in rng.uniform(-np.pi, np.pi, (600, 3)):
    U, s_, Vh = np.linalg.svd(q(k, P, r, u, **p)); m = len(s_) - 1; e = s_[m]
    sl = []
    for c in range(3):
        d = np.zeros(3); d[c] = 1e-4; dq = (q(k + d, P, r, u, **p) - q(k - d, P, r, u, **p)) / 2e-4
        sl.append(U[:, m - 1:].conj().T @ dq @ Vh[m - 1:].conj().T)
    # doublet: greatest slope over directions, by sampling
    g = max(abs(np.linalg.eigvalsh(sum(n[c] * (sl[c] + sl[c].conj().T) / 2 for c in range(3)))).max() for n in (lambda x: x / np.linalg.norm(x, axis=1)[:, None])(rng.normal(size=(40, 3))))
    worst = max(worst, g / light); near = min(np.linalg.norm(k - x) for x in G); ratio = min(ratio, e / light / near); ph = max(ph, e / light / near)
print("p2 = p4 = 1/3, u = .0446: 600 waves: lowest level over light's line from %.3f to %.3f, steepest slope of the lowest pair %.3f of light" % (ratio, ph, worst))
