"""Fixed lines Q99 to Q103 and Q106: how hard the vacuum's own jitter loads a port, and whether a port that answers by Volume 9's printed laws makes a pattern.
Usage: loaded_tests.py <folder holding cp_bloch.py> <hands_tests.py> <link_tests.py> <linkage_tests.py> <out json> <k points a side> <folder of align_defs.py and neutral_tests.py> <folder of ripple_tests.py>
Limits at the grain's own scale: V_snap = hbar c/(e d), V_yield = sqrt(alpha) V_snap, I_max = e c/d. A port's strength is S**(-p), S = sqrt(1 - load). Second-order answers of the filled sea; nothing is stepped in time."""
import os, sys, json, itertools, numpy as np
OUTL = sys.argv[5]; _s = open(os.path.join(sys.argv[8], "ripple_tests.py")).read(); exec(compile(_s[:_s.index("best = {k: []")], "ripple_definitions", "exec"), globals())
al = 1 / 137.035999; CC = 4 / np.sqrt(3); r = dict(k_points_a_side=NK)
# --- light on the net: every six-ring once, as signed contacts
nbrs = {s: [] for s in range(n0)}; Ai = np.linalg.inv(np.asarray(net2.A, float)); cellT = lambda t: tuple(int(x) for x in np.rint(np.asarray(t) @ Ai))
for j in range(nb): a, b = ends[j]; T_ = cellT(2 * half[j]); nbrs[a].append((b, T_, j, 1)); nbrs[b].append((a, tuple(-x for x in T_), j, -1))
rings = {}
def walk(path, cells, steps):
    s, c = path[-1], cells[-1]
    if len(steps) == 6:
        if s == path[0] and c == cells[0]:
            nodes = sorted(zip(path[:-1], cells[:-1])); base = min(cells[:-1]); key = min(tuple(sorted((x, tuple(np.subtract(y, z))) for x, y in nodes)) for z in set(cells[:-1]) for _ in (0,)); rings.setdefault(key, [(j, sg_, c0) for j, sg_, c0 in steps])
        return
    for b, T_, j, sg_ in nbrs[s]:
        c2 = tuple(np.add(c, T_)); 
        if len(steps) and j == steps[-1][0] and c2 == cells[-2]: continue
        if (b, c2) in list(zip(path, cells))[1:]: continue
        if (b, c2) == (path[0], cells[0]) and len(steps) != 5: continue
        start = c if sg_ == 1 else c2; walk(path + [b], cells + [c2], steps + [(j, sg_, start)])
