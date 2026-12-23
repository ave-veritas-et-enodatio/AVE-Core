# What kind of law can give the big ratio: the frozen tests.
# Frozen in research/2026-12-22_what-law-gives-the-big-ratio_prereg.md (commit afd7796).
# Arithmetic, exact counts on the net, one textbook formula against its exact solution,
# exact static minimisation on closed blocks, eigenvalues of fixed matrices.
import json, math, sys, itertools
import numpy as np
import mpmath as mp
from br_dress import build, PRIM, BASE

out = {}
# ---------------- constants (frozen in the note) ----------------
ALPHA_INV = 137.035999177
al = 1.0 / ALPHA_INV
HBARC = 1.973269804e-16          # GeV m
LNODE = 3.8615926744e-13         # m
EQG = 7.3e11                     # GeV
BETA_MIN = 7.0 / 48.0
LP = 1.616255e-35                # m
MU = 206.7682827
MEC2 = 0.51099895069
MTAU, DMTAU = 1776.93, 0.09
TAU = MTAU / MEC2
d_max = HBARC / (EQG * math.sqrt(2 * BETA_MIN))
R_max = d_max / LNODE
S_min = math.log(1 / R_max)
R_pl = LP / LNODE
S_pl = math.log(1 / R_pl)
out['constants'] = dict(alpha_inv=ALPHA_INV, d_max_m=d_max, R_max=R_max, S_min=S_min,
                        widths_at_least=1 / R_max, R_planck=R_pl, S_planck=S_pl,
                        mu=MU, tau=TAU, tau_err=DMTAU / MEC2, ln_mu=math.log(MU),
                        ln_tau=math.log(TAU), step_ratio=math.log(TAU) / math.log(MU),
                        grain_level_GeV_at_bound=HBARC / d_max)

def within(x, target, tol=0.01):
    return abs(x / target - 1) <= tol

# ---------------- kind 1: many steps ----------------
bases = {'alpha': al, 'alpha/pi': al / math.pi, 'alpha/(2 pi)': al / (2 * math.pi),
         '4 pi alpha': 4 * math.pi * al}
NET = [3, 4, 6, 10, 14, 15]
k1 = {}
tried = 0
hits = []
for name, x in bases.items():
    n = math.ceil(S_min / math.log(1 / x) - 1e-12)
    k1[name] = dict(x=x, least_n=n, x_to_n=x ** n, x_to_n_minus_1=x ** (n - 1),
                    n_on_net_list=n in NET,
                    least_n_planck=math.ceil(S_pl / math.log(1 / x) - 1e-12))
    pw = {}
    for k in range(1, 16):
        tried += 1
        v = x ** (-k)
        pw[k] = v
        if within(v, MU):
            hits.append((name, k, v))
    k1[name]['nearest_to_mu'] = min(((abs(math.log(v / MU)), k, v) for k, v in pw.items()))[1:]
out['K1'] = dict(reach=k1, K1b_tried=tried, K1b_hits=hits,
                 chance_hits_expected=tried * 2 * 0.01 / math.log(100.0),
                 first_order_term='0.869 alpha hbar c/d (whole-turns result, H6)',
                 first_order_in_grain_units=0.8689 * al,
                 first_order_over_R_max=0.8689 * al / R_max)

# ---------------- kind 2: many parts ----------------
k2 = {}
tried2 = 0
hits2 = []
for q in (2, 3, 4):
    N = math.ceil(S_min / math.log(q) - 1e-12)
    k2[q] = dict(least_N=N, least_N_planck=math.ceil(S_pl / math.log(q) - 1e-12),
                 k_for_mu=math.log(MU) / math.log(q))
    for k in range(1, 16):
        tried2 += 1
        if within(q ** k, MU):
            hits2.append((q, k))
    k2[q]['nearest_powers'] = [q ** math.floor(k2[q]['k_for_mu']), q ** math.ceil(k2[q]['k_for_mu'])]
out['K2'] = dict(reach=k2, K2b_tried=tried2, K2b_hits=hits2)

# ---------------- the net: loops through a contact, and what lies on the rings through a sphere --------
B0 = build(4)
nb = B0['nb']                     # nb[s] = [(s2, T, r), ...]
def neighbours(node):
    (n, s) = node
    res = []
    for (s2, T, r) in nb[s]:
        res.append(((n[0] + T[0], n[1] + T[1], n[2] + T[2]), s2))
    return res
