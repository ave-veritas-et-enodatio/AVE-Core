"""Could an expansion or a churn hold the background through a twist at every contact: fixed lines Q7 to Q12 and the reported items.
Usage: linkage_tests.py <folder holding cp_bloch.py> <path of hands_tests.py> <path of link_tests.py> <out json>
Symmetry counts, products of turns round rings, levels and stiffnesses of fixed matrices, steady states of fixed tables of rates.
Nothing is stepped in time. Lengths in d, contact grip K = 1."""
import sys, json, itertools, time
import numpy as np
CP, HT, LT, OUT = sys.argv[1:5]
sys.argv = [sys.argv[0], CP, HT, OUT]
exec(compile(open(LT).read().split("# ================================================================== simple cubic and diamond")[0], "link_definitions", "exec"), globals())
res = {}; NM = ("simple cubic", "diamond", "srs"); SG = [SX, SY, SZ]
def spin(n, t): return np.cos(t / 2) * I2 - 1j * np.sin(t / 2) * sum(n[i] * SG[i] for i in range(3))

# ---- Q7: which patterns every symmetry of the net leaves unchanged
def cube_ops():
    O = []
    for p in itertools.permutations(range(3)):
        for s in itertools.product((1, -1), repeat=3):
            M = np.zeros((3, 3)); M[range(3), p] = s; O.append(M)
    return O
def sym_ops(net):
    """operations x -> O x + t that carry the net's spheres and contacts onto themselves (t up to a translation of the net)"""
    ops = []
    def site(x):
        for b in range(net.n):
            f = (x - net.B[b]) @ net.Ainv
            if np.allclose(f, np.round(f), atol=1e-6): return b, tuple(np.round(f).astype(int))
        return None
    for O in cube_ops():
        if not all(np.allclose((O @ a) @ net.Ainv, np.round((O @ a) @ net.Ainv), atol=1e-6) for a in net.A): continue
        for b0 in range(net.n):
            t = net.B[b0] - O @ net.B[0]; im = [site(O @ x + t) for x in net.B]
            if None in im: continue
            ok = True; mp = []
            for (s, b, T) in net.edges:
                a_, b_ = site(O @ net.B[s] + t), site(O @ (net.B[b] + np.array(T) @ net.A) + t)
                try: e, _, sg = net.edge_of(a_[0], a_[1], b_[0], b_[1])
                except KeyError: ok = False; break
                mp.append((e, sg))
            if ok: ops.append((round(np.linalg.det(O)), mp))
    return ops
q7 = {}
for nm_ in NM:
    net = nets[nm_]; ops = sym_ops(net); m = len(net.edges); r = dict(turns=sum(d > 0 for d, _ in ops), with_mirrors=len(ops), contacts=m)
    for kind in ("directed number", "twist"):
        for grp in ("turns only", "all"):
            P = np.zeros((m, m)); use = [o for o in ops if grp == "all" or o[0] > 0]
            for d, mp in use:
                for e, (f, sg) in enumerate(mp): P[f, e] += (sg if kind == "directed number" else d)
            r[kind + ", " + grp] = int(round(np.trace(P / len(use))))
    q7[nm_] = r; log("Q7", nm_, r)
res["Q7"] = dict(rows=q7, holds=bool(all(q7[n]["directed number, turns only"] == 0 and q7[n]["twist, turns only"] == 1 for n in NM) and q7["simple cubic"]["twist, all"] == 0 and q7["diamond"]["twist, all"] == 0 and q7["srs"]["turns"] == q7["srs"]["with_mirrors"]))

# ---- Q8: where a twist of one size closes round every shortest ring
def ring_steps(net):
    L = 3
    while not find_rings(net, L): L += 1
    out_ = []
    for ring in find_rings(net, L):
        pos = [net.B[s] + np.array(R) @ net.A for s, R in ring]; out_.append(np.array([pos[(i + 1) % L] - pos[i] for i in range(L)]))
    return L, out_
def ring_turn(steps, t):
    M = I2
    for n in steps: M = spin(n, t) @ M
    return M
