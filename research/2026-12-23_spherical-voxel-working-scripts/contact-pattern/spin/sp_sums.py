"""Spin one-half in two places, on the one-number-per-contact medium on the srs net.
Place 1: one sphere unit hopping on a finite block of whole cells in the fixed field of one cell unit.
Place 2: the moving unit's two-part waves at the zone corner P.
Static linear algebra only: one least-squares solve and one eigenvalue problem per block,
four-by-four matrices at sampled wave vectors. Units d = t = hbar = 1."""
import os, sys, json, collections, itertools
import numpy as np
from cp_bloch import Cell, PRIM, PINV, A_CUBE
C = Cell(); TWO_PI = 2 * np.pi
out = {}

# ---------------- geometry from labels (as in the lock's field script) ----------------
def ring_labels(g):
    pts = set()
    for (e, s, R) in C.rings[g]:
        a, b, T = C.edges[e]
        pts.add((a, tuple(R))); pts.add((b, tuple(int(x + y) for x, y in zip(R, T))))
    return pts
def lab_pos(lab):
    a, R = lab
    return C.bpos[a] + np.array(R) @ PRIM
cell_ctr = []
for trip in C.cells:
    pts = set()
    for (g, S) in trip:
        for (a, R) in ring_labels(g): pts.add((a, tuple(int(x + y) for x, y in zip(R, S))))
    assert len(pts) == 14
    cell_ctr.append(np.mean([lab_pos(l) for l in pts], axis=0))
cell_ctr = np.array(cell_ctr)
k0 = np.array([0.123, 0.456, 0.789]); M0 = C.d2(k0)
ENT = []                                   # (cell, ring, shift S, sign)
for c, trip in enumerate(C.cells):
    for (g, S) in trip:
        ph0 = np.exp(1j * (k0 @ (np.array(S) @ PRIM)))
        ENT.append((c, g, tuple(S), float(np.round(np.real(M0[c, g] / ph0)))))
eps = {0: 1.0}; todo = [0]
while todo:
    c = todo.pop()
    for (cc, g, S, s) in ENT:
        if cc != c: continue
        for (c2, g2, S2, s2) in ENT:
            if g2 == g and (c2, S2) != (c, S):
                want = -eps[c] * s * s2
                if c2 in eps: assert eps[c2] == want
                else: eps[c2] = want; todo.append(c2)
ENT = [(c, g, S, s * eps[c]) for (c, g, S, s) in ENT]
add = lambda X, Y: tuple(int(x + y) for x, y in zip(X, Y))

