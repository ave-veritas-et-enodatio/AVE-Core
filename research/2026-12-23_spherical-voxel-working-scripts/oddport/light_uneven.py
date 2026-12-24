"""Fixed line Q120: every odd port one way, the electron's speed made even (steered hop 3/4): how the filled sea answers a steady electric push along the odd port and across it, and a magnetic field the same two ways, and what that does to light. Usage: light_uneven.py <out json> <distance from balance> <points a side> [steered hop]
Light's number sits on the contacts; a steered hop feels the two contacts it goes through. Second-order static sums of the filled sea, per volume; nothing is stepped in time. The points crowd round the meeting place by a smooth change of variable."""
import sys, json, itertools, numpy as np
from odd_net import *
R, N = float(sys.argv[2]), int(sys.argv[3]); s = float(sys.argv[4]) if len(sys.argv) > 4 else .75; net = Net([[0, 2, 2], [2, 0, 2], [2, 2, 0]], lambda a: 0); n = 2 * net.n; occ = n // 2; ax = np.ones(3) / RT3; ac = np.array([1, -1, 0]) / 2 ** .5; ac2 = np.cross(ax, ac); p = 3 + R; v = 4.0
K = min((np.array(f) @ net.G for f in itertools.product((0, .5, -.5), repeat=3)), key=lambda k: abs(sum(np.exp(1j * D4[i] / RT3 @ k) * (3 if i == 0 else 1) for i in range(4)))); STR = 1 - min(.6, max(.03, .35 * R)); u = (np.arange(N) + .5) / N; g1 = u - STR / (2 * np.pi) * np.sin(2 * np.pi * u); w1 = 1 - STR * np.cos(2 * np.pi * u); P3 = np.array(list(itertools.product(range(N), repeat=3))); ks = K + g1[P3] @ net.G; wt = w1[P3].prod(1) / N ** 3 / net.vol; arr = net.arrays(p, s)
E = []                                                                            # one entry for each nonzero part of each hop, with its path
for (i, j, st, m, path), a in net.hops(p, s):
    for x in range(2):
        for y in range(2):
            if m[x, y] != 0: E.append((2 * i + x, 2 * j + y, st, a * m[x, y], path))
Ro, Co = np.array([e[0] for e in E]), np.array([e[1] for e in E]); St, Am = np.array([e[2] for e in E]), np.array([e[3] for e in E])
def parts(way, q, idx, W0, U0):
    """Answer to a contact number that runs as cos(q x), pointing along way: the direct part and the second-order part."""
    Ph = np.array([sum((c @ way) * np.exp(1j * (q @ mid)) for c, mid in e[4]) for e in E]); k = ks[idx]; ph = np.exp(1j * k @ St.T) * Am; O = U0[:, :, :occ]; val = np.einsum("kan,kan->ka", O[:, Ro].conj(), O[:, Co]); d = -(ph * val * abs(Ph) ** 2).sum(1).real; V = np.zeros((len(k), n, n), complex); np.add.at(V, (slice(None), Ro, Co), 1j * ph * Ph); W1, U1 = np.linalg.eigh(matrix(arr, k + q, n)) if np.any(q) else (W0, U0); m = np.einsum("kam,kab,kbn->kmn", U1[:, :, occ:].conj(), V, O); gap = W1[:, occ:][:, :, None] - W0[:, :occ][:, None, :]; return d - 2 * (abs(m) ** 2 / gap).sum((1, 2)), 2 * (abs(m) ** 2 / gap ** 3).sum((1, 2))
h = .25 * R / v; jobs = {"push along": (ax, 0 * ax), "push across": (ac, 0 * ax)}
for q in (h, h / 2): jobs.update({f"field along {q}": (ac2, q * ac), f"field across {q}": (ac, q * ax), f"field across, second way {q}": (ax, q * ac)})
tot = {k: np.zeros(2) for k in jobs}
for a in range(0, len(ks), 4000):
    idx = slice(a, a + 4000); W0, U0 = np.linalg.eigh(matrix(arr, ks[idx], n))
    for nm, (way, q) in jobs.items(): x, y = parts(way, q, idx, W0, U0); tot[nm] += [x @ wt[idx], y @ wt[idx]]
el = [tot["push along"][1], tot["push across"][1]]; zero = [tot["push along"][0], tot["push across"][0]]; rich = lambda nm, z: (lambda a, b: (4 * b - a) / 3)((tot[f"{nm} {h}"][0] - z) / h ** 2, (tot[f"{nm} {h / 2}"][0] - z) / (h / 2) ** 2); mg = [rich("field along", zero[1]), rich("field across", zero[1]), rich("field across, second way", zero[0])]; al = 1 / 137.035999; f = 4 * np.pi * al * v
out = dict(distance_from_balance=R, points_a_side=N, steered=s, free_light_check=zero, electric_along=el[0], electric_across=el[1], magnetic_along=mg[0], magnetic_across=mg[1], magnetic_across_second_way=mg[2], share_added_to_light_electric=[f * x for x in el], share_added_to_light_magnetic=[f * x / v ** 2 for x in mg[:2]])
b = f * (el[0] - el[1] - (mg[1] - mg[0]) / v ** 2); out["two_polarizations_across_the_axis_speeds_apart"] = b / 2; out["along_the_axis_less_across_mean"] = f / 2 * ((el[1] - mg[1] / v ** 2) - .5 * (el[0] - mg[1] / v ** 2 + el[1] - mg[0] / v ** 2)); json.dump(out, open(sys.argv[1], "w"), indent=1); print(json.dumps(out))