for s in range(n0): walk([s], [(0, 0, 0)], [])
R_ = list(rings.values()); r["six_rings_in_the_cell"] = len(R_); assert len(R_) == 2 * n0
Am = np.asarray(net2.A, float)
def ringm(q): m = np.zeros((len(R_), nb), complex); [m.__setitem__((i, j), m[i, j] + sg_ * np.exp(1j * (np.array(c) @ Am + half[j]) @ q)) for i, st in enumerate(R_) for j, sg_, c in st]; return m
def drops(q): m = np.zeros((nb, n0), complex); np.add.at(m, (np.arange(nb), ends[:, 1]), np.exp(1j * half @ q)); np.add.at(m, (np.arange(nb), ends[:, 0]), -np.exp(-1j * half @ q)); return m
q0 = 1e-3 * np.array([.3, .5, .81]) / np.linalg.norm([.3, .5, .81]); w = np.sqrt(np.clip(np.linalg.eigvalsh(ringm(q0).conj().T @ ringm(q0)), 0, None)) / CC; r["light_speed_check"] = sorted(float(x / 1e-3) for x in w if 1e-6 < x < 2e-3); assert abs(ringm(q0) @ drops(q0)).max() < 1e-9
W_ = np.array([np.sqrt(np.clip(np.linalg.eigvalsh(ringm(q).conj().T @ ringm(q)), 0, None)) / CC for q in grid(8)]); w1, w3 = float(W_.mean()), float((W_ ** 3).mean()); r["light"] = dict(mean_rate_per_port=w1, highest=float(W_.max()), level_over_Vsnap2=4 * np.pi * al * w1 / 2 / CC, level_over_Vyield2=4 * np.pi * w1 / 2 / CC, flow_over_Imax2=CC * w3 / 2 / (4 * np.pi * al))
# --- the charge's own jitter
e1, U1 = np.linalg.eigh(H(F0)); rho = np.einsum("ksn,ktn->st", U1[:, :, :occ].conj(), U1[:, :, :occ]) / len(F0); n_ = float(np.trace(rho).real / n0)
ph = np.exp(1j * F0 @ disp.T) * amps; G1 = np.einsum("krn,kcn->krc", U1[:, :, :occ].conj(), U1[:, :, :occ]); B0 = 2 * float(np.mean([(ph[:, i] * G1[:, rows[i], cols[i]]).real.mean() for i in range(len(rows))])); f0 = 2 * n_ - 2 * n_ ** 2 + B0 ** 2 / 2; aI = 2 * 0.75; aV = 2 * (4 * np.pi * al / CC / 4) ** 2
lev = 0.0; NQ = 4
for q in grid(NQ):
    e2, U2 = np.linalg.eigh(H(F0 + q)); t = np.einsum("ksn,ksm->ksnm", U2[:, :, occ:].conj(), U1[:, :, :occ]).transpose(1, 0, 2, 3).reshape(n0, -1); S_ = 2 * (t.conj() @ t.T) / len(F0); D_ = drops(q); g = D_ @ np.linalg.inv(D_.conj().T @ D_); lev += float(np.trace(g @ S_.T @ g.conj().T).real) / nb / NQ ** 3
r["charge"] = dict(per_voxel=n_, flow_through_each_port=B0, flow_load_two_labels=aI * f0, level_load_two_labels=(4 * np.pi * al / CC) ** 2 * lev, level_load_from_its_own_two_voxels=aV * f0); scale = r["charge"]["level_load_two_labels"] / r["charge"]["level_load_from_its_own_two_voxels"]
# --- answers
gx, gw = np.polynomial.legendre.leggauss(24)
def push(p, a, back=0.0, own=False, way="strength"):
    """Second derivatives of one contact's energy in (charge at one voxel, at the other, flow). back: a standing load that does not answer."""
    f = lambda B: 2 * n_ - 2 * n_ ** 2 + B * B / 2; A0 = a * f(B0) + back
    if A0 >= 1: return None
    T0 = lambda B: ((1 - a * f(B) - back) / (1 - A0)) ** (-p / 2); T1 = lambda B: T0(B) * (p / 2) / (1 - a * f(B) - back); T2 = lambda B: T0(B) * (p / 2) * (p / 2 + 1) / (1 - a * f(B) - back) ** 2; u = 1 - 2 * n_
    if way == "strength":                                                     # the charge feels the strength itself: energy = integral of the strength over the flow
        x, wt = B0 * (gx + 1) / 2, B0 * gw / 2; ebb = T1(B0) * a * B0; enb = T1(B0) * a * u; e11 = float((wt * T2(x) * a * a * u * u).sum()); e12 = e11 + float((wt * T1(x) * a * -2).sum())
    else:                                                                     # energy = strength times flow, rescaled so that the hop felt is one
        t = 1 + B0 * T1(B0) * a * B0; ebb = (2 * T1(B0) * a * B0 + B0 * (T2(B0) * (a * B0) ** 2 + T1(B0) * a)) / t; enb = (T1(B0) * a * u + B0 * T2(B0) * a * a * B0 * u) / t; e11 = B0 * T2(B0) * a * a * u * u / t; e12 = e11 + B0 * T1(B0) * a * -2 / t
    return (0, 0, 0, ebb) if own else (e11, e12, enb, ebb)