# ---------------- place 1: block of whole cells ----------------
def block(Rad):
    n = int(np.ceil(Rad / 2.0)) + 3
    ctr0 = cell_ctr[0]
    cells = []
    for U in itertools.product(range(-n, n + 1), repeat=3):
        sh = np.array(U) @ PRIM
        for c in range(4):
            if np.linalg.norm(cell_ctr[c] + sh - ctr0) <= Rad + 1e-9: cells.append((c, U))
    cidx = {x: i for i, x in enumerate(cells)}
    ridx = {}; rows2 = []                     # cells x rings
    for ci, (c, U) in enumerate(cells):
        for (cc, g, S, s) in ENT:
            if cc != c: continue
            key = (g, add(S, U))
            if key not in ridx: ridx[key] = len(ridx)
            rows2.append((ci, ridx[key], s))
    eidx = {}; vidx = {}; rows1 = []          # rings x contacts
    for (g, S), ri in ridx.items():
        for (e, s, R) in C.rings[g]:
            key = (e, add(R, S))
            if key not in eidx: eidx[key] = len(eidx)
            rows1.append((ri, eidx[key], s))
    ends = []
    for (e, R), ei in sorted(eidx.items(), key=lambda kv: kv[1]):
        a, b, T = C.edges[e]
        la = (a, tuple(R)); lb = (b, add(R, T))
        for l in (la, lb):
            if l not in vidx: vidx[l] = len(vidx)
        ends.append((vidx[la], vidx[lb]))
    nc, nr, ne, nv = len(cells), len(ridx), len(eidx), len(vidx)
    D2 = np.zeros((nc, nr)); D1 = np.zeros((nr, ne))
    for (i, j, s) in rows2: D2[i, j] += s
    for (i, j, s) in rows1: D1[i, j] += s
    assert np.abs(D2 @ D1).max() < 1e-12
    # the string: from the middle cell to the edge of the block, along a chain of cells
    c0 = cidx[(0, (0, 0, 0))]
    holders = collections.defaultdict(list)
    for (i, j, s) in rows2: holders[j].append((i, s))
    ringsof = collections.defaultdict(list)
    for (i, j, s) in rows2: ringsof[i].append((j, s))
    par = {c0: None}; queue = [c0]; end = None; skip = int(os.environ.get("SKIP_EXITS", "0"))
    while queue and end is None:
        ci = queue.pop(0)
        for (rj, s) in ringsof[ci]:
            if len(holders[rj]) == 1:
                if skip > 0: skip -= 1; continue        # check only: lead the string out somewhere else
                end = (ci, rj, s); break
            for (cj, s2) in holders[rj]:
                if cj != ci and cj not in par: par[cj] = (ci, rj); queue.append(cj)
    nstr = np.zeros(nr)
    ci, rj, s = end; nstr[rj] = s
    while par[ci] is not None:
        pi, rj = par[ci]
        nstr[rj] = [s for (r, s) in ringsof[pi] if r == rj][0]
        ci = pi
    m = D2 @ nstr
    assert abs(m[c0] - 1) < 1e-12 and np.abs(np.delete(m, c0)).max() < 1e-12
    return dict(D1=D1, D2=D2, nstr=nstr, ends=ends, c0=c0, ringsof=ringsof, n=(nc, nr, ne, nv),
                vpos=np.array([lab_pos(l) for l, _ in sorted(vidx.items(), key=lambda kv: kv[1])]))

def levels(B, a):
    nv = B["n"][3]; H = np.zeros((nv, nv), complex)
    for ei, (i, j) in enumerate(B["ends"]):
        H[j, i] += -np.exp(1j * a[ei]); H[i, j] += -np.exp(-1j * a[ei])
    return np.linalg.eigvalsh(H)

def groups(w, tol):
    g = [[w[0]]]
    for x in w[1:]:
        if x - g[-1][-1] < tol: g[-1].append(x)
        else: g.append([x])
    return g

out["place1"] = {}
radii = [float(x) for x in sys.argv[1:]] or [4.0, 6.0, 8.0]
for Rad in radii:
    B = block(Rad); nc, nr, ne, nv = B["n"]
    D1 = B["D1"]
    rank = int(np.linalg.matrix_rank(D1))
    a, *_ = np.linalg.lstsq(D1, TWO_PI * B["nstr"], rcond=None)
    tau = D1 @ a - TWO_PI * B["nstr"]                      # the pole's lines, ring by ring
    own = [(s * tau[rj]) / TWO_PI for (rj, s) in B["ringsof"][B["c0"]]]
    div = B["D2"] @ tau / TWO_PI
    w1 = levels(B, a); w0 = levels(B, np.zeros(ne))
    res = dict(cells=nc, rings=nr, contacts=ne, spheres=nv, rank_ring_matrix=rank,
               independent_closed_paths=ne - nv + 1,
               own_rings_turns=own, own_rings_dev_from_third=float(max(abs(abs(x) - 1 / 3) for x in own)),
               lines_out_of_middle_cell_turns=float(div[B["c0"]]),
               lines_out_of_other_cells_max=float(np.abs(np.delete(div, B["c0"])).max()),
               field_energy_over_kappa=float(0.5 * tau @ tau),
               lowest12_with_pole=[float(x) for x in w1[:12]], lowest12_no_pole=[float(x) for x in w0[:12]],
               split_lowest_pair_with_pole=float(w1[1] - w1[0]), next_gap_with_pole=float(w1[2] - w1[1]),
               gap_no_pole=float(w0[1] - w0[0]),
               lowest_with_pole_minus_free_bottom=float(w1[0] + 3), lowest_no_pole_minus_free_bottom=float(w0[0] + 3),
               group_sizes_with_pole=[len(g) for g in groups(list(w1[:14]), 0.25 * (w1[2] - w1[1]))][:4],
               group_sizes_no_pole=[len(g) for g in groups(list(w0[:11]), 0.25 * (w0[1] - w0[0]))][:4])
    g1 = groups(list(w1[:14]), 0.25 * (w1[2] - w1[1])); g0 = groups(list(w0[:11]), 0.25 * (w0[1] - w0[0]))
    res["height_ratio_second_to_first_with_pole"] = float((np.mean(g1[1]) + 3) / (np.mean(g1[0]) + 3))
    res["height_ratio_second_to_first_no_pole"] = float((np.mean(g0[1]) + 3) / (np.mean(g0[0]) + 3))
    out["place1"][f"R={Rad:g}"] = res
    print(f"block R={Rad:g} done", file=sys.stderr)

