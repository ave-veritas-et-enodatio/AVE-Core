"""Star of four (exchange sign) and one cell (rest state; twofold level with a pole, static and with the pole's field quantum).
Static linear algebra only. Units d = hbar = c = 1."""
import sys, json, itertools
import numpy as np, scipy.sparse as sp, scipy.linalg as sl
sys.path.insert(0, '/mnt/project-files/contact-pattern')
from cp_bloch import Cell, PRIM
C = Cell(); ALPHA = 7.2973525693e-3; R32 = np.sqrt(32.0); TWO_PI = 2*np.pi
g2 = 4*np.pi*ALPHA; kappa = 1/(R32*g2); h2r = g2/R32
out = {}
def vk(k): return kappa*np.pi**2/6 if k == 0 else kappa*(-1.0)**k/k**2

# ---------------- star of four ----------------
def shift(n, up=True):
    M = np.zeros((n, n)); 
    for a in range(n-1):
        if up: M[a+1, a] = 1
        else: M[a, a+1] = 1
    return sp.csr_matrix(M)
dn, de = 5, 5                                   # counts -1..3 (index = n+1); contact numbers -2..2 (index = e+2)
I_n = sp.identity(dn, format='csr'); I_e = sp.identity(de, format='csr')
def op(parts):
    """parts: dict slot -> matrix; slots 0..3 spheres i,j,k,l ; 4..6 contacts ij, ik, il"""
    M = None
    for s in range(7):
        A = parts.get(s, I_n if s < 4 else I_e)
        M = A if M is None else sp.kron(M, A, format='csr')
    return M
Rn, Ln, Re_, Le_ = shift(dn, True), shift(dn, False), shift(de, True), shift(de, False)
t_ij = op({0: Rn, 1: Ln, 4: Re_})               # unit from j to i
t_ki = op({2: Rn, 0: Ln, 5: Le_})               # unit from i to k
t_il = op({0: Rn, 3: Ln, 6: Re_})               # unit from l to i
def basis(ni, nj, nk, nl, e=(0, 0, 0)):
    v = np.zeros(dn**4*de**3); idx = 0
    for val, dim, off in ((ni, dn, 1), (nj, dn, 1), (nk, dn, 1), (nl, dn, 1), (e[0], de, 2), (e[1], de, 2), (e[2], de, 2)):
        idx = idx*dim + (val+off)
    v[idx] = 1; return v
psi = basis(0, 1, 0, 1)
a = t_il @ (t_ki @ (t_ij @ psi)); b = t_ij @ (t_ki @ (t_il @ psi))
# count operators to check that each hop keeps "count minus pushes" at every sphere
numn = sp.diags(np.arange(dn)-1.0); nume = sp.diags(np.arange(de)-2.0)
G = [op({0: numn}) - op({4: nume}) - op({5: nume}) - op({6: nume}), op({1: numn}) + op({4: nume}), op({2: numn}) + op({5: nume}), op({3: numn}) + op({6: nume})]
comm = max(abs((g @ t - t @ g)).max() for g in G for t in (t_ij, t_ki, t_il))
states2 = [n for n in itertools.product(range(0, 3), repeat=4) if sum(n) == 2]
en = sorted(0.5*sum(x*x for x in n) for n in states2)
out['star'] = dict(norm_a=float(np.linalg.norm(a)), norm_b=float(np.linalg.norm(b)), norm_diff=float(np.linalg.norm(a-b)), norm_sum=float(np.linalg.norm(a+b)),
                   final_matches=bool(np.allclose(a, basis(1, 0, 1, 0, (1, -1, 1)))), gauss_commutator_max=float(comm),
                   n_states_two_units=len(states2), energies_over_U=en,
                   all_commute=float(max(abs((x@y-y@x)).max() for x in (t_ij, t_ki, t_il) for y in (t_ij, t_ki, t_il))))
print('star', out['star'])

# ---------------- one cell: geometry ----------------
trip = C.cells[0]
add = lambda X, Y: tuple(int(x+y) for x, y in zip(X, Y))
contacts = {}; spheres = {}; rows = []
for (g, S) in trip:
    row = {}
    for (e, s, Rr) in C.rings[g]:
        a, b, T = C.edges[e]
        lab = (e, add(Rr, S)); ci = contacts.setdefault(lab, len(contacts))
        row[ci] = row.get(ci, 0) + s
        for sph in ((a, add(Rr, S)), (b, add(add(Rr, T), S))): spheres.setdefault(sph, len(spheres))
    rows.append(row)
nc, ns = len(contacts), len(spheres)
Rm = np.zeros((3, nc))
for r, row in enumerate(rows):
    for ci, s in row.items(): Rm[r, ci] = s
for r in (1, 2):                                 # orient rings so that each contact is passed in opposite senses
    if Rm[0] @ Rm[r] > 0: Rm[r] *= -1
ends = {}
for (e, Rr), ci in contacts.items():
    a, b, T = C.edges[e]; ends[ci] = (spheres[(a, Rr)], spheres[(b, add(Rr, T))])
deg = np.zeros(ns, int)
for ci, (i, j) in ends.items(): deg[i] += 1; deg[j] += 1
out['cell_geometry'] = dict(spheres=ns, contacts=nc, RRt=(Rm @ Rm.T).tolist(), sum_rows_max=float(np.abs(Rm.sum(axis=0)).max()),
                            degrees=sorted(deg.tolist()), rank=int(np.linalg.matrix_rank(Rm)))
