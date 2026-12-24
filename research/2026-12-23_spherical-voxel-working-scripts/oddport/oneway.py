"""Fixed lines Q116 to Q119: every odd port pointing the same way. Usage: oneway.py <out json>"""
import sys, json, itertools, numpy as np
from scipy.optimize import minimize
from odd_net import *
r = {}; net = Net([[0, 2, 2], [2, 0, 2], [2, 2, 0]], lambda a: 0); n = 2 * net.n; ax = np.ones(3) / RT3; ac = np.array([1, -1, 0]) / 2 ** .5; ac2 = np.cross(ax, ac)
K = min((np.array(f) @ net.G for f in itertools.product((0, .5, -.5), repeat=3)), key=lambda k: abs(sum(np.exp(1j * D4[i] / RT3 @ k) * (3 if i == 0 else 1) for i in range(4)))); r["meeting_place"] = (K / np.linalg.norm(K)).tolist(); fr = (np.array(list(itertools.product(range(24), repeat=3))) + .5) / 24 @ net.G
lev = lambda arr, k: np.linalg.eigvalsh(matrix(arr, k, n)[0]); same = lambda a, b: (lambda g: float(np.linalg.norm((g - np.rint(g)) @ net.G)))(np.linalg.solve(net.G.T, a - b))
r["count"] = {}
for s in (.1, .3, 1.):
    arr = net.arrays(3., s); w = np.linalg.eigvalsh(matrix(arr, fr, n)); st = np.argsort(w[:, 2])[:40].tolist() + np.random.default_rng(3).choice(len(w), 40, replace=False).tolist(); ends = []
    for i in st: m = minimize(lambda k: lev(arr, k)[2], fr[i], method="Nelder-Mead", options=dict(xatol=1e-8, fatol=1e-12, maxiter=900)); ends.append((m.fun, same(m.x, K)))
    zero = [d for f, d in ends if f < 1e-6]; r["count"][str(s)] = dict(levels_at_the_place=lev(arr, K).tolist(), ends_at_nought=len(zero), farthest_of_them_from_the_place=max(zero), other_resting_places=sorted({round(f, 3) for f, d in ends if f >= 1e-6})[:4], mirror_up_down=float(abs(w + w[:, ::-1]).max()))
sp = lambda s, u: abs(np.linalg.eigvalsh(sum(u[i] * slopes(net.arrays(3., s), K, n)[1][i] for i in range(3)))).max(); r["speed_along"] = [float(sp(s, ax)) for s in (.1, .3, 1.)]; r["speed_across"] = [[float(sp(s, u)) for u in (ac, ac2)] for s in (.1, .3, 1.)]; s0 = r["speed_along"][0] / (r["speed_across"][2][0]); r["steered_hop_for_one_speed"] = float(s0)
r["off_balance"] = {}
for s in (s0, .3):
    for R in (.2, .1, .05, -.1):
        arr = net.arrays(3 + R, s); c = {}
        for nm, sel, sg in (("electron", [2, 3], 1), ("positron", [0, 1], -1)):
            e, D, sl = second(arr, K, n, sel); T = lambda a, b: np.einsum("i,j,ijxy->xy", a, b, D); al, cr = [sg * np.linalg.eigvalsh((T(u, u) + T(u, u).conj().T) / 2).mean() for u in (ax, ac)]; mg = lambda a, b: np.linalg.eigvalsh(1j * (T(a, b) - T(b, a)) / 2)
            v1, v2 = sp(s, ax), sp(s, ac); half = (e[2] - e[1]) / 2; c[nm] = dict(rest_energy=float(half), tie_along=float(2 * al * half / v1 ** 2), tie_across=float(2 * cr * half / v2 ** 2), pair_apart=float(e[sel[1]] - e[sel[0]]), half_g_field_along=float(max(mg(ac, ac2)) / cr), half_g_field_across=float(max(mg(ac2, ax)) / (al * cr) ** .5), slope_left=float(max(abs(x).max() for x in sl)))
        r["off_balance"][f"steered {s:.4f}, odd port {3 + R}"] = c
json.dump(r, open(sys.argv[1], "w"), indent=1); print(json.dumps(r, indent=0)[:7000])