# ---------------- place 2: the two-part waves at P ----------------
SIG = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]], complex), np.array([[1, 0], [0, -1]], complex)]
def Amat(k):
    A = np.zeros((4, 4), complex); dA = np.zeros((3, 4, 4), complex)
    for (a, b, T) in C.edges:
        v = np.array(T) @ PRIM; ph = np.exp(1j * (k @ v))
        A[a, b] += ph; A[b, a] += np.conj(ph)
        for i in range(3):
            dA[i][a, b] += 1j * v[i] * ph; dA[i][b, a] += -1j * v[i] * np.conj(ph)
    return A, dA
def Hpos(k):
    """hop matrix -A with true positions in the phases, and its three derivatives"""
    H = np.zeros((4, 4), complex); dH = np.zeros((3, 4, 4), complex)
    for (a, b, T), v in zip(C.edges, C.evec):
        ph = np.exp(1j * (k @ v))
        H[a, b] += -ph; H[b, a] += -np.conj(ph)
        for i in range(3):
            dH[i][a, b] += -1j * v[i] * ph; dH[i][b, a] += 1j * v[i] * np.conj(ph)
    return H, dH
P = (np.pi / A_CUBE) * np.array([1.0, 1.0, 1.0]); Hpt = (TWO_PI / A_CUBE) * np.array([1.0, 0.0, 0.0])
pts = {"P": P, "-P": -P, "zone centre": np.zeros(3), "H": Hpt}
out["levels"] = {name: [float(x) for x in np.linalg.eigvalsh(Amat(k)[0])] for name, k in pts.items()}

def first_order(k, lev):
    A, dA = Amat(k); w, V = np.linalg.eigh(A)
    sel = np.where(np.abs(w - lev) < 1e-8)[0]; assert len(sel) == 2
    U = V[:, sel]
    M = np.zeros((3, 3)); c = np.zeros(3)
    for i in range(3):
        h = U.conj().T @ dA[i] @ U
        c[i] = np.real(np.trace(h)) / 2
        for j in range(3): M[i, j] = np.real(np.trace(SIG[j] @ h)) / 2
    return M, c
out["W1_W2"] = {}
for name in ("P", "-P"):
    for lev in (np.sqrt(3), -np.sqrt(3)):
        M, c = first_order(pts[name], lev)
        v2 = np.trace(M @ M.T) / 3
        out["W1_W2"][f"{name}, level {lev:+.4f}"] = dict(
            speed=float(np.sqrt(v2)), MMt_dev=float(np.abs(M @ M.T - v2 * np.eye(3)).max()),
            common_slope=float(np.abs(c).max()), det_over_v3=float(np.linalg.det(M) / v2 ** 1.5))