MAXLEN = 18
def loops_through_contact(s, j):
    start = ((0, 0, 0), s)
    first = neighbours(start)[j]
    counts = {}
    stack = [(first, [start, first])]
    path = [start, first]
    onpath = {start, first}
    def dfs(node, depth):
        for nx in neighbours(node):
            if nx == start:
                if depth >= 3:
                    counts[depth] = counts.get(depth, 0) + 1
                continue
            if nx in onpath or depth >= MAXLEN:
                continue
            onpath.add(nx)
            dfs(nx, depth + 1)
            onpath.discard(nx)
    sys.setrecursionlimit(10000)
    dfs(first, 2)
    return counts
census = {}
for s in range(4):
    for j in range(3):
        c = loops_through_contact(s, j)
        census['sphere %d contact %d' % (s, j)] = {str(k): v for k, v in sorted(c.items())}
out['loops_through_one_contact_by_length'] = census
allsame = len({json.dumps(v, sort_keys=True) for v in census.values()}) == 1
out['loops_same_for_all_contacts'] = allsame
lengths = sorted(int(k) for k in next(iter(census.values())).keys())
out['loop_lengths'] = lengths

# the rings through one sphere, from the ring lists of closed blocks of two sizes
def ring_union(L):
    Bk = build(L)
    R = Bk['R'].tocsr(); tail, head = Bk['tail'], Bk['head']
    res = {}
    rings_of = [[] for _ in range(Bk['N'])]
    for r in range(R.shape[0]):
        cols = R.indices[R.indptr[r]:R.indptr[r + 1]]
        sph = set()
        for c in cols:
            sph.add(int(tail[c])); sph.add(int(head[c]))
        for v in sph:
            rings_of[v].append((r, tuple(sorted(int(c) for c in cols)), tuple(sorted(sph))))
    v = 0
    cs = set(); ss = set()
    for (r, cols, sph) in rings_of[v]:
        cs |= set(cols); ss |= set(sph)
    # the same for one contact
    c0 = 0
    rr = [r for r in range(R.shape[0]) if c0 in R.indices[R.indptr[r]:R.indptr[r + 1]]]
    cc = set(); sc = set()
    for r in rr:
        cols = R.indices[R.indptr[r]:R.indptr[r + 1]]
        for c in cols:
            cc.add(int(c)); sc.add(int(tail[c])); sc.add(int(head[c]))
    return dict(L=L, spheres=Bk['N'], rings_through_sphere=len(rings_of[v]),
                contacts_on_them=len(cs), spheres_on_them=len(ss),
                rings_through_contact=len(rr), contacts_on_those=len(cc), spheres_on_those=len(sc))
out['K2a_counts'] = [ring_union(5), ring_union(6)]

# ---------------- kind 3a: the cusp-well formula against the exact band ----------------
mp.mp.dps = 80
def band_edges(S):
    S = mp.mpf(S)
    zc = mp.sqrt(2 * S)
    def Dp(nu, z):                  # derivative of D_nu
        return z / 2 * mp.pcfd(nu, z) - mp.pcfd(nu + 1, z)
    fD = lambda nu: mp.pcfd(nu, zc) + mp.pcfd(nu, -zc)       # value zero at the cusp (top)
    fN = lambda nu: Dp(nu, zc) - Dp(nu, -zc)                 # slope zero at the cusp (bottom)
    g = 2 / mp.sqrt(mp.pi) * mp.sqrt(S) * mp.exp(-S)
    nuD = mp.findroot(fD, (g * mp.mpf('0.5'), g * mp.mpf('1.5')), solver='secant', tol=mp.mpf(10) ** (-70))
    nuN = mp.findroot(fN, (-g * mp.mpf('0.5'), -g * mp.mpf('1.5')), solver='secant', tol=mp.mpf(10) ** (-70))
    return nuD, nuN
def hop_exact_over_hw(S):
    nuD, nuN = band_edges(S)
    return (nuD - nuN) / 4, nuD, nuN
def hop_formula_over_hw(S):
    S = mp.mpf(S)
    return mp.sqrt(S) * mp.exp(-S) / mp.sqrt(mp.pi)