QS = [(q, answer(q)) for q in Qs]; RT = []
for q, P in QS: x, y = np.linalg.eigh(P); s = (y * np.sqrt(np.clip(x, 0, None))) @ y.conj().T; N1 = np.zeros((nb, n0), complex); N2 = N1.copy(); N1[np.arange(nb), ends[:, 0]] = np.exp(-1j * half @ q); N2[np.arange(nb), ends[:, 1]] = np.exp(1j * half @ q); RT.append((q, s, N1, N2))
def gain(d):
    """Largest gain over the 64 periods, and whether that pattern is a clean ripple."""
    if d is None: return None
    e11, e12, enb, ebb = d; top = (-1e9,)
    for iq, (q, s, N1, N2) in enumerate(RT):
        V = np.zeros((n0 + nb, n0 + nb), complex); V[:n0, :n0] = e11 * (N1.conj().T @ N1 + N2.conj().T @ N2) + e12 * (N1.conj().T @ N2 + N2.conj().T @ N1); V[n0:, :n0] = enb * (N1 + N2); V[:n0, n0:] = V[n0:, :n0].conj().T; V[range(n0, n0 + nb), range(n0, n0 + nb)] = ebb; x, y = np.linalg.eigh(-s @ V @ s)
        if x[-1] > top[0] + 1e-9: top = (float(x[-1]), iq, V @ s @ y[:, x > x[-1] - 1e-6], q)
        if iq == 0:
            k_, cl = len(x), None                                             # the clean ripple's own gain
            while k_ > 0 and cl is None:
                j_ = k_ - 1
                while j_ > 0 and x[j_ - 1] > x[k_ - 1] - 1e-6: j_ -= 1
                z = V @ s @ y[:, j_:k_]; nz = np.linalg.norm(z, axis=0)
                if x[k_ - 1] > 1e-9 and nz.min() > 1e-9 and kind(z / nz, q)["clean"]: cl = float(x[k_ - 1])
                k_ = j_
    z = top[2]; nz = np.linalg.norm(z, axis=0); return dict(gain=top[0], period=[int(4 * f) for f in list(itertools.product((0, .25, .5, .75), repeat=3))[top[1]]], first_is_clean=bool(nz.min() > 1e-9 and kind(z / nz, top[3])["clean"]), clean_ripple_gain=cl)
r["answers"] = {}; law = {"a chokes, L0/S, rate": -.5, "a chokes, L0/S, one over L": -1., "e opens, mu0 S, rate": .5, "e opens, mu0 S, one over L": 1.}
for nm, p in law.items():
    d = push(p, aI); r["answers"][nm] = dict(p=p, own_flow_answer=-d[3] * abs(B0), whole=gain(d), own_flow_only=gain(push(p, aI, own=True)), other_way_of_counting=gain(push(p, aI, way="energy")))
back = r["light"]["level_over_Vsnap2"]
for nm, p in {"d opens, Y0/sqrt S": .5, "c opens, C0/S": 1., "c opens, C0/S^3": 3.}.items(): r["answers"][nm] = dict(p=p, whole=gain(push(p, aV * scale, back)), own_flow_answer=-push(p, aV * scale, back)[3] * abs(B0))
r["limit_as_a_dial"] = {}
for nm, p in {"mu0 S, rate": .5, "mu0 S, one over L": 1., "L0/S, rate": -.5, "L0/S, one over L": -1.}.items():
    r["limit_as_a_dial"][nm] = [dict(load=L_, **gain(push(p, L_ / f0))) for L_ in (.1, .2, .3, .4, .5, .55, .6, .65, .7, .75, .8, .85, .9, .95)]
json.dump(r, open(OUTL, "w"), indent=1, default=float)
for k in ("six_rings_in_the_cell", "light_speed_check", "light", "charge"): print(k, r[k])
for k, v in r["answers"].items(): print(k, v)
for k, v in r["limit_as_a_dial"].items(): print(k, [(d["load"], round(d["gain"], 3), d["first_is_clean"], None if d["clean_ripple_gain"] is None else round(d["clean_ripple_gain"], 3)) for d in v])