def turning(k0, band, rad=0.05, nth=48, nph=96, mat=None):
    """flux of the band's curvature out of a small sphere, over 2 pi (product of overlaps round each mesh cell)"""
    f = (lambda k: Amat(k)[0]) if mat is None else mat
    th = np.linspace(0, np.pi, nth + 1); ph = np.linspace(0, TWO_PI, nph + 1)
    u = np.zeros((nth + 1, nph, 4 if mat is None else 2), complex)
    for i, t in enumerate(th):
        for j in range(nph):
            q = rad * np.array([np.sin(t) * np.cos(ph[j]), np.sin(t) * np.sin(ph[j]), np.cos(t)])
            w, V = np.linalg.eigh(f(k0 + q)); u[i, j] = V[:, band]
    tot = 0.0
    for i in range(nth):
        for j in range(nph):
            j2 = (j + 1) % nph
            z = (np.vdot(u[i, j], u[i + 1, j]) * np.vdot(u[i + 1, j], u[i + 1, j2])
                 * np.vdot(u[i + 1, j2], u[i, j2]) * np.vdot(u[i, j2], u[i, j]))
            tot += np.angle(z)
    return tot / TWO_PI
weyl = lambda k: sum(k[i] * SIG[i] for i in range(3))
out["turning_convention_check_upper_branch_of_sigma_dot_q"] = float(turning(np.zeros(3), 1, mat=weyl))
out["turning"] = {}
for name, k in pts.items():
    w = np.linalg.eigvalsh(Amat(k)[0])
    out["turning"][name] = {f"branch {b + 1} (level at the point {w[b]:+.4f})": float(turning(k, b)) for b in range(4)}

# the net's own motions
ROTS = []
for perm in itertools.permutations(range(3)):
    for sg in itertools.product((1, -1), repeat=3):
        R = np.zeros((3, 3))
        for i in range(3): R[i, perm[i]] = sg[i]
        if abs(np.linalg.det(R) - 1) < 1e-9: ROTS.append(R)
def is_lat(v):
    c = v @ PINV
    return np.abs(c - np.round(c)).max() < 1e-6
OPS = []
for R in ROTS:
    for b0 in range(4):
        tau = C.bpos[b0] - R @ C.bpos[0]
        perm = []; delta = []
        for a in range(4):
            x = R @ C.bpos[a] + tau
            hit = [b for b in range(4) if is_lat(x - C.bpos[b])]
            if len(hit) != 1: break
            perm.append(hit[0]); delta.append(x - C.bpos[hit[0]])
        else:
            if sorted(perm) == [0, 1, 2, 3]: OPS.append((R, tau, perm, np.array(delta)))
out["motions_of_the_net_found"] = len(OPS)
def Uop(op, k):
    R, tau, perm, delta = op
    U = np.zeros((4, 4), complex); Rk = R @ k
    for a in range(4): U[perm[a], a] = np.exp(-1j * (Rk @ delta[a]))
    return U
def keeps(op, k): return is_lat_rec((op[0] @ k) - k)
BREC = TWO_PI * PINV.T
def is_lat_rec(g):
    c = g @ np.linalg.inv(BREC)
    return np.abs(c - np.round(c)).max() < 1e-6
