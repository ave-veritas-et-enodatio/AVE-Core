"""A locked center, its four neighbors, trapped turns and a constant pressure: the fixed lines Q60 to Q68.
Usage: center_tests.py <folder holding cp_bloch.py> <hands_tests.py> <link_tests.py> <linkage_tests.py> <out json> rim | group:<rest rate> | cost:<rest rate> | far:<rest rate> <folder of align_defs.py and neutral_tests.py>
Static responses of the endless net at fixed energies, levels of fixed matrices, and sums. Nothing is stepped in time or relaxed."""
import os, sys, json, itertools
JOB = sys.argv[6]
if JOB == "rim":
    import numpy as np
    HB, C, ME, D = 1.054571817e-34, 299792458.0, 9.1093837139e-31, 5e-28; MC2 = ME * C * C; LAM = HB / (ME * C); r = {}
    x = np.arange(720) * 2 * np.pi / 720; r["round_rim"] = {n: float(abs(np.exp(1j * n * x).mean())) for n in range(-6, 7)}; y = np.arange(3) * 2 * np.pi / 3; r["three_places"] = {n: float(abs(np.exp(1j * n * y).mean())) for n in range(-6, 7)}
    S = [n for n in itertools.product(range(-4, 5), repeat=4) if sum(n) == 0 and any(n)]; sq = lambda n: sum(a * a for a in n); full = [n for n in S if all(n)]; m = min(map(sq, full)); P = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
    r["cheapest_with_no_nought"] = dict(cost=m, sets=[n for n in full if sq(n) == m], cheapest_of_all=min(map(sq, S)), cheapest_on_three_places=min(sq(n) for n in full if all(a % 3 for a in n)), with_two_and_three_and_no_nought=min((sq(n), n) for n in full if 2 in map(abs, n) and 3 in map(abs, n)))
    r["least_magnet"] = float(min(np.linalg.norm(np.array(n) @ P) for n in S)); r["push_sum"] = float(np.linalg.norm(P.sum(0))); r["twist_sum"] = float(np.linalg.norm(sum(np.cross(p, p) for p in P)))
    from scipy.optimize import minimize_scalar
    A = HB * C; W = MC2; R0 = 4 / 3 * A / W; V = 4 / 3 * np.pi * R0 ** 3; p = A / (4 * np.pi * R0 ** 4); E = lambda q, a=1: a * A / (q * LAM) + p * 4 / 3 * np.pi * (q * LAM) ** 3; o = minimize_scalar(E, bounds=(0.2, 8), method="bounded", options=dict(xatol=1e-12)); o2 = minimize_scalar(lambda q: E(q, 2), bounds=(0.2, 8), method="bounded", options=dict(xatol=1e-12))
    LOCK = [8.7e14, 9.5e14]; r["balance"] = dict(radius_in_electron_lengths=float(o.x), weight_in_electrons=float(o.fun / MC2), pressure_J_per_m3=float(p), stiffness=float((E(o.x * 1.01) + E(o.x * .99) - 2 * E(o.x)) / (MC2 * 1e-4 * o.x ** 2)), two_units_weight=float(o2.fun / MC2), two_units_MeV=float(o2.fun / MC2 * 0.51099895),
        worth_on_a_voxel_in_electrons=float(p * np.pi / 6 * D ** 3 / MC2), pressure_that_pays_for_the_lock=float(LOCK[0] * MC2 / D ** 3), over_the_other=float(LOCK[0] * MC2 / D ** 3 / p), weight_share_of_the_push=float(p * V / MC2), share_running_round=float(A / R0 / MC2),
        wall_of_shut_ports_in_electrons=float(4 * np.pi * R0 ** 2 * 1.29904 / D ** 2 * 0.5 * 0.2 * 6.69e14))
    r["light"] = dict(scatter_over_electron=[1 / x ** 2 for x in LOCK]); json.dump(r, open(sys.argv[5], "w"), indent=1, default=float); print(json.dumps(r, default=float)); sys.exit()
