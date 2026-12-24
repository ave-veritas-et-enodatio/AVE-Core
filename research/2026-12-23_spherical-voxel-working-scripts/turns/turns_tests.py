"""Circulating current as the (2,3) lock: the fixed lines Q54 to Q59 of the test note, and items added after.
Usage: turns_tests.py <out json>
Counts on fixed nets, stationary points of fixed energies, eigenvalues of a ring of six, one zone sum and static sums.
Nothing is stepped in time and no engine code is used. Lengths in sphere diameters d, hops in units of one hop."""
import sys, json, itertools, time
import numpy as np
from scipy.optimize import minimize, brentq
T0 = time.time(); OUTFILE = sys.argv[1]; R = {}; rng = np.random.default_rng(20261224)
HBAR, C, E, ME = 1.054571817e-34, 299792458.0, 1.602176634e-19, 9.1093837139e-31
EPS0 = 8.8541878188e-12; MU0 = 1.25663706127e-6; PLANCK = 2 * np.pi * HBAR; D = 5e-28; MEC2 = ME * C * C

# ------------------------------------------------------------------ the two nets, by distance in a box that repeats
def net(kind, L):
    if kind == "diamond":
        f = [(0, 0, 0), (0, .5, .5), (.5, 0, .5), (.5, .5, 0)]; base = f + [tuple(x + .25 for x in p) for p in f]; dist = np.sqrt(3) / 4; z = 4
    else:
        f = np.array([(1, 1, 1), (5, 7, 3), (7, 3, 5), (3, 5, 7)]) / 8; base = [tuple(p) for p in f] + [tuple((p + .5) % 1) for p in f]; dist = 1 / np.sqrt(8); z = 3
    X = np.array([np.array(b) + np.array(c) for c in itertools.product(range(L), repeat=3) for b in base])
    nb = []
    for x in X:
        v = X - x; v -= L * np.round(v / L); nb.append(np.nonzero(abs(np.linalg.norm(v, axis=1) - dist) < 1e-6)[0].tolist())
    assert all(len(n) == z for n in nb); return nb
def port_net(nb):
    ports = sorted({(min(i, j), max(i, j)) for i in range(len(nb)) for j in nb[i]}); ix = {p: n for n, p in enumerate(ports)}
    of = [[ix[(min(i, j), max(i, j))] for j in nb[i]] for i in range(len(nb))]                    # the ports of each voxel
    join = [dict() for _ in ports]
    for v, ps in enumerate(of):
        for a, b in itertools.permutations(ps, 2): assert b not in join[a]; join[a][b] = v
    return ports, of, join