q8 = {}
for nm_ in NM:
    L, st = ring_steps(nets[nm_]); T = np.linspace(0, np.pi, 18001)
    def miss(t): return max(1 - (0.5 * np.trace(ring_turn(s, t)).real) ** 2 for s in st)
    v = np.array([miss(t) for t in T[::10]]); cand = [i for i in range(1, len(v)) if v[i] <= v[i - 1] and (i == len(v) - 1 or v[i] <= v[i + 1])]
    roots = []
    for i in cand:
        t0 = T[::10][i]; w = np.linspace(max(0, t0 - 0.002), min(np.pi, t0 + 0.002), 401)
        for _ in range(4):
            j = int(np.argmin([miss(t) for t in w])); t0 = w[j]; h = w[1] - w[0]; w = np.linspace(max(0, t0 - h), min(np.pi, t0 + h), 41)
        if miss(t0) < 1e-10 and t0 > 1e-3: roots.append(dict(degrees=float(np.degrees(t0)), miss=miss(t0), sign_by_ring=[int(np.sign(np.trace(ring_turn(s, t0)).real)) for s in st]))
    any_rev = min(max(0.5 * np.trace(ring_turn(s, t)).real for s in st) for t in T[::10])
    q8[nm_] = dict(ring_length=L, kinds=len(st), closes_at=roots, least_over_angles_of_the_largest_half_trace=float(any_rev)); log("Q8", nm_, q8[nm_])
d8 = lambda n: [round(r["degrees"], 4) for r in q8[n]["closes_at"]]
res["Q8"] = dict(rows=q8, holds=bool(d8("simple cubic") == [180.0] and d8("diamond") == [120.0] and all(x == -1 for n in NM[:2] for r in q8[n]["closes_at"] for x in r["sign_by_ring"]) and not any(all(x == -1 for x in r["sign_by_ring"]) for r in q8["srs"]["closes_at"])))

# ---- Q9: the same background
rng = np.random.default_rng(20261224); q9 = {}
for nm_, t, k in (("simple cubic", np.pi, 3), ("diamond", 2 * np.pi / 3, 4)):
    net2, offs, sign, nr, L2 = lay_sign(nets[nm_], (1,) * k); M1 = plain_fn(net2, sign); M2 = turn_fn(net2, t); worst = 0
    for _ in range(50):
        q = rng.uniform(-np.pi, np.pi, 3); worst = max(worst, float(np.abs(np.sort(np.repeat(np.linalg.eigvalsh(M1(q)), 2)) - np.linalg.eigvalsh(M2(q))).max()))
    q9[nm_] = worst
res["Q9"] = dict(largest_difference=q9, holds=bool(max(q9.values()) < 1e-10)); log("Q9", q9)

# ---- Q10, Q11: is the twisted state a rest state, and how stiff
def stiffness(net, tc, t0):
    """second derivative of the energy sum(1 - cos delta) per cell for small turns w of the spheres, as a matrix function of the wave vector; also the push on each sphere.
    1 - cos(delta) = 2 (1 - c^2), c = (1/2) Tr(U0^+ e_j Uc e_i^+), e = exp(-i w.sigma/2)"""
    n = net.n; H0 = []; g = np.zeros((n, 3))
    for (i, j, T) in net.edges:
        v = net.B[j] + np.array(T) @ net.A - net.B[i]; V0 = spin(v, t0).conj().T; Vc = spin(v, tc)
        tr = lambda M: 0.5 * np.trace(M).real
        c = tr(V0 @ Vc); gj = np.array([tr(V0 @ (-0.5j * SG[a]) @ Vc) for a in range(3)]); gi = np.array([tr(V0 @ Vc @ (0.5j * SG[a])) for a in range(3)])
        cjj = -0.25 * c * np.eye(3); cii = cjj; cji = np.array([[tr(V0 @ (-0.5j * SG[a]) @ Vc @ (0.5j * SG[b])) for b in range(3)] for a in range(3)])
        g[j] += -4 * c * gj; g[i] += -4 * c * gi
        H0.append((i, j, np.array(T) @ net.A, -4 * (np.outer(gi, gi) + c * cii), -4 * (np.outer(gj, gj) + c * cjj), -4 * (np.outer(gj, gi) + c * cji)))
    def D(k):
        M = np.zeros((3 * n, 3 * n), complex)
        for i, j, R, Hii, Hjj, Hji in H0:
            si, sj = slice(3 * i, 3 * i + 3), slice(3 * j, 3 * j + 3); ph = np.exp(1j * (R @ k))
            M[si, si] += Hii; M[sj, sj] += Hjj; M[sj, si] += Hji * np.conj(ph); M[si, sj] += Hji.T * ph
        return M
    return D, float(np.abs(g).max())