KIND, m = JOB.split(":"); m = float(m); _t = open(os.path.join(sys.argv[7], "neutral_tests.py")).read(); exec(compile(_t[:_t.index('if PART == "level":')], "neutral_definitions", "exec"), globals())
V = ripple_for(m); lo, hi = edges_fast(V); mid, hw = (lo + hi) / 2, (hi - lo) / 2; NB = [[(int(net2.hB[i]), net2.hT[i], sg[i]) for i in range(len(sg)) if net2.hS[i] == a] for a in range(n0)]; TT = np.array([0, 1, 2, 3])
# ------------------------------------------------------------------ the center, its four neighbors and their twelve outer ports
def cluster(a):
    pts = [(a, np.zeros(3))]; con = []
    for b, T, s in NB[a]: pts.append((b, T)); con.append((0, len(pts) - 1, s))
    for j in range(1, 5):
        b, T = pts[j]
        for c, U, s in NB[b]:
            w = T + U
            if c == a and np.linalg.norm(w) < 1e-9: continue
            pts.append((c, w)); con.append((j, len(pts) - 1, s))
    return pts, con                                                                                                                   # con[0:4] the center's ports; con[4 + 3 (j - 1) + k] the k-th outer port of neighbor j
def patterns():
    for open_ in (3, 2, 1, 0):
        for ch in itertools.product(list(itertools.combinations(range(3), 3 - open_)), repeat=4): yield open_, [0, 1, 2, 3] + [4 + 3 * j + k for j in range(4) for k in ch[j]]
