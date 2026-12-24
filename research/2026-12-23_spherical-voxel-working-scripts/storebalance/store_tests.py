"""Fixed lines Q125 to Q128, Q130 to Q132: four alike ports balanced against the voxel's own store.
Usage: store_tests.py zone|off|fast|hold|ground <out json>"""
import sys, json, itertools, numpy as np
from scipy.optimize import minimize
from store_net import *
part, out = sys.argv[1:3]; r = {}; rng = np.random.default_rng(3); SW = (.3, 1., 1.5, 3.)
if part == "zone":                                                               # Q125, Q128
    N = 24; f = np.array(list(itertools.product(range(N), repeat=3))) / N; back = lambda k: (lambda x: np.linalg.norm((x - np.round(x)) @ G))(np.linalg.solve(G.T, k))
    for s in SW:
        h = hops(s); low = lambda k: np.linalg.eigvalsh(matrix(h, 4., k)[0])[4]; W = np.linalg.eigvalsh(matrix(h, 4., f @ G)); T = W[:, 4].reshape(N, N, N); nb = np.min([np.roll(T, d, (0, 1, 2)) for d in itertools.product((-1, 0, 1), repeat=3) if any(d)], 0); mins = [i for i in np.flatnonzero(T.ravel() <= nb.ravel() + 1e-12)]
        starts = [f[i] @ G for i in mins[:60]] + [x @ G for x in rng.random((40, 3))]; ends = []
        for k0 in starts: m = minimize(low, k0, method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-12, maxiter=900)); ends.append((float(m.fun), float(back(m.x)), m.x))
        zero = [e for e in ends if e[0] < 1e-6]; other = [e for e in ends if e[0] >= 1e-6]; S = lambda k: np.exp(1j * E4 @ k).sum(); V = lambda k: np.exp(1j * E4 @ k) @ E4; err = 0
        for k in rng.normal(size=(200, 3)) * 3:                                  # the relation worked by head
            M = rng.uniform(.5, 7); w = np.linalg.eigvalsh(matrix(h, M, k)[0])[4:]; a = abs(S(k)) ** 2 - s * s * np.linalg.norm(V(k)) ** 2; rel = M ** 4 - 2 * a * M * M + abs(S(k) ** 2 - s * s * V(k) @ V(k)) ** 2; err = max(err, abs((w[0] * w[2]) ** 2 - rel) / (w[0] * w[2]) ** 2, abs(w[0] - w[1]))
        Lp = .5 * G[0]; r[str(s)] = dict(levels_at_the_middle=np.round(W[0], 12).tolist(), grid_least_places=len(mins), searches=len(starts), ends_at_nought=len(zero), farthest_of_them_from_the_middle=max(e[1] for e in zero), other_ends=sorted({round(e[0], 5) for e in other}), least_other_end=min([e[0] for e in other], default=None), up_and_down_alike=float(abs(W + W[:, ::-1]).max()), relation_error=float(err), least_level_beyond_half_a_unit_of_momentum=float(W[[back(x @ G) > .5 for x in f], 4].min()), face_place_level=float(low(Lp)), face_place_closes_at_M=float(2 * np.sqrt(1 - s * s)) if s < 1 else None)
        if s < 1: r[str(s)]["level_there_at_that_M"] = float(np.linalg.eigvalsh(matrix(h, 2 * np.sqrt(1 - s * s), Lp)[0])[4])
if part == "off":                                                                # Q126, Q127
    dirs = dict(port=E4[0], cube_axis=np.array([1, 0, 0]), face_diagonal=np.array([1, 1, 0]) / 2 ** .5); eps = np.zeros((3, 3, 3))
    for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)): eps[a, b, c], eps[b, a, c] = 1, -1
    for s in (1., 1.5, 3.):
        for R in (.2, .1, .05, -.1):
            h = hops(s); c = 4 * s / 3
            for who, sel, sg in (("electron", [4, 5], 1), ("positron", [2, 3], -1)):
                e, D = second(h, 4 + R, np.zeros(3), sel); inv = {n: 2 * sg * np.linalg.eigvalsh(np.einsum("i,ijab,j->ab", d, D, d)) for n, d in dirs.items()}; mag = 1j / 2 * np.einsum("ijk,ijab->kab", eps, D); half = {n: float(2 * np.abs(np.linalg.eigvalsh(np.tensordot(d, mag, 1))).max() / inv[n].mean()) for n, d in dirs.items()}; rest = float(abs(e[sel]).mean())
                r[f"swap {s}, leftover {R}, {who}"] = dict(rest_energy=rest, energy_over_inertia_speed_squared={n: (rest * v / c ** 2).tolist() for n, v in inv.items()}, by_head=1 + .75 * R / s ** 2, half_g=half, half_g_by_head=1 / (1 + .75 * R / s ** 2))