k3a = []
for S in (8, 12, 16, 20, 34):
    ex, nuD, nuN = hop_exact_over_hw(S)
    fo = hop_formula_over_hw(S)
    k3a.append(dict(S=S, exact=float(ex), formula=float(fo), formula_over_exact=float(fo / ex),
                    one_minus_ratio_times_2S=float((fo / ex - 1) * 2 * S),
                    nuD=float(nuD), nuN=float(nuN), asym=float((nuD + nuN) / (nuD - nuN))))
out['K3a'] = k3a

# ---------------- kind 3b and 3g: the lone ring ----------------
def ring(n):
    S = mp.pi / (4 * mp.mpf(al) * mp.sqrt(n))
    hw = mp.sqrt(mp.mpf(n) / 32)
    ex, _, _ = hop_exact_over_hw(S)
    return dict(n=n, S=float(S), hbar_omega=float(hw), hop_formula=float(hw * hop_formula_over_hw(S)),
                hop_exact=float(hw * ex), exp_only=float(mp.exp(-S)))
r10 = ring(10)
word = 'CLEAR' if r10['hop_exact'] <= R_max / 10 else ('OVER' if r10['hop_exact'] >= 10 * R_max else 'AT THE BOUND')
out['K3b'] = dict(ring=r10, hop_over_R_max=r10['hop_exact'] / R_max, word=word,
                  grain_if_weight_were_the_hop_m=r10['hop_exact'] * LNODE,
                  grain_over_bound=r10['hop_exact'] * LNODE / d_max,
                  E_QG_predicted_GeV=EQG * d_max / (r10['hop_exact'] * LNODE),
                  exponent_short_of_S_min=S_min - r10['S'])
out['K3_reach'] = dict(c_min=al * S_min, c_planck=al * S_pl, quarter=0.25,
                       exp_minus_quarter_over_alpha=math.exp(-0.25 / al))
n1, n2, n3 = lengths[0], lengths[1], lengths[2]
rr = {n: ring(n) for n in (n1, n2, n3)}
out['K3g'] = dict(lengths=[n1, n2, n3], rings=rr,
                  ratio_21=rr[n2]['hop_exact'] / rr[n1]['hop_exact'],
                  ratio_31=rr[n3]['hop_exact'] / rr[n1]['hop_exact'],
                  mu=MU, tau=TAU,
                  holds_mu=within(rr[n2]['hop_exact'] / rr[n1]['hop_exact'], MU),
                  holds_tau=within(rr[n3]['hop_exact'] / rr[n1]['hop_exact'], TAU),
                  exp_only_ratio_21=rr[n2]['exp_only'] / rr[n1]['exp_only'],
                  exp_only_ratio_31=rr[n3]['exp_only'] / rr[n1]['exp_only'],
                  n_needed_for_mu_exp_only=(math.pi / (4 * al) / (rr[n1]['S'] - math.log(MU))) ** 2,
                  n_needed_for_tau_exp_only=(math.pi / (4 * al) / (rr[n1]['S'] - math.log(TAU))) ** 2)

# ---------------- kind 3c, 3d: slips inside the medium (exact static minimisation) ----------------
def slips(L):
    Bk = build(L)
    R = Bk['R'].toarray().astype(float)       # rings x contacts
    nr, nc = R.shape
    # projector onto the ring sums that the contact angles can reach
    U, sv, Vt = np.linalg.svd(R, full_matrices=False)
    rank = int((sv > 1e-9 * sv[0]).sum())
    Ur = U[:, :rank]
    Pdiag = (Ur ** 2).sum(axis=1)             # P_rr
    E_one = 2 * math.pi ** 2 * (1 - Pdiag)    # in units of kappa: (kappa/2)(2 pi)^2 |(1-P) e_r|^2
    # closed slip: j = R e_c for each contact c
    resid = R - Ur @ (Ur.T @ R)
    E_closed = 2 * math.pi ** 2 * (resid ** 2).sum(axis=0)
    # direct check for one ring by least squares
    j = np.zeros(nr); j[0] = 1.0
    a, *_ = np.linalg.lstsq(R, 2 * math.pi * j, rcond=None)
    E_direct = 0.5 * ((R @ a - 2 * math.pi * j) ** 2).sum()
    # is the closed slip a whole turn on that contact: R (2 pi e_c) = 2 pi j exactly
    c = 0
    jc = R[:, c].copy()
    a2 = np.zeros(nc); a2[c] = 2 * math.pi
    same = float(np.abs(R @ a2 - 2 * math.pi * jc).max())
    return dict(L=L, spheres=Bk['N'], contacts=nc, rings=nr, rank=rank, share=rank / nr,
                E_one_ring_min=float(E_one.min()), E_one_ring_max=float(E_one.max()),
                E_one_ring_direct=float(E_direct), unbounded_value=(2 * math.pi) ** 2 / 3,
                block_formula=2 * math.pi ** 2 * (1 - rank / nr),
                E_closed_max=float(E_closed.max()), rings_in_closed_slip=int(np.abs(jc).sum()),
                closed_is_whole_turn_resid=same)