def find(R): return [op for op in OPS if np.abs(op[0] - R).max() < 1e-9]
C2x = find(np.diag([1.0, -1, -1])); C2y = find(np.diag([-1.0, 1, -1])); C2z = find(np.diag([-1.0, -1, 1]))
C3 = find(np.array([[0.0, 0, 1], [1, 0, 0], [0, 1, 0]]))
out["half_turns_found"] = dict(x=len(C2x), y=len(C2y), z=len(C2z), third_turn_111=len(C3))
out["W3"] = {}
for name in ("P", "H", "zone centre"):
    k = pts[name]; A = Amat(k)[0]
    little = [op for op in OPS if keeps(op, k)]
    comm_err = max(float(np.abs(Uop(op, k) @ A - A @ Uop(op, k)).max()) for op in little)
    Ux, Uy = Uop(C2x[0], k), Uop(C2y[0], k)
    assert keeps(C2x[0], k) and keeps(C2y[0], k)
    W = Ux @ Uy @ np.linalg.inv(Ux) @ np.linalg.inv(Uy)
    w, V = np.linalg.eigh(A)
    per = {}
    for lev in sorted(set(np.round(w, 8))):
        sel = np.where(np.abs(w - lev) < 1e-7)[0]; Usub = V[:, sel]
        Wsub = Usub.conj().T @ W @ Usub
        f = Wsub[0, 0]
        per[f"level {lev:+.4f} ({len(sel)}-fold)"] = dict(factor_real=float(f.real), factor_imag=float(f.imag),
            dev_from_multiple_of_unit=float(np.abs(Wsub - f * np.eye(len(sel))).max()))
    # the third-turn: its cube on each level, and the step the two half-turns differ by
    U3 = Uop(C3[0], k) if keeps(C3[0], k) else None
    cube = None
    if U3 is not None:
        W3 = U3 @ U3 @ U3
        cube = [complex(W3[0, 0]).real, complex(W3[0, 0]).imag, float(np.abs(W3 - W3[0, 0] * np.eye(4)).max())]
    out["W3"][name] = dict(motions_that_keep_the_point=len(little), max_dev_motion_vs_neighbour_matrix=comm_err,
                           order_factor=per, third_turn_cubed=cube)
# the lattice step by which "x then y" and "y then x" differ
def compose(g1, g2):                                   # x -> R1 (R2 x + t2) + t1
    return g1[0] @ g2[0], g1[0] @ g2[1] + g1[1]
def inv(g): Ri = g[0].T; return Ri, -Ri @ g[1]
gx, gy = (C2x[0][0], C2x[0][1]), (C2y[0][0], C2y[0][1])
gc = compose(compose(gx, gy), compose(inv(gx), inv(gy)))
out["step_between_the_two_orders_over_cube_side"] = [float(x) for x in gc[1] / A_CUBE]
out["step_rotation_is_identity"] = bool(np.abs(gc[0] - np.eye(3)).max() < 1e-12)
out["phase_of_that_step_at_P_over_pi"] = float((P @ gc[1]) / np.pi)

# moment of the two-part wave from its circulating flow (formula of Xiao, Chang and Niu)
def moment(k, n):
    H, dH = Hpos(k); w, V = np.linalg.eigh(H)
    vm = [V.conj().T @ dH[i] @ V for i in range(3)]
    m = np.zeros(3)
    for l, (i, j) in enumerate(((1, 2), (2, 0), (0, 1))):
        X = sum(vm[i][n, mm] * vm[j][mm, n] / (w[n] - w[mm]) for mm in range(4) if mm != n)
        m[l] = -np.imag(X)
    return m, w
vP = float(np.sqrt(2 / 3)); out["W4"] = {}
for qmag in (0.01, 0.001):
    for dname, dvec in (("[100]", [1, 0, 0]), ("[110]", [1, 1, 0]), ("[111]", [1, 1, 1])):
        qh = np.array(dvec, float); qh /= np.linalg.norm(qh)
        for lev, pair in (("+root3", (0, 1)), ("-root3", (2, 3))):     # energies are -eps: ascending order of H
            for n in pair:
                m, w = moment(P + qmag * qh, n)
                out["W4"][f"offset {qmag} along {dname}, level {lev}, energy {w[n]:+.5f}"] = dict(
                    size_times_2q_over_ev=float(np.linalg.norm(m) * 2 * qmag / vP),
                    along_offset=float((m @ qh) / np.linalg.norm(m)))
out["speeds"] = dict(v_at_P=vP, hop_for_v_equal_c_in_hbar_c_over_d=float(1 / vP),
                     fastest_wave_of_the_unit_then_over_c=float(np.sqrt(8 / 3) / vP),
                     crossings_above_lowest_level_in_hops=[float(3 - np.sqrt(3)), float(3 + np.sqrt(3))])
json.dump(out, open("sums.json", "w"), indent=1)
print(json.dumps(out, indent=1))