print('cell geometry', out['cell_geometry'])

# ---------------- M1: empty lone cell, two ring freedoms exactly ----------------
def empty_cell(L):
    js = [(a, b) for a in range(-L, L+1) for b in range(-L, L+1)]; ix = {j: i for i, j in enumerate(js)}
    H = np.zeros((len(js), len(js)))
    for (j1, j2), i in ix.items():
        H[i, i] = 2.5*h2r*(j1*j1 + j2*j2 + (j1-j2)**2) + 3*vk(0)
        for k in range(-2*L, 2*L+1):
            if k == 0: continue
            for tgt in ((j1+k, j2), (j1, j2+k), (j1-k, j2-k)):
                m = ix.get(tgt)
                if m is not None: H[m, i] += vk(k)
    w = np.linalg.eigvalsh(H); return w[:4] - 0.0
res = {}
for L in (10, 14):
    w = empty_cell(L); res[f'L{L}'] = dict(E0=float(w[0]), E1_minus_E0=float(w[1]-w[0]), E2_minus_E0=float(w[2]-w[0]))
res['formula'] = float(np.sqrt(15/32))
out['M1'] = res; print('M1', res)

# ---------------- M2: static pole on one cell ----------------
def hop_matrix(A):
    H = np.zeros((ns, ns), complex)
    for ci, (i, j) in ends.items():
        H[j, i] += -np.exp(1j*A[ci]); H[i, j] += -np.exp(-1j*A[ci])
    return H
Phi = TWO_PI*np.array([2/3, -1/3, -1/3])
A_pole = Rm.T @ np.linalg.pinv(Rm @ Rm.T) @ Phi
ringsums = Rm @ A_pole
w_pole = np.linalg.eigvalsh(hop_matrix(A_pole)); w_free = np.linalg.eigvalsh(hop_matrix(np.zeros(nc)))
# independence of which ring holds the extra turn
w_alt = np.linalg.eigvalsh(hop_matrix(Rm.T @ np.linalg.pinv(Rm @ Rm.T) @ (TWO_PI*np.array([-1/3, 2/3, -1/3]))))
out['M2'] = dict(ringsums_over_2pi=(ringsums/TWO_PI).tolist(), levels_pole=w_pole.tolist(), levels_free=w_free.tolist(),
                 split12=float(w_pole[1]-w_pole[0]), gap13=float(w_pole[2]-w_pole[0]), free_gap12=float(w_free[1]-w_free[0]),
                 alt_maxdiff=float(np.abs(w_alt-w_pole).max()))
print('M2 pole levels', np.round(w_pole, 6)); print('M2 free levels', np.round(w_free, 6)); print({k: out['M2'][k] for k in ('split12', 'gap13', 'free_gap12', 'alt_maxdiff')})
# where the two lowest states sit
vals, vecs = np.linalg.eigh(hop_matrix(A_pole)); wts = (np.abs(vecs[:, :2])**2).sum(axis=1)
hubs = [i for i in range(ns) if deg[i] == 3]
out['M2']['weight_on_axis_spheres'] = [float(wts[h]) for h in hubs]; out['M2']['weights_all'] = np.round(wts, 5).tolist()
print('weight of the lowest pair on the two axis spheres', out['M2']['weight_on_axis_spheres'], 'sum over all', wts.sum())

# ---------------- M3: the pole's field made quantum ----------------
hw = np.sqrt(15/32); s0 = np.sqrt(hw/(2*kappa))
e1 = np.array([1, -1, 0])/np.sqrt(2); e2 = np.array([1, 1, -2])/np.sqrt(6)
x1 = s0*(e1 @ Rm)/15; x2 = s0*(e2 @ Rm)/15
out['M3_setup'] = dict(hw=float(hw), s0=float(s0), max_x=float(max(np.abs(x1).max(), np.abs(x2).max())), mean_a2=float(np.mean(x1**2 + x2**2)))
def quantum(t, N):
    a = np.diag(np.sqrt(np.arange(1, N)), 1); X = a + a.T; num = np.diag(np.arange(N, dtype=float))
    dim = ns*N*N; H = np.zeros((dim, dim), complex)
    H += np.kron(np.eye(ns), hw*(np.kron(num, np.eye(N)) + np.kron(np.eye(N), num)))
    for ci, (i, j) in ends.items():
        D = np.kron(sl.expm(1j*x1[ci]*X), sl.expm(1j*x2[ci]*X))
        P = np.zeros((ns, ns)); P[j, i] = 1
        blk = -t*np.exp(1j*A_pole[ci])*np.kron(P, D)
        H += blk + blk.conj().T
    return np.linalg.eigvalsh(H)[:6]
rows3 = []
for t in (0.005, 0.025, 1/12):
    for N in (8, 12, 16):
        w = quantum(t, N)
        rec = dict(t=t, N=N, split12_over_t=float((w[1]-w[0])/t), gap13_over_t=float((w[2]-w[0])/t), static_gap13=float(w_pole[2]-w_pole[0]),
                   rel=float(((w[2]-w[0])/t)/(w_pole[2]-w_pole[0]) - 1), E0=float(w[0]), E0_static=float(t*w_pole[0]))
        rows3.append(rec); print('M3', rec, flush=True)
out['M3'] = rows3
json.dump(out, open('cell.json', 'w'), indent=1, default=float)