def lowest(D, net, N=12):
    g = (np.arange(N)) / N; K = np.array(list(itertools.product(g, g, g))) @ net.G
    e = np.array([np.linalg.eigvalsh(D(k)) for k in K]); return K, e
def energy(z, tc, t0): return z / 2 * (1 - np.cos(tc - t0))
q10 = {}
for nm_, tc in (("simple cubic", np.pi), ("diamond", 2 * np.pi / 3)):
    net = nets[nm_]; z = len(net.nb[0]); rows = []
    for deg in range(0, 181, 5):
        D, push = stiffness(net, tc, np.radians(deg)); K, e = lowest(D, net, 8)
        zero = int((np.abs(e) < 1e-9).sum()); rows.append(dict(own_twist=deg, push=push, least=float(e.min()), zeros=zero, energy=float(energy(z, tc, np.radians(deg))), energy_not_turned=float(energy(z, 0, np.radians(deg)))))
    def edge(lo, hi):
        f = lambda x: lowest(stiffness(net, tc, np.radians(x))[0], net, 8)[1].min() > -1e-9
        for _ in range(16):
            m = (lo + hi) / 2; lo, hi = (m, hi) if f(m) == f(lo) else (lo, m)
        return (lo + hi) / 2
    ok = [r["own_twist"] for r in rows if r["least"] > -1e-9]; lo, hi = min(ok), max(ok); e1 = edge(lo - 5, lo) if lo > 0 else 0.0; e2 = edge(hi, hi + 5) if hi < 180 else 180.0
    tie = np.degrees(tc) / 2
    q10[nm_] = dict(rows=rows, stiff_from=e1, stiff_to=e2, below_the_state_not_turned_above=float(tie)); log("Q10", nm_, "stiff from %.3f to %.3f" % (e1, e2), "ties with not turned at", tie, "largest push", max(r["push"] for r in rows))
sel = [r for r in q10["diamond"]["rows"] if 100 <= r["own_twist"] <= 140]
res["Q10"] = dict(rows=q10, holds=bool(all(r["push"] < 1e-12 and r["least"] > -1e-9 and r["zeros"] == 3 and r["energy"] < r["energy_not_turned"] for r in sel)))
log("Q10 zeros in the selected range", [r["zeros"] for r in sel], res["Q10"]["holds"])
net = nets["diamond"]; D, _ = stiffness(net, 2 * np.pi / 3, 2 * np.pi / 3); K, e = lowest(D, net, 12); idx = np.argwhere(np.abs(e) < 1e-9)
places = [[round(float(x), 4) for x in (K[i] @ np.linalg.inv(net.G))] for i, _ in idx]
D0, _ = stiffness(net, 0.0, 0.0); K0, e0 = lowest(D0, net, 12); n0 = np.argwhere(np.abs(e0) < 1e-9)
slope = []
for i in sorted(set(int(a) for a, _ in idx)):
    for u in (np.array([1.0, 0, 0]), np.array([0, 1.0, 0]), np.array([0, 0, 1.0]), np.ones(3) / np.sqrt(3)): slope.append(float(np.sqrt(np.linalg.eigvalsh(D(K[i] + 1e-3 * u))[0]) / 1e-3))
res["Q11"] = dict(soft_places_in_reciprocal_units=places, soft_when_not_turned=len(n0), rate_over_wave_number_near_them=slope, holds=bool(len(idx) == 3 and len(set(map(tuple, places))) == 3 and len(n0) == 3)); log("Q11", res["Q11"])