if part == "fast":                                                               # Q130
    ring = []                                                                     # light: the six-rings of the net, each leaving out one port
    for o in range(4):
        a, b, c = [i for i in range(4) if i != o]; x = np.zeros(3); row = []
        for j, (m, sg) in enumerate(((a, 1), (b, -1), (c, 1), (a, -1), (b, 1), (c, -1))): row.append((m, sg, x + sg * E4[m] / 2)); x = x + sg * E4[m]
        assert np.linalg.norm(x) < 1e-12; ring.append(row)
    def light(q):
        C = np.zeros((4, 4), complex)
        for o, row in enumerate(ring):
            for m, sg, mid in row: C[o, m] += sg * np.exp(1j * q @ (mid - E4[m] / 2))
        return np.sqrt(np.clip(np.linalg.eigvalsh(C.conj().T @ C), 0, None))[-4:]
    v0 = light(np.array([1e-4, 0, 0])); v0 = v0[v0 > 1e-7] / 1e-4; assert len(v0) == 2 and abs(v0[0] - v0[1]) < 1e-6; vl = v0.mean(); g = (1 + 5 ** .5) / 2; n_ = 200; th = np.arccos(1 - 2 * (np.arange(n_) + .5) / n_); ph = 2 * np.pi * np.arange(n_) / g; DR = [np.array([1., 0, 0]), np.array([1, 1, 0]) / 2 ** .5, np.ones(3) / RT3] + [np.array([np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t)]) for t, p in zip(th, ph)]
    def term(fun, d): a, b = [(np.asarray(fun(q * d)) / q - 1) / q ** 2 for q in (.05, .1)]; return (4 * a - b) / 3
    L = np.array([term(lambda q: np.sort([x for x in light(q) if x > 1e-6])[:2] / vl, d) for d in DR]); r["light_term"] = dict(cube_axis=L[0].tolist(), face_diagonal=L[1].tolist(), port=L[2].tolist(), least=float(L.min()), most=float(L.max())); r["light_speed_check"] = v0.tolist()
    for s in (.5, .75, 1., 1.5, 2., 3., 5.):
        h = hops(s); c = 4 * s / 3; El = np.array([term(lambda q: np.linalg.eigvalsh(matrix(h, 4., q)[0])[[4, 5]] / c, d) for d in DR]); lead = El.max(1) - L.min(1); lag = L.max(1) - El.min(1)
        r[str(s)] = dict(electron_term=dict(cube_axis=El[0].tolist(), face_diagonal=El[1].tolist(), port=El[2].tolist(), least=float(El.min()), most=float(El.max())), electron_ahead_of_light_by=[float(lead.min()), float(lead.max())], cube_axis_ahead_by=float(El[0].min() - L[0].max()), by_head=1 / (8 * s * s), light_ahead_somewhere_by=float(lag.max()))
if part == "hold":                                                               # Q131
    al = 1 / 137.035999; lam = 3.8615927e-13
    for s in (1., 1.5, 3.):
        h = hops(s); c = 4 * s / 3; row = {}
        for N in (24, 32):
            ks, w = crowded(N, .9); W, U = np.linalg.eigh(matrix(h, 4 + 1e-6, ks)); P = np.einsum("kan,kbn->kab", U[:, :, :4], U[:, :, :4].conj()); S = np.exp(1j * ks @ E4.T).sum(1); det = 16 - abs(S) ** 2; Ui = np.empty((len(ks), 2, 2), complex); Ui[:, 0, 0] = Ui[:, 1, 1] = 4 / det; Ui[:, 0, 1] = S / det; Ui[:, 1, 0] = S.conj() / det
            Sig = -np.einsum("k,kij,kiajb->iajb", w, Ui.conj(), P.reshape(-1, 2, 4, 2, 4)) * 4 * np.pi * al * c * RT3 / 4; bond = Sig.sum((0, 2)) / 2; row[N] = float((np.trace(bond[:2, :2]) - np.trace(bond[2:, 2:])).real / 4); row[f"uneven_{N}"] = float(max(abs(bond[0, 0] - bond[1, 1]), abs(bond[0, 1]), abs(bond[:2, 2:]).max()))
        rest = c * 5e-28 / lam; r[str(s)] = dict(balance_moved_by_hops=row, by_guess=.01 * s, rest_energy_in_hops_at_5e_28_m=rest, moved_over_rest=abs(row[32]) / rest)
if part == "ground":                                                             # Q132
    for s in SW:
        h = hops(s); ks, w = crowded(20, .6); W, U = np.linalg.eigh(matrix(h, 4.1, ks)); P = np.einsum("k,kan,kbn->ab", w, U[:, :, :4], U[:, :, :4].conj()); d = np.diag(P).real; sp = [float(np.trace(P[i:i + 2, i:i + 2] @ SG[a]).real) for i in (0, 2, 4, 6) for a in range(3)]
        n = np.array([1, -1, 0]) / 2 ** .5; Mi = np.kron(np.eye(2), np.kron(np.diag([1, -1]), -1j * np.tensordot(n, SG, 1))); k = rng.normal(size=3); km = k - 2 * (k @ n) * n; mir = abs(Mi @ matrix(h, 4.1, k)[0] @ Mi.conj().T - matrix(h, 4.1, km)[0]).max(); X = np.kron(np.array([[0, 1], [1, 0]]), np.kron(np.diag([1, -1]), np.eye(2))); cen = abs(X @ matrix(h, 4.1, k)[0] @ X - matrix(h, 4.1, -k)[0]).max(); Hd = np.kron(np.eye(2), np.kron(np.array([[1, 1], [1, -1]]) / 2 ** .5, np.eye(2))); H = Hd @ matrix(h, 4.1, k)[0] @ Hd
        r[str(s)] = dict(units_on_each_kind=[float(d[:4].sum()), float(d[4:].sum())], share_in_the_plain_state=float(d[:2].sum()), spin=float(max(map(abs, sp))), mirror_error=float(mir), center_error=float(cen), hands=dict(voxel_turns_one_into_other=float(abs(H[0, 2])), left_steered_plus_right_steered=float(abs(H[0:2, 4:6] + H[2:4, 6:8]).max()), plain_hop_keeping_hand=float(abs(np.trace(H[0:2, 4:6])))))
json.dump(r, open(out, "w"), indent=1); print(json.dumps(r)[:3500])
