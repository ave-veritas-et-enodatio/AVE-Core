"""The electron's object defined from first principles: the frozen tests W1, W2, C1, C2, H1, H2,
B1, B2, B3, B4, M1, R1 of the note of 2026-12-23. Static only: products of fixed frames, counts on
small sets of spheres, least values of fixed tables. Nothing is stepped in time.
Usage: eobj_tests.py            (writes eobj_tests.json beside this file)"""
import json, os, itertools, math, collections
import numpy as np
from scipy.optimize import linprog, least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
out = {}
SX = np.array([[0, 1], [1, 0]], complex); SY = np.array([[0, -1j], [1j, 0]]); SZ = np.array([[1, 0], [0, -1]], complex)
I2 = np.eye(2, dtype=complex)


def Rz(t):
    c, s = math.cos(t), math.sin(t); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.0]])


def Ry(t):
    c, s = math.cos(t), math.sin(t); return np.array([[c, 0, s], [0, 1.0, 0], [-s, 0, c]])


def su2_of_small_turn(R):
    """The two-valued form, near the identity, of a turn of less than a half turn."""
    ang = math.acos(max(-1.0, min(1.0, (np.trace(R) - 1) / 2)))
    if ang < 1e-14:
        return I2.copy()
    ax = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]]) / (2 * math.sin(ang))
    return math.cos(ang / 2) * I2 - 1j * math.sin(ang / 2) * (ax[0] * SX + ax[1] * SY + ax[2] * SZ)


def so3_of_su2(U):
    S = (SX, SY, SZ)
    return np.array([[0.5 * np.trace(S[i] @ U @ S[j] @ U.conj().T).real for j in range(3)] for i in range(3)])


def U_euler(phi, th, psi):
    def ez(t): return np.array([[np.exp(-0.5j * t), 0], [0, np.exp(0.5j * t)]])
    ey = np.array([[math.cos(th / 2), -math.sin(th / 2)], [math.sin(th / 2), math.cos(th / 2)]], complex)
    return ez(phi) @ ey @ ez(psi)


def U_of_u(u1, u2):
    return np.array([[u1, -np.conj(u2)], [u2, np.conj(u1)]])


# ---------------- W1
M = 720
xs = 2 * np.pi * np.arange(M + 1) / M
w1_worst = 0.0; w1_bad = 0; w1_cases = 0; wk_bad = 0; wk_cases = 0; wk_ret = 0.0
for tilt in (30.0, 90.0, 150.0):
    th = math.radians(tilt)
    for a in range(-5, 6):
        for b in range(-5, 6):
            # reading E: frames, lifted step by step from the frames themselves
            Fs = [Rz(a * x) @ Ry(th) @ Rz(b * x) for x in xs]
            P = I2.copy()
            for k in range(M):
                P = P @ su2_of_small_turn(Fs[k].T @ Fs[k + 1])
            dev = np.abs(P - ((-1) ** (a + b)) * I2).max()
            w1_worst = max(w1_worst, dev); w1_cases += 1
            if dev > 1e-9: w1_bad += 1
            # reading K: the form itself, and the frame it stands for
            u1 = math.cos(th / 2) * np.exp(1j * a * xs); u2 = math.sin(th / 2) * np.exp(1j * b * xs)
            wk_ret = max(wk_ret, abs(u1[-1] - u1[0]), abs(u2[-1] - u2[0]))
            phis = []; psis = []
            for k in range(M + 1):
                R = so3_of_su2(U_of_u(u1[k], u2[k]))
                phis.append(math.atan2(R[1, 2], R[0, 2])); psis.append(math.atan2(R[2, 1], -R[2, 0]))
            wphi = (np.unwrap(phis)[-1] - phis[0]) / (2 * np.pi); wpsi = (np.unwrap(psis)[-1] - psis[0]) / (2 * np.pi)
            wk_cases += 1
            if abs(abs(wphi) - abs(b - a)) > 1e-6 or abs(abs(wpsi) - abs(a + b)) > 1e-6: wk_bad += 1
            if (a, b) == (2, 3) and tilt == 90.0:
                out["W1_readingK_23_direction_turns"] = round(wphi, 6); out["W1_readingK_23_twist_turns"] = round(wpsi, 6)
out.update(W1_cases=w1_cases, W1_worst_dev=w1_worst, W1_bad=w1_bad, W1_K_cases=wk_cases, W1_K_bad=wk_bad, W1_K_return_dev=wk_ret)
out["W1_holds"] = bool(w1_bad == 0 and wk_bad == 0 and wk_ret < 1e-9)