out['K3cd'] = [slips(4), slips(5)]
KAPPA = 1.927746
out['K3c_in_grain_units'] = (2 * math.pi) ** 2 / 3 * KAPPA
out['K3c_in_electron_weights_at_bound'] = (2 * math.pi) ** 2 / 3 * KAPPA / R_max

# ---------------- kind 3e: the exponent for one contact's whole turn inside the medium ----------------
def s_contact(L):
    Bk = build(L)
    R = Bk['R'].toarray().astype(float)
    nr, nc = R.shape
    lam = np.linalg.eigvalsh(R.T @ R)
    lam = np.clip(lam, 0, None)
    nz = int((lam > 1e-8).sum())
    tr = float(np.sqrt(lam).sum())
    return dict(L=L, contacts=nc, nonzero=nz, nonzero_over_contacts=nz / nc, trace_sqrt=tr,
                mean_sqrt_per_contact=tr / nc, mean_sqrt_over_nonzero=tr / nz,
                diag=float(np.diag(R.T @ R).mean()), lam_max=float(lam.max()),
                S_c=math.pi / (4 * al) * tr / nc)
sc = [s_contact(6), s_contact(8)]
out['K3e'] = dict(blocks=sc, agree=abs(sc[0]['S_c'] / sc[1]['S_c'] - 1), S_min=S_min,
                  holds=bool(sc[0]['S_c'] >= S_min and sc[1]['S_c'] >= S_min and abs(sc[0]['S_c'] / sc[1]['S_c'] - 1) <= 0.01),
                  lone_ring_check=math.pi / (4 * al) * math.sqrt(10) / 10)

# ---------------- kind 3f: windings of the sphere angles ----------------
JU_needed = S_min ** 2 / 32
out['K3f'] = dict(J_over_U_needed=JU_needed, edge=1 / 6, ratio=JU_needed * 6,
                  exponent_at_edge=math.sqrt(32 / 6), exp_at_edge=math.exp(-math.sqrt(32 / 6)),
                  dlnR_dln_JU=-S_min / 2)

# ---------------- kind 4 ----------------
BETA_C = 1.0111331
alpha_c = 1 / (4 * math.pi * BETA_C)
out['K4'] = dict(closeness={str(nu): R_max ** (1 / nu) for nu in (0.5, 0.67, 1.0)},
                 alpha_c=alpha_c, alpha_c_inv=1 / alpha_c, alpha_over_alpha_c=al / alpha_c,
                 within_10_per_cent=bool(abs(al / alpha_c - 1) <= 0.1), edge_continuous=False)

# ---------------- kind 5 ----------------
C = 299792458.0; MPC = 3.0856775814913673e22; YEAR = 3.15576e7
k5 = {}
for H0 in (67.4, 73.0):
    H = H0 * 1e3 / MPC
    RH = C / H
    p = S_min / math.log(RH / d_max)
    drift = -2 * p * 0.4 * H * YEAR
    lo, hi = (-5.0 - 2 * 9.6) * 1e-15, (-5.0 + 2 * 9.6) * 1e-15
    k5[str(H0)] = dict(H_per_year=H * YEAR, R_H_m=RH, R_H_over_d_max=RH / d_max, R_H_over_lnode=RH / LNODE,
                       p_min=p, p_at_planck=S_pl / math.log(RH / LP), drift_per_year=drift, range=[lo, hi],
                       inside=bool(lo <= drift <= hi), times_outside=drift / lo)
out['K5'] = k5

# ---------------- kind 6 ----------------
out['K6'] = dict(R_planck=R_pl, under_R_max=bool(R_pl <= R_max), R_max_over_R_planck=R_max / R_pl)

json.dump(out, open('br_tests.json', 'w'), indent=1, default=float)
print(json.dumps(out, indent=1, default=float))