if KIND == "group":
    xs = np.linspace(-0.98, 0.98, 50); Es = mid + xs * hw; n = {0.1: 32, 0.05: 48}[m]; CL = {a: cluster(a) for a in range(4)}
    def greens(n):
        K = grid(n); K = K[K @ net2.A[0] < np.pi]; acc = {a: np.zeros((len(Es), 17, 17)) for a in CL}
        for q in np.array_split(K, max(1, len(K) // 2000)):
            w, U = np.linalg.eigh(bigH(q, V)); d = 1 / (Es[None, :, None] - w[:, None, :])
            for a in CL: B = np.stack([U[:, s, :] * np.exp(1j * q @ T)[:, None] for s, T in CL[a][0]], 1); acc[a] += np.einsum("kim,kem,kjm->eij", B, d, B.conj(), optimize=True).real
        return {a: acc[a] / len(K) for a in CL}
    g, rows = greens(n), []
    for a in CL:
        con = CL[a][1]
        for op, sh in patterns():
            W = np.zeros((17, 17))
            for c in sh: i, j, s = con[c]; W[i, j] = W[j, i] = -s
            u = sorted({x for c in sh for x in con[c][:2]}); f = np.array([np.linalg.slogdet(np.eye(len(u)) - W[np.ix_(u, u)] @ g[a][e][np.ix_(u, u)]) for e in range(len(Es))]); v = f[:, 0] * np.exp(f[:, 1]); at = [float(xs[i] - v[i] * (xs[i + 1] - xs[i]) / (v[i + 1] - v[i])) for i in range(len(xs) - 1) if v[i] * v[i + 1] < 0]
            rows.append((a, op, len(at), at))
    out_ = {op: dict(cases=sum(r[1] == op for r in rows), levels_inside=sorted({r[2] for r in rows if r[1] == op}), cases_with_none=sum(r[1] == op and r[2] == 0 for r in rows), by_center={a: sorted({r[2] for r in rows if r[1] == op and r[0] == a}) for a in CL}, places=sorted({round(y, 2) for r in rows if r[1] == op for y in r[3]})[:40]) for op in (3, 2, 1, 0)}
    res.update(rest_rate=m, ripple_of_center=[float(RIP[a]) for a in CL], by_open_ports=out_)
if KIND == "cost":
    n = 4; cells = list(itertools.product(range(n), repeat=3)); N = n0 * len(cells); iA = np.linalg.inv(net2.A); H = np.zeros((N, N)); hopw = 3.8615926744e-13 / 5e-28 / SP
    def site(b, T): c = np.rint(np.asarray(T) @ iA).astype(int); w = sum(int(x // n) for x in c); return ((c[0] % n) * n + c[1] % n) * n * n0 + (c[2] % n) * n0 + b, (-1) ** w
    for ic, c in enumerate(cells):
        for a in range(n0):
            for b, T, s in NB[a]: j, sgn = site(b, np.array(c) @ net2.A + T); H[ic * n0 + a, j] += s * sgn
    assert np.allclose(H, H.T) and np.allclose(abs(H).sum(1), 4); H0 = H + V * np.diag(np.tile(RIP, len(cells))); sea = lambda e: 2 * float((e[e < mid] - mid).sum()); e0 = np.linalg.eigvalsh(H0); s0 = sea(e0); rows = []; rng_ = np.random.default_rng(7)
    for a in range(4):
        pts, con = cluster(a); P_ = list(patterns()); pick = [p for p in P_ if p[0] in (3, 0)] + [p for op in (2, 1) for p in [[q for q in P_ if q[0] == op][i] for i in rng_.choice(81, 27, replace=False)]]
        for op, sh in pick:
            h = H0.copy()
            for c in sh: i, j, s = con[c]; x, _ = site(*pts[i]); y, _ = site(*pts[j]); assert abs(h[x, y]) == 1; h[x, y] = h[y, x] = 0
            e = np.linalg.eigvalsh(h); rows.append((a, op, sea(e) - s0, int((e < mid).sum() - (e0 < mid).sum())))
    out_ = {op: dict(cases=sum(r[1] == op for r in rows), cost_in_hops=[min(r[2] for r in rows if r[1] == op), max(r[2] for r in rows if r[1] == op)], count_changes=sorted({r[3] for r in rows if r[1] == op})) for op in (3, 2, 1, 0)}
    for v in out_.values(): v["cost_in_electrons"] = [x * hopw for x in v["cost_in_hops"]]
    res.update(rest_rate=m, by_open_ports=out_, block=N)
if KIND == "far":
    from scipy.optimize import brentq
    n = {0.1: 48, 0.05: 72, 0.025: 112}[m]; f_ = (np.arange(n) + 0.5) / n; a = 0; ks = np.array(list(itertools.product(f_, f_, f_))); rows = []; parts = np.array_split(np.arange(len(ks)), max(1, len(ks) // 6000))
    # G(r, center) at the energy where G(center, center) is nought is the caught wave itself
    ng = {0.1: 40, 0.05: 56, 0.025: 72}[m]; Kg = grid(ng); Kg = Kg[Kg @ net2.A[0] < np.pi]; WW = []; UU = []
    for q in np.array_split(Kg, max(1, len(Kg) // 6000)): w, U = np.linalg.eigh(bigH(q, V)); WW.append(w); UU.append(abs(U[:, a, :]) ** 2)
    WW, UU = np.concatenate(WW), np.concatenate(UU); g00 = lambda E: float((UU / (E - WW)).sum(1).mean()); xs = np.linspace(-0.95, 0.95, 39); v = [g00(mid + x * hw) for x in xs]; i = [i for i in range(38) if v[i] * v[i + 1] < 0]; assert len(i) == 1; x0 = brentq(lambda x: g00(mid + x * hw), xs[i[0]], xs[i[0] + 1], xtol=1e-10); E0 = mid + x0 * hw
    psi = np.zeros((len(ks), n0), complex); e_ = np.zeros((n0, 1)); e_[a] = 1
    for p in parts: A_ = -bigH(ks[p] @ net2.G, V); A_[:, range(n0), range(n0)] += E0; psi[p] = np.linalg.solve(A_, np.broadcast_to(e_, (len(p), n0, 1)))[..., 0]
    F = np.fft.ifftn(psi.reshape(n, n, n, n0), axes=(0, 1, 2)); idx = (np.arange(n) + n // 2) % n - n // 2; C_ = np.array(list(itertools.product(idx, idx, idx))); rho = abs(F.reshape(-1, n0)) ** 2                                         # the wave at a voxel of cell R is the mean of its wave-vector form times exp(+i k R)
    best = np.full((len(C_), n0), 1e9)
    for s in range(n0):
        for sh in itertools.product((-n, 0, n), repeat=3): best[:, s] = np.minimum(best[:, s], np.linalg.norm((C_ + np.array(sh)) @ net2.A + net2.B[s] - net2.B[a], axis=1))
    tot = rho.sum(); r1, r2 = float((rho * best).sum() / tot), float((rho * best ** 2).sum() / tot); sh_ = {str(R): float(rho[best < R].sum() / tot) for R in (0.5, 1.1, 1.8, 3, 5, 10, 20, 40)}
    res.update(rest_rate=m, level_at=float(x0), residue_at_center=float(rho.reshape(-1, n0)[0, a] / tot), mean_distance=r1, mean_square=r2, share_within=sh_, grid=n, farthest=float(best.max()), share_past_half=float(rho[best > 0.5 * best.max()].sum() / tot))
log(json.dumps(res)); json.dump(res, open(OUTFILE, "w"), indent=1, default=float)