def loops(join, s, longest):
    """closed walks from s that visit no port twice: how many of each length lie on one voxel, and how many run over several"""
    one, many = {}, {}
    def go(path, vox):
        for q, v in join[path[-1]].items():
            if q == s and len(path) > 2:
                k = one if len(set(vox + [v])) == 1 else many; k[len(path)] = k.get(len(path), 0) + 1
            elif q not in path and len(path) < longest: go(path + [q], vox + [v])
    go([s], []); return {k: v // 2 for k, v in one.items()}, {k: v // 2 for k, v in many.items()}
for kind, L, longest in (("diamond", 4, 6), ("srs", 3, 10)):
    nb = net(kind, L); ports, of, join = port_net(nb)
    one, many = loops(join, 0, longest)
    R["ports_" + kind] = dict(voxels=len(nb), ports=len(ports), ports_on_a_voxel=sorted({len(x) for x in of}), voxels_on_a_port=sorted({len(set(j.values())) for j in join}),
        joins_of_a_port=sorted({len(j) for j in join}), loops_on_one_voxel=one, loops_over_several=many, longest_looked_for=longest)

# ------------------------------------------------------------------ Q55: four ports, six alike links of the sine law
prs = list(itertools.combinations(range(4), 2)); faces = [(1, 2, 3), (0, 3, 2), (0, 1, 3), (0, 2, 1)]                            # each link is walked once each way
wrap = lambda x: (x + np.pi) % (2 * np.pi) - np.pi
def turns(p): return [sum(wrap(p[f[(k + 1) % 3]] - p[f[k]]) for k in range(3)) / (2 * np.pi) for f in faces]
def en(p, s): return s * sum(1 - np.cos(p[a] - p[b]) for a, b in prs)
def gr(p, s): return np.array([s * sum(np.sin(p[a] - p[b]) for b in range(4) if b != a) for a in range(4)])
def hess(p, s):
    H = np.zeros((4, 4))
    for a, b in prs: c = s * np.cos(p[a] - p[b]); H[a, a] += c; H[b, b] += c; H[a, b] -= c; H[b, a] -= c
    return np.linalg.eigvalsh(H)
P = rng.uniform(0, 2 * np.pi, (20000, 4)); tt = np.array([turns(p) for p in P])
ident = max(abs(en(p, 1) - (8 - abs(np.exp(1j * p).sum()) ** 2 / 2)) for p in P[:2000])
low = {}
for s in (1, -1):
    pts = [minimize(en, p, args=(s,), jac=gr, method="BFGS", options=dict(gtol=1e-11)).x for p in P[:400]]
    es = np.array([en(p, s) for p in pts]); hs = np.array([hess(p, s) for p in pts])
    low[str(s)] = dict(least=float(es.min()), most=float(es.max()), sum_of_arrows_max=float(max(abs(np.exp(1j * p).sum()) for p in pts)), least_stiffness=[float(x) for x in np.median(hs, 0)],
        spread_of_angles=float(max(abs(wrap(p - p[0])).max() for p in pts)))
bent = {str(k): hess(np.array([np.pi] * k + [0.0] * (4 - k)), 1).round(9).tolist() for k in range(3)}                           # the other stationary points: k arrows reversed
fam = [en(np.array([0, np.pi, x, x + np.pi]), -1) for x in np.linspace(0, 2 * np.pi, 721)]
R["links"] = dict(sum_of_face_turns_max=float(abs(tt.sum(1)).max()), faces_with_a_turn=int((abs(tt) > .5).sum()), square_identity=float(ident), alike=low["1"], opposite=low["-1"], stiffness_with_k_reversed=bent,
    family_spread=float(max(fam) - min(fam)), family_level=float(fam[0]))

# ------------------------------------------------------------------ Q56: whole numbers at four holes
S = [n for n in itertools.product(range(-6, 7), repeat=4) if sum(n) == 0 and any(n)]
sq = lambda n: sum(x * x for x in n); has = [n for n in S if 2 in map(abs, n) and 3 in map(abs, n)]
cheap = sorted({(sq(n), tuple(sorted(map(abs, n), reverse=True))) for n in S})
PHI = PLANCK / E; el = lambda j: j / MEC2
hole = {str(a): el(2 * PHI ** 2 / (4 * MU0 * a * D)) for a in (0.5, 0.25, 0.1)}                                                         # (1,-1,0,0): two round holes of radius a d
R["holes"] = dict(cheapest=cheap[0], with_2_and_3=min((sq(n), tuple(sorted(map(abs, n), reverse=True))) for n in has), ratio=min(sq(n) for n in has) / cheap[0][0],
    sets_below=[c for c in cheap if c[0] < min(sq(n) for n in has)], weight_of_1_m1_0_0_in_electrons=hole, hbar_c_over_d_in_electrons=el(HBAR * C / D))

# ------------------------------------------------------------------ Q57: a ring, two whole numbers
lower = [(p, q) for p in range(3) for q in range(4) if (p, q) not in ((0, 0), (2, 3))]
ok = all(p * p + r * q * q < 4 + 9 * r for r in np.logspace(-6, 6, 2001) for p, q in lower)
def coupled(k, r): return lambda p, q: p * p + r * r * q * q - 2 * k * r * p * q                                                  # stores of the two ways round, and what they share (k)
allp = [(p, q) for p in range(0, 9) for q in range(-9, 10) if np.gcd(p, q) == 1 and (p > 0 or q > 0) and (p, q) != (2, 3)]
def margin(k):
    r = np.linspace(0.3, 1.2, 9001); Q = coupled(k, r); return max(np.min([Q(p, q) for p, q in allp], axis=0) - Q(2, 3))
kstar = brentq(margin, 0.9, 0.999, xtol=1e-10); r = np.linspace(0.3, 1.2, 90001); Q = coupled(kstar, r); rb = r[np.argmax(np.min([Q(p, q) for p, q in allp], axis=0) - Q(2, 3))]
R["ring"] = dict(pairs_below=lower, number=len(lower), below_for_every_ratio=bool(ok), least_coupling_for_23=float(kstar), by_formula=float(np.sqrt(27 / 28)), stores_ratio_there=float(rb ** 2), by_formula_ratio=3 / 7,
    ties_there=[(p, q) for p, q in allp if abs(coupled(kstar, rb)(p, q) - coupled(kstar, rb)(2, 3)) < 1e-3 * coupled(kstar, rb)(2, 3)])

# ------------------------------------------------------------------ Q58: a ring of six with half a turn through it
def ring(flux, lv=np.zeros(6), port=False, hop1=1.0):
    H = np.diag(lv.astype(complex)); ph = np.zeros(6); ph[:] = flux / 6
    if port: ph[:] = np.pi / 6; ph[5] += flux - np.pi                                                                            # the offset put across one port only
    for i in range(6): j = (i + 1) % 6; a = -(hop1 if i == 5 else 1.0) * np.exp(1j * ph[i]); H[j, i] += a; H[i, j] += np.conj(a)
    return H, ph
def cur(H, v): return [float(2 * np.imag(np.conj(v[(i + 1) % 6]) * H[(i + 1) % 6, i] * v[i])) for i in range(6)]
H, _ = ring(np.pi); w, V = np.linalg.eigh(H); pl = [np.exp(2j * np.pi * m * np.arange(6) / 6) / np.sqrt(6) for m in range(6)]
tab = [dict(turns_in_all=round((m - .5) if m <= 3 else (m - 6.5), 3), level=float((v.conj() @ H @ v).real), residue=float(np.linalg.norm(H @ v - (v.conj() @ H @ v) * v)), current=cur(H, v)[0]) for m, v in enumerate(pl)]
pick = {}
for dl in (0.3, -0.3):
    path = []; keep = None
    for x in np.linspace(dl, 0, 31):
        Hx, _ = ring(np.pi + x, port=True); wx, vx = np.linalg.eigh(Hx)
        if keep is None: keep = vx[:, 0]; first = wx[1] - wx[0]
        else:
            B = vx[:, :2] if wx[1] - wx[0] < 1e-9 else vx[:, [int(np.argmax(abs(vx.conj().T @ keep)))]]; n = B @ (B.conj().T @ keep); path.append(abs(np.vdot(keep, n))); keep = n / np.linalg.norm(n)
    H0, _ = ring(np.pi, port=True); pick[str(dl)] = dict(split_with_offset=float(first), least_overlap_step=float(min(path)), current_after=cur(H0, keep), residue_after=float(np.linalg.norm(H0 @ keep - (keep.conj() @ H0 @ keep) * keep)))
ev = np.array([1, -1] * 3) * 0.1; one = np.array([0.1, 0, 0, 0, 0, 0]); split = lambda lv, h=1.0: (lambda x: float(x[1] - x[0]))(np.linalg.eigvalsh(ring(np.pi, lv, hop1=h)[0]))
t_hop = np.sqrt(3) / 2 * HBAR * C / D; I = E / HBAR * t_hop * abs(tab[0]["current"]); A = 1.5 * np.sqrt(3) * 8 / 9 * D * D; muB = E * HBAR / (2 * ME)
R["half"] = dict(levels=w.tolist(), table=tab, picked=pick, split_by_even_ripple_0p1=split(ev), split_by_one_level_0p1=split(one), by_formula_one_level=0.1 / 3, split_by_one_hop_0p9=split(np.zeros(6), 0.9),
    no_half_turn_lowest=float(np.linalg.eigvalsh(ring(0.0)[0])[0]), moment_in_e_c_d=float(I * A / (E * C * D)), moment_in_bohr_magnetons=float(I * A / muB))

# ------------------------------------------------------------------ Q59: whole charges on a voxel and three of its neighbors
def green(N):
    """the push at a voxel for a unit at the origin on the open four-port net, by a sum over the zone with the origin shifted off nought; and at the neighbors"""
    k = (np.arange(N) + .5) / N * 2 * np.pi; a, b, c = np.meshgrid(k, k, k, indexing="ij"); g = 1 + np.exp(1j * a) + np.exp(1j * b) + np.exp(1j * c); d = 16 - abs(g) ** 2
    return np.array([(4 / d).mean(), (abs(g) ** 2 / d).mean() / 4, (4 * np.cos(a) / d).mean()])
G = {N: green(N) for N in (60, 120, 240)}; Gx = 2 * G[240] - G[120]                                                                                     # the left-out share falls as one over N
G0, G1, G2 = Gx; M = np.full((4, 4), G2); np.fill_diagonal(M, G0); M[0, 1:] = M[1:, 0] = G1
sets = [np.array(n) for n in itertools.product(range(-3, 4), repeat=4)]
def cost(n, u): return .5 * (u * (n @ n) + n @ M @ n)                                                                            # in units of e^2 over a contact's capacitor; u is a voxel's own cost
dock = {}
for u in (0.0, 1.0, 100.0):
    z = sorted((cost(n, u), sorted(n[1:].tolist()), int(n[0])) for n in sets if n.sum() == 0 and n.any()); o = sorted((cost(n, u), sorted(n[1:].tolist()), int(n[0])) for n in sets if n.sum() == 1 and n @ n > 1)
    dock[str(u)] = dict(single=float(cost(np.array([1, 0, 0, 0]), u)), least_of_nought=[float(z[0][0]), z[0][1], z[0][2]], least_of_one=[float(o[0][0]), o[0][1], o[0][2]],
        three_docked=[float(cost(np.array([-3, 1, 1, 1]), u)), float(cost(np.array([-2, 1, 1, 1]), u)), float(cost(np.array([0, 1, 1, -2]), u))])
CD = 4 / np.sqrt(3) * EPS0 * D; LD = 4 / np.sqrt(3) * MU0 * D
R["dock"] = dict(green={str(k): v.tolist() for k, v in G.items()}, green_long=Gx.tolist(), check_1=float(4 * G0 - 4 * G1), check_2=float(4 * G1 - G0 - 3 * G2), least_eigenvalue=float(np.linalg.eigvalsh(M)[0]), sets=len(sets), dock=dock,
    unit_e2_over_C_in_electrons=float(el(E * E / CD)))

# ------------------------------------------------------------------ the circuit: values, and a voxel as a Y and as a tetrahedron
def mesh(z): Y = np.zeros((z + 1, z + 1)); Y[0, 1:] = Y[1:, 0] = -1; Y[0, 0] = z; Y[range(1, z + 1), range(1, z + 1)] = 1; return Y[1:, 1:] - np.outer(Y[1:, 0], Y[0, 1:]) / Y[0, 0]
star = [en3 for en3 in (np.linalg.eigvalsh(np.array([[np.cos(2 * np.pi * i / 3) if i == j else 0 for j in range(3)] for i in range(3)])).tolist(),)]
R["circuit"] = dict(contact_capacitor_F=CD, ring_inductor_H=LD, impedance_ohm=float(np.sqrt(LD / CD)), y_to_mesh_4=float(-mesh(4)[0, 1]), y_to_mesh_3=float(-mesh(3)[0, 1]), mesh_link_F=CD / 4, delta_link_srs_F=np.sqrt(32) * EPS0 * D / 3,
    hole_inductor_H={str(a): 2 * MU0 * a * D for a in (0.5, 0.25, 0.1)}, neck_inductor_H={str(a): MU0 * a * D / 2 for a in (0.5, 0.25, 0.1)}, contact_level_current_A_at_J1=E * C / D, flux_unit_Wb=PHI,
    three_phase_star_curvatures=star[0], hop_in_electrons=float(el(t_hop)))
R["seconds"] = time.time() - T0
json.dump(R, open(OUTFILE, "w"), indent=1, default=lambda x: x.item() if hasattr(x, "item") else str(x)); print(json.dumps(R, indent=1, default=lambda x: x.item() if hasattr(x, "item") else str(x)))