# ---- Q12: churn
def table(rng, handed, drive):
    """conditions 0 lost, 1 freshly made, 2 settled; a change may carry a step of -1, 0 or +1 thirds of a turn; w[q, p, s] is the rate p -> q with step s"""
    E = rng.normal(size=3); w = np.zeros((3, 3, 3))
    for p, q in ((0, 1), (1, 2), (2, 0)):
        B = rng.normal(size=3) * 2
        if not handed: B[2] = B[0]
        for s in range(3):
            r = np.exp(-B[s]); w[q, p, s] = r * np.exp(E[p] / 2 - E[q] / 2); w[p, q, 2 - s] = r * np.exp(E[q] / 2 - E[p] / 2)
    if drive: w[1, 0] *= drive
    return w
def steady(w):
    A = 2 * np.pi / 3
    def L(x):
        M = np.einsum("qps,s->qp", w, np.exp(x * A * np.array([-1, 0, 1]))).astype(float); M[range(3), range(3)] -= w.sum((0, 2)); return M
    M = L(0); u, s, vt = np.linalg.svd(M); p = vt[-1] / vt[-1].sum(); st = A * np.array([-1, 0, 1])
    M1 = np.einsum("qps,s->qp", w, st); M2 = np.einsum("qps,s->qp", w, st ** 2); J = (M1 @ p).sum()
    x = np.linalg.lstsq(np.vstack([M, np.ones(3)]), np.concatenate([J * p - M1 @ p, [0]]), rcond=None)[0]
    D = 0.5 * ((M2 @ p).sum() + 2 * (M1 @ x).sum())
    S = 0.0
    for q in range(3):
        for p_ in range(3):
            for s_ in range(3):
                if w[q, p_, s_] > 0: S += w[q, p_, s_] * p[p_] * np.log(w[q, p_, s_] * p[p_] / (w[p_, q, 2 - s_] * p[q]))
    churn = float(np.einsum("qps,p->", w, p)); made = float((w[1, 0] * p[0]).sum() - (w[0, 1] * p[1]).sum()); return float(J), float(D), float(S), churn, made
rng = np.random.default_rng(12); bal = [steady(table(rng, True, 0)) for _ in range(200)]; fac = rng.uniform(1.5, 20, 200)
drv = [steady(table(rng, True, f)) for f in fac]; mir = [steady(table(rng, False, f)) for f in fac]
r12 = dict(balance_largest_turning_over_churn=max(abs(b[0]) / b[3] for b in bal), balance_largest_entropy=max(abs(b[2]) for b in bal),
           driven_least_turning_over_churn=min(abs(b[0]) / b[3] for b in drv), driven_median_turning_for_each_net_voxel=float(np.median([abs(b[0]) / abs(b[4]) for b in drv])), driven_largest_turning_for_each_net_voxel=max(abs(b[0]) / abs(b[4]) for b in drv),
           mirror_largest_turning_over_churn=max(abs(b[0]) / b[3] for b in mir), largest_of_J2_over_D_sigma=max(b[0] ** 2 / (b[1] * b[2]) for b in drv), least_jitter=min(b[1] for b in drv))
r12["holds"] = bool(r12["balance_largest_turning_over_churn"] < 1e-12 and r12["driven_least_turning_over_churn"] > 1e-9 and r12["mirror_largest_turning_over_churn"] < 1e-12 and r12["largest_of_J2_over_D_sigma"] <= 1 + 1e-9)
res["Q12"] = r12; log("Q12", r12)
# reported: a turning at the electron's rate paid for by the expansion's power in lambda-bar cubed, at the oldest light's temperature
P = 2.0e-64; kT = 1.380649e-23 * 2.725; w0 = 7.7634e20; sig = P / kT
res["reported_expansion"] = dict(entropy_rate=sig, least_jitter=w0 ** 2 / sig, seconds_to_lose_one_radian=sig / (2 * w0 ** 2), one_cycle_seconds=2 * np.pi / w0, power_for_a_jitter_of_one_radian_in_a_cycle=w0 ** 2 / (w0 / (4 * np.pi)) * kT, rate_ratio=2.2e-18 / w0)
log("reported", res["reported_expansion"])
json.dump(res, open(OUT, "w"), indent=1); log("written")