# ---------------- W2
pairs = []
for s in range(1, 12):
    for p in range(0, s // 2 + 1):
        q = s - p
        if p < q and math.gcd(p, q) == 1 and s % 2 == 1:
            pairs.append((p, q))
first = next(pq for pq in pairs if pq[0] >= 2)
out["W2_list"] = pairs[:8]; out["W2_first_pair_both_2_or_more"] = list(first); out["W2_holds"] = bool(first == (2, 3))

# ---------------- C1
def shortest(a, b):
    N = 3
    while not (abs(a) * 360.0 / N < 180.0 and abs(b) * 360.0 / N < 180.0): N += 1
    return N
out["C1_shortest_chain"] = shortest(2, 3); out["C1_holds"] = bool(shortest(2, 3) == 7)

# ---------------- C2 and the ring of ten's width
from corpus_loader import build_srs_dec  # noqa: E402
girths = {}
ring_width = None; bond = None
for L in (3, 4):
    dec = build_srs_dec(L=L); net = dec.net; V = dec.n_nodes
    adj = collections.defaultdict(set)
    for (i, j) in dec.edges: adj[i].add(j); adj[j].add(i)
    g = 10 ** 9
    for s in range(V):
        dist = {s: 0}; par = {s: -1}; dq = collections.deque([s])
        while dq:
            v = dq.popleft()
            if 2 * dist[v] + 1 >= g: break
            for w in adj[v]:
                if w not in dist:
                    dist[w] = dist[v] + 1; par[w] = v; dq.append(w)
                elif par[v] != w:
                    g = min(g, dist[v] + dist[w] + 1)
    girths[str(V)] = g
    if L == 3:
        pos = np.asarray(net.pos); box = float(net.box)
        def mi(d): return d - box * np.round(d / box)
        i, j = dec.edges[0]; bond = float(np.linalg.norm(mi(pos[i] - pos[j])))
        ring = dec.faces[0]; p = [pos[ring[0]]]
        for k in range(1, len(ring)): p.append(p[-1] + mi(pos[ring[k]] - pos[ring[k - 1]]))
        p = np.array(p); dm = max(np.linalg.norm(p[i] - p[j]) for i in range(10) for j in range(10))
        ring_width = dm / bond + 1.0
        out["ring_of_ten_members"] = len(ring)
        out["ring_of_ten_closest_non_neighbours_in_d"] = float(min(np.linalg.norm(p[i] - p[j]) for i in range(10) for j in range(10) if (i - j) % 10 not in (0, 1, 9)) / bond)
out["C2_steps_deg"] = [2 * 36.0, 3 * 36.0]; out["C2_shortest_closed_chain_on_net"] = girths
out["C2_holds"] = bool(all(v == 10 for v in girths.values()) and 108.0 < 180.0)

# ---------------- energies for H1, H2, M1
def forms(N, a, b, th, reading):
    """Two-valued forms U_0..U_{N-1} and the sign carried round the closing link."""
    x = 2 * np.pi * np.arange(N) / N
    if reading == "E":
        return [U_euler(a * xx, th, b * xx) for xx in x], (-1) ** (a + b)
    return [U_of_u(math.cos(th / 2) * np.exp(1j * a * xx), math.sin(th / 2) * np.exp(1j * b * xx)) for xx in x], 1


def energy(Us, sgn, law):
    N = len(Us); E = 0.0
    for j in range(N):
        V = Us[(j + 1) % N] * (sgn if j == N - 1 else 1)
        c = 0.5 * np.trace(Us[j].conj().T @ V).real
        E += (1 - c) if law == "two-valued" else 2 * (1 - c * c)
    return E


def turn(eps):
    n = np.linalg.norm(eps)
    if n < 1e-300: return I2.copy()
    ax = eps / n
    return math.cos(n / 2) * I2 - 1j * math.sin(n / 2) * (ax[0] * SX + ax[1] * SY + ax[2] * SZ)


def grad_hess(f, n, h=2e-4):
    x0 = np.zeros(n); f0 = f(x0); g = np.zeros(n); H = np.zeros((n, n))
    fp = np.zeros(n); fm = np.zeros(n)
    for i in range(n):
        e = np.zeros(n); e[i] = h; fp[i] = f(e); fm[i] = f(-e)
        g[i] = (fp[i] - fm[i]) / (2 * h); H[i, i] = (fp[i] - 2 * f0 + fm[i]) / h ** 2
    for i in range(n):
        for j in range(i + 1, n):
            e = np.zeros(n); e[i] = h; e[j] = h; fpp = f(e)
            e[j] = -h; fpm = f(e)
            e[i] = -h; fmm = f(e)
            e[j] = h; fmp = f(e)
            H[i, j] = H[j, i] = (fpp - fpm - fmp + fmm) / (4 * h ** 2)
    return f0, g, H


def least_outside(H, zero_dirs):
    Z = np.array(zero_dirs, float).T
    q, r = np.linalg.qr(Z); rank = int((np.abs(np.diag(r)) > 1e-9).sum())
    u, s, vt = np.linalg.svd(Z, full_matrices=True); rank = int((s > 1e-9).sum())
    comp = u[:, rank:]
    w = np.linalg.eigvalsh(comp.T @ H @ comp)
    return float(w[0]), rank, [float(v) for v in w[:4]]


H1 = {}
N = 10; th = math.pi / 2
for reading in ("E", "K"):
    for law in ("frame", "two-valued"):
        U0, sgn = forms(N, 2, 3, th, reading)
        def f(e, U0=U0, sgn=sgn, law=law):
            return energy([U0[j] @ turn(e[3 * j:3 * j + 3]) for j in range(N)], sgn, law)
        E0, g, H = grad_hess(f, 3 * N)
        Rs = [so3_of_su2(U) for U in U0]
        zd = []
        for k in range(3):
            v = np.zeros(3 * N)
            for j in range(N): v[3 * j + k] = 1.0
            zd.append(v)
        for k in range(3):
            gk = np.zeros(3); gk[k] = 1.0; v = np.zeros(3 * N)
            for j in range(N): v[3 * j:3 * j + 3] = Rs[j].T @ gk
            zd.append(v)
        lo, rank, lows = least_outside(H, zd)
        sym_check = max(float(np.abs(H @ z).max()) for z in zd) if np.abs(g).max() < 1e-6 else None
        H1[f"{reading}/{law}"] = dict(energy=E0, energy_per_link=E0 / N, largest_first_difference=float(np.abs(g).max()),
                                      least_second_difference=lo, free_motions_taken_out=rank, lowest_four=lows,
                                      free_motion_check=sym_check,
                                      pushed=bool(np.abs(g).max() > 1e-6), negative=bool(lo < -1e-6),
                                      not_a_minimum=bool(np.abs(g).max() > 1e-6 or lo < -1e-6))
out["H1"] = H1; out["H1_holds"] = bool(all(v["not_a_minimum"] for v in H1.values()))


def restricted(N, a, b, reading, law):
    th = math.pi / 2
    x = 2 * np.pi * np.arange(N) / N
    sgn = (-1) ** (a + b) if reading == "E" else 1
    def f(e):
        d1 = e[:N]; d2 = e[N:]
        if reading == "E":
            Us = [U_euler(a * x[j] + d1[j], th, b * x[j] + d2[j]) for j in range(N)]
        else:
            Us = [U_of_u(math.cos(th / 2) * np.exp(1j * (a * x[j] + d1[j])), math.sin(th / 2) * np.exp(1j * (b * x[j] + d2[j]))) for j in range(N)]
        return energy(Us, sgn, law)
    E0, g, H = grad_hess(f, 2 * N)
    z1 = np.r_[np.ones(N), np.zeros(N)]; z2 = np.r_[np.zeros(N), np.ones(N)]
    lo, rank, lows = least_outside(H, [z1, z2])
    return E0, float(np.abs(g).max()), lo


H2 = {}; H2_first = {}
for reading in ("E", "K"):
    for law in ("frame", "two-valued"):
        row = {}
        for N in range(7, 15):
            E0, gm, lo = restricted(N, 2, 3, reading, law)
            row[str(N)] = dict(energy=E0, largest_first_difference=gm, least_second_difference=lo)
        H2[f"{reading}/{law}"] = row
        ok = [int(n) for n, v in row.items() if v["least_second_difference"] > 1e-6 and v["largest_first_difference"] < 1e-6]
        H2_first[f"{reading}/{law}"] = min(ok) if ok else None
        H2[f"{reading}/{law}"]["rings_above_mark"] = sorted(ok)
out["H2"] = H2; out["H2_smallest_ring_above_mark"] = H2_first

# ---------------- M1
mp = [(p, q) for (p, q) in pairs if p >= 2 and p + q <= 9]
M1 = {}; worst = 0.0; near = []
for reading in ("E", "K"):
    for law in ("frame", "two-valued"):
        tab = {}
        for N in range(7, 15):
            U, s = forms(N, 2, 3, math.pi / 2, reading); e23 = energy(U, s, law)
            for (p, q) in mp:
                if (p, q) == (2, 3) or not (q * 360.0 / N < 180.0): continue
                U, s = forms(N, p, q, math.pi / 2, reading); r = energy(U, s, law) / e23
                tab[f"({p},{q}) on {N}"] = r; worst = max(worst, r)
                for target in (206.768, 3477.2):
                    if abs(r / target - 1) < 1e-3: near.append([reading, law, p, q, N, r])
        M1[f"{reading}/{law}"] = tab
out["M1_pairs"] = [list(x) for x in mp]; out["M1"] = M1; out["M1_largest_ratio"] = worst; out["M1_within_0p1pc_of_a_target"] = near

# ---------------- B: cages
def fixes(dirs, tol=1e-9):
    """True when no direction of motion has every contact behind it or level with it."""
    n = np.asarray(dirs, float); best = 1e9
    for k in range(3):
        for s in (1.0, -1.0):
            c = [0, 0, 0, 1.0]
            A = np.c_[n, -np.ones(len(n))]; b = np.zeros(len(n))
            Aeq = np.zeros((1, 4)); Aeq[0, k] = 1.0
            r = linprog(c, A_ub=A, b_ub=b, A_eq=Aeq, b_eq=[s], bounds=[(-1, 1)] * 3 + [(None, None)], method="highs")
            best = min(best, r.fun)
    return bool(best > tol), float(best)


tet = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float) / math.sqrt(3)
ok4, m4 = fixes(tet)
three_fix = 0
rng = np.random.default_rng(20261223)
for t in range(2000):
    v = rng.normal(size=(3, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
    if fixes(v)[0]: three_fix += 1
tri = [fixes(np.delete(tet, k, axis=0))[0] for k in range(4)]
dmin = min(np.linalg.norm(tet[i] - tet[j]) for i in range(4) for j in range(i + 1, 4))
out["B1"] = dict(four_fix=ok4, four_margin=m4, three_of_the_four_fix=tri, random_triples_tried=2000, random_triples_that_fix=three_fix,
                 centres_apart_in_d=float(dmin), touching_pairs_among_the_four=int(sum(abs(np.linalg.norm(tet[i] - tet[j]) - 1) < 1e-9 for i in range(4) for j in range(i + 1, 4))))
out["B1_holds"] = bool(ok4 and not any(tri) and three_fix == 0 and abs(dmin - math.sqrt(8 / 3)) < 1e-12 and out["B1"]["touching_pairs_among_the_four"] == 0)

# twelve round one
co = np.array([p for p in itertools.product((-1, 0, 1), repeat=3) if sum(abs(c) for c in p) == 2], float) / math.sqrt(2)
edges12 = [(i, j) for i in range(12) for j in range(i + 1, 12) if abs(np.linalg.norm(co[i] - co[j]) - 1) < 1e-9]
adj12 = collections.defaultdict(set)
for i, j in edges12: adj12[i].add(j); adj12[j].add(i)
cyc = collections.Counter(); chordless = collections.Counter()
def dfs(start, v, path, inpath):
    for w in adj12[v]:
        if w == start and len(path) >= 3:
            if path[1] < path[-1]:
                cyc[len(path)] += 1
                S = set(path); ne = sum(1 for (i, j) in edges12 if i in S and j in S)
                if ne == len(path): chordless[len(path)] += 1
        elif w > start and w not in inpath:
            inpath.add(w); path.append(w); dfs(start, w, path, inpath); path.pop(); inpath.discard(w)
for s in range(12): dfs(s, s, [s], {s})
ok12, m12 = fixes(co)
out["B2"] = dict(spheres=len(co), contacts=len(edges12), contacts_per_sphere=sorted(set(len(adj12[i]) for i in range(12))),
                 closed_chains_by_length={str(k): cyc[k] for k in sorted(cyc)}, chains_touching_only_neighbours_by_length={str(k): chordless[k] for k in sorted(chordless)},
                 longest_chain_touching_only_neighbours=max(chordless) if chordless else None, fixes_inner=ok12, margin=m12)
out["B2_holds"] = bool(len(co) == 12 and len(edges12) == 24 and all(cyc[k] > 0 for k in range(7, 13)))

# eight round one: zigzag
lam = math.acos(math.sqrt(1.5 / (1 + math.cos(math.pi / 4))))
zz = np.array([[math.cos(lam) * math.cos(j * math.pi / 4), math.cos(lam) * math.sin(j * math.pi / 4), math.sin(lam) * (1 if j % 2 == 0 else -1)] for j in range(8)])
nb = [float(np.linalg.norm(zz[j] - zz[(j + 1) % 8])) for j in range(8)]
others = [float(np.linalg.norm(zz[i] - zz[j])) for i in range(8) for j in range(i + 1, 8) if (i - j) % 8 not in (1, 7)]
ok8, m8 = fixes(zz)
out["B3"] = dict(latitude_deg=math.degrees(lam), neighbour_distances_min_max=[min(nb), max(nb)], nearest_other_pair_in_d=min(others),
                 nearest_other_pair_angle_deg=math.degrees(2 * math.asin(min(others) / 2)), fixes_inner=ok8, margin=m8)
out["B3_holds"] = bool(max(abs(np.array(nb) - 1)) < 1e-9 and min(others) >= 1 - 1e-9 and ok8)

# seven round one: search
def pts(a):
    a = a.reshape(7, 2); return np.c_[np.sin(a[:, 0]) * np.cos(a[:, 1]), np.sin(a[:, 0]) * np.sin(a[:, 1]), np.cos(a[:, 0])]
nonadj = [(i, j) for i in range(7) for j in range(i + 1, 7) if (i - j) % 7 not in (1, 6)]
def resid(a):
    p = pts(a)
    r = [np.linalg.norm(p[j] - p[(j + 1) % 7]) - 1 for j in range(7)]
    r += [max(0.0, 1.0 - np.linalg.norm(p[i] - p[j])) for (i, j) in nonadj]
    return np.array(r)
found = []; tried = 2000
for t in range(tried):
    a0 = np.c_[np.arccos(rng.uniform(-1, 1, 7)), rng.uniform(0, 2 * np.pi, 7)].ravel()
    r = least_squares(resid, a0, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=400)
    p = pts(r.x)
    nbd = max(abs(np.linalg.norm(p[j] - p[(j + 1) % 7]) - 1) for j in range(7))
    oth = min(np.linalg.norm(p[i] - p[j]) for (i, j) in nonadj)
    if nbd < 1e-9 and oth >= 1 - 1e-6:
        fx, mg = fixes(p); found.append((mg, fx, oth, p.tolist()))
B4 = dict(starts=tried, arrangements_found=len(found))
if found:
    found.sort(key=lambda t: -t[0])
    B4.update(that_fix_the_inner_sphere=int(sum(1 for f in found if f[1])), largest_margin=found[0][0], its_nearest_other_pair_in_d=found[0][2],
              its_points=found[0][3], smallest_margin=found[-1][0])
out["B4"] = B4

# ---------------- R1
d_max = 5e-28; l_node = 3.8615926744e-13
widths = {"ring of ten on the net": ring_width, "free ring of seven": 2 * 0.5 / math.sin(math.pi / 7) + 1, "eight round one": 3.0, "twelve round one": 3.0, "four round one": 3.0}
wd = max(widths.values())
out["R1"] = dict(widths_in_grains=widths, widest_in_grains=wd, widest_in_m_at_largest_grain=wd * d_max,
                 scattering_figure_over_width=1e-18 / (wd * d_max), l_node_over_width=l_node / (wd * d_max), bond_in_net_units=bond)

json.dump(out, open(os.path.join(HERE, "eobj_tests.json"), "w"), indent=1)
for k in ("W1_holds", "W2_holds", "C1_holds", "C2_holds", "H1_holds", "B1_holds", "B2_holds", "B3_holds"):
    print(k, out[k])
print("H1", json.dumps(out["H1"], indent=0)[:1800])
print("H2 first", out["H2_smallest_ring_above_mark"])
print("B2", out["B2"]); print("B3", out["B3"]); print("B4", {k: v for k, v in out["B4"].items() if k != "its_points"})
print("M1 largest", out["M1_largest_ratio"], out["M1_within_0p1pc_of_a_target"]); print("R1", out["R1"])
print("W1", out["W1_cases"], out["W1_worst_dev"], out["W1_K_bad"], out.get("W1_readingK_23_direction_turns"), out.get("W1_readingK_23_twist_turns"))
print("C2", out["C2_shortest_closed_chain_on_net"], out["ring_of_ten_closest_non_neighbours_in_d"])
