"""Fixed line Q129: how the filled sea of the balanced four-port medium answers light. Usage: light_even.py <out json> <leftover> <points a side> <steered swap> electric|both|hand
Light's number sits on the contacts; every hop goes through one. Second-order static sums, per volume; nothing is stepped in time."""
import sys, json, numpy as np
from store_net import *
R, N, s, what = float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), sys.argv[5]; c = 4 * s / 3; h = hops(s); Ro, Co, St, Am = h; ks, wt = crowded(N, 1 - min(.6, max(.02, .35 * R / c))); al = 1 / 137.035999; M = 4 + R; f = 4 * np.pi * al * c / VOL
def bend(way, q, k, W0, U0):
    """The sea's second-order answer to a contact number running as exp(iqx) along way (which may be complex), one time order: direct part less crossing part."""
    Ph = (St @ way) * np.exp(1j * St @ q / 2); ph = np.exp(1j * k @ St.T) * Am; O = U0[:, :, :4]; d = -(ph * np.einsum("kan,kan->ka", O[:, Ro].conj(), O[:, Co]) * abs(Ph) ** 2).sum(1).real; V = np.zeros((len(k), 8, 8), complex); np.add.at(V, (slice(None), Ro, Co), 1j * ph * Ph); W1, U1 = np.linalg.eigh(matrix(h, M, k + q)) if np.any(q) else (W0, U0); m = np.einsum("kam,kab,kbn->kmn", U1[:, :, 4:].conj(), V, O); return d - 2 * (abs(m) ** 2 / (W1[:, 4:, None] - W0[:, None, :4])).sum((1, 2))
x, y, z = np.eye(3); p1 = np.ones(3) / RT3; a1 = np.array([1, -1, 0]) / 2 ** .5; b1 = np.array([1, 1, 0]) / 2 ** .5; q0 = .25 * R / c; PI = np.zeros((3, 3), complex); K0 = np.zeros(3)
cases = {"q cube axis, push cube axis": (x, y), "q cube axis, push diagonal": (x, np.array([0, 1, 1]) / 2 ** .5), "q port, push diagonal": (p1, a1), "q port, push other": (p1, np.cross(p1, a1)), "q diagonal, push cube axis": (b1, z), "q diagonal, push diagonal": (b1, a1)}; mg = {(n, t): 0. for n in cases for t in (1, 2)}; hd = np.zeros(3)
for a in range(0, len(ks), 6000):
    i = slice(a, a + 6000); k = ks[i]; W0, U0 = np.linalg.eigh(matrix(h, M, k)); O = U0[:, :, :4]; ph = np.exp(1j * k @ St.T) * Am; m = []
    for j in range(3): V = np.zeros((len(k), 8, 8), complex); np.add.at(V, (slice(None), Ro, Co), 1j * ph * St[:, j]); m.append(np.einsum("kam,kab,kbn->kmn", U0[:, :, 4:].conj(), V, O))
    m = np.array(m); g3 = 1 / (W0[:, 4:, None] - W0[:, None, :4]) ** 3; PI += 2 * np.einsum("k,ikmn,jkmn,kmn->ij", wt[i], m.conj(), m, g3)
    if what == "both":
        for d in range(3): K0[d] += bend(np.eye(3)[d], 0 * x, k, W0, U0) @ wt[i]
        for n, (qd, way) in cases.items():
            for t in (1, 2): mg[n, t] += bend(way, qd * q0 / t, k, W0, U0) @ wt[i]
    if what == "hand":
        for j, (qd, u, v) in enumerate(((x, y, z), (p1, a1, np.cross(p1, a1)), (b1, a1, z))): cp, cm = (u + 1j * v) / 2 ** .5, (u - 1j * v) / 2 ** .5; T = lambda w, q: bend(w, q, k, W0, U0) @ wt[i]; q = qd * q0; hd[j] += .5 * (T(cp, q) + T(cm, -q) - T(cm, q) - T(cp, -q))
e = np.linalg.eigvalsh(PI.real); r = dict(leftover=R, points_a_side=N, swap=s, electric=(f * e).tolist(), electric_uneven=float((e[2] - e[0]) / e.mean()))
if what == "both":
    z0 = K0.mean(); b = {n: float(f / c ** 2 * (4 * (mg[n, 2] - z0) / (q0 / 2) ** 2 - (mg[n, 1] - z0) / q0 ** 2) / 3) for n in cases}; v = np.array(list(b.values())); r.update(even_angle_does_nothing=K0.tolist(), magnetic=b, magnetic_uneven=float((v.max() - v.min()) / abs(v.mean())))
if what == "hand": r["hand"] = (f / c ** 2 * hd / q0).tolist()
json.dump(r, open(sys.argv[1], "w"), indent=1); print(json.dumps(r))
