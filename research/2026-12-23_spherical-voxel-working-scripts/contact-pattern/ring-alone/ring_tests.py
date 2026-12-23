# A ring that can slip alone (prereg frozen at 262e501, 2026-12-23).
# Exact static energies, eigenvalues of fixed tables and whole-number determinants.
# Nothing is stepped in time.
import sys, json, math, itertools, random, time
import numpy as np
from math import gcd
from scipy.linalg import qr
sys.path.insert(0, '/tmp/calc/eom')
from br_dress import build

AL = 1/137.035999177
KAP = 1/(16*math.sqrt(2)*math.pi*AL)          # kappa in hbar c/d
PRE = math.pi/(4*AL)                           # pi/(4 alpha)
E0 = 2*math.pi**2                              # static energy in kappa = E0 * v^T(1-P)v
LN = 3.8615926744e-13; DMAX = 5.005185881691625e-28
RMAX = DMAX/LN; SMIN = -math.log(RMAX)
TOL = 1e-9
out = {'constants': dict(alpha_inv=1/AL, kappa=KAP, pre=PRE, R_max=RMAX, S_min=SMIN,
                         S_over=SMIN-math.log(100), S_clear=SMIN+math.log(100))}
T0 = time.time()
def log(*a): print('[%6.1fs]' % (time.time()-T0), *a, flush=True)

def tables(L):
    b = build(L)
    K = np.asarray(b['R'].todense(), dtype=float)
    return dict(L=L, N=b['N'], K=K, tail=np.array(b['tail']), head=np.array(b['head']))

def spec(Kp):
    """eigen-decomposition of Kp Kp^T: projector P, (KK^T)^(+1/2), rank"""
    M = Kp @ Kp.T
    w, V = np.linalg.eigh(M)
    pos = w > TOL
    Vp = V[:, pos]
    P = Vp @ Vp.T
    Mih = (Vp / np.sqrt(w[pos])) @ Vp.T
    return P, Mih, int(pos.sum())

def word(S):
    return 'OVER' if S <= out['constants']['S_over'] else ('CLEAR' if S >= out['constants']['S_clear'] else 'AT THE BOUND')

# ---------- whole-number determinants ----------
def bareiss(M):
    n = len(M); M = [r[:] for r in M]; sign = 1; prev = 1
    for k in range(n-1):
        if M[k][k] == 0:
            for i in range(k+1, n):
                if M[i][k] != 0:
                    M[k], M[i] = M[i], M[k]; sign = -sign; break
            else:
                return 0
        pk = M[k][k]; Mk = M[k]
        for i in range(k+1, n):
            Mi = M[i]; mik = Mi[k]
            for j in range(k+1, n):
                Mi[j] = (Mi[j]*pk - mik*Mk[j]) // prev
        prev = pk
    return sign*M[n-1][n-1]

def rank_mod_p(Ki, p):
    A = (Ki % p).astype(np.int64).copy(); r = 0; rows, cols = A.shape
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if A[i, c] % p:
                piv = i; break
        if piv is None: continue
        A[[r, piv]] = A[[piv, r]]
        inv = pow(int(A[r, c]), -1, p)
        A[r] = (A[r]*inv) % p
        nz = np.nonzero(A[:, c])[0]
        for i in nz:
            if i != r:
                A[i] = (A[i] - A[i, c]*A[r]) % p
        r += 1
        if r == rows: break
    return r

def second_state_test(Kp, seed, max_minors=40):
    """gcd of determinants of rank-sized minors of the whole-number table Kp"""
    Ki = np.rint(Kp).astype(np.int64)
    rng = np.random.default_rng(seed)
    rank = np.linalg.matrix_rank(Kp)
    g = 0; used = 0; bits = []
    for t in range(max_minors):
        rp = rng.permutation(Ki.shape[0]); cp = rng.permutation(Ki.shape[1])
        A = Kp[rp][:, cp]
        _, _, piv = qr(A.T, pivoting=True, mode='economic')     # independent rows
        I = np.sort(piv[:rank])
        _, _, piv2 = qr(A[I], pivoting=True, mode='economic')   # independent columns
        J = np.sort(piv2[:rank])
        sub = Ki[rp][:, cp][I][:, J]
        d = abs(bareiss([[int(x) for x in row] for row in sub]))
        if d == 0: continue
        used += 1; bits.append(d.bit_length()); g = gcd(g, d)
        if g == 1: break
    res = dict(rank=int(rank), minors_used=used, gcd=str(g), det_bits=bits[:6])
    if g != 1:
        fac = []; m = g; p = 2
        while p*p <= m and p < 10**6:
            if m % p == 0:
                fac.append(p)
                while m % p == 0: m //= p
            p += 1
        if m > 1 and m < 10**12: fac.append(m)
        res['primes'] = [int(q) for q in fac]
        res['rank_mod_p'] = {str(q): rank_mod_p(Ki, int(q)) for q in fac if q < 10**6}
        res['holds'] = all(v == rank for v in res['rank_mod_p'].values()) and len(fac) > 0
    else:
        res['holds'] = True
    return res

# ---------- controls ----------
T = {L: tables(L) for L in (4, 5, 6)}
ctrl = {}
for L, t in T.items():
    K = t['K']; R, C = K.shape
    P, Mih, rank = spec(K)
    t.update(P=P, Mih=Mih, rank=rank)
    wc = np.linalg.eigvalsh(K.T @ K); wc = wc[wc > TOL]
    ctrl[str(t['N'])] = dict(spheres=t['N'], contacts=C, rings=R, rank=rank,
        one_ring_cost_kappa=E0*(1-rank/R), one_ring_cost_spread=float(E0*(np.ptp(1-np.diag(P)))),
        S_contact=PRE*float(np.sqrt(wc).sum())/C,
        S_ring_in_medium=PRE*float(np.trace(Mih))/R, S_ring_spread=PRE*float(np.ptp(np.diag(Mih))))
    log('control', t['N'], ctrl[str(t['N'])])
ctrl['unbounded_one_ring_cost_kappa'] = (2*math.pi)**2/3
ctrl['lone_ring_S'] = PRE/math.sqrt(10)
S1d = PRE/math.sqrt(10); hw = math.sqrt(10*KAP*math.pi*AL/math.sqrt(2))
ctrl['lone_ring_hw'] = hw
ctrl['lone_ring_hop'] = hw*math.sqrt(S1d/math.pi)*math.exp(-S1d)
ctrl['lone_ring_hop_over_Rmax'] = ctrl['lone_ring_hop']/RMAX
out['controls'] = ctrl

t4 = T[4]; K = t4['K']; R, C = K.shape; P = t4['P']; absK = np.abs(K)
def nbrs(r):
    share = absK @ absK[r]
    return [int(x) for x in np.nonzero(share > 0)[0] if x != r], share

# ---------- A2, A3 and G1: patterns of r0 with up to three neighbours ----------
def patterns(G, v0):
    """least v^T G v over v = v0 e_0 + up to three neighbours at +-1; index 0 is r0"""
    n = G.shape[0] - 1
    best = {}
    base = v0*v0*G[0, 0]
    best[0] = (base, [])
    g0 = G[0, 1:]; Gn = G[1:, 1:]; dg = np.diag(Gn)
    # one neighbour
    e1 = np.stack([base + dg + 2*v0*g0, base + dg - 2*v0*g0])          # sign +, -
    k = np.unravel_index(np.argmin(e1), e1.shape); best[1] = (float(e1[k]), [(int(k[1]), 1 if k[0] == 0 else -1)])
    b2 = (np.inf, None); b3 = (np.inf, None)
    sg = (1, -1)
    for a in range(n):
        for sa in sg:
            ea = base + dg[a] + 2*v0*sa*g0[a]
            # second neighbour b > a
            for sb in sg:
                eb = ea + dg[a+1:] + 2*v0*sb*g0[a+1:] + 2*sa*sb*Gn[a, a+1:]
                if eb.size:
                    i = int(np.argmin(eb))
                    if eb[i] < b2[0]: b2 = (float(eb[i]), [(a, sa), (a+1+i, sb)])
                    # third neighbour c > b
                    for bi in range(eb.size):
                        b = a+1+bi
                        for sc in sg:
                            ec = eb[bi] + dg[b+1:] + 2*v0*sc*g0[b+1:] + 2*sa*sc*Gn[a, b+1:] + 2*sb*sc*Gn[b, b+1:]
                            if ec.size:
                                ii = int(np.argmin(ec))
                                if ec[ii] < b3[0]: b3 = (float(ec[ii]), [(a, sa), (b, sb), (b+1+ii, sc)])
    best[2] = b2; best[3] = b3
    return best

A = {}; G1 = {}
for r0 in (0, 100, 200):
    nb, share = nbrs(r0)
    idx = [r0] + nb
    G = (np.eye(R) - P)[np.ix_(idx, idx)]
    bA = patterns(G, 1.0)
    A[str(r0)] = dict(neighbours=len(nb), shared_contact_counts={str(int(k)): int(v) for k, v in zip(*np.unique(share[nb].astype(int), return_counts=True))},
        least_cost_kappa={str(m): E0*bA[m][0] for m in bA},
        pattern={str(m): [(int(share[nb[i]]), s) for i, s in bA[m][1]] for m in bA})
    bp = patterns(G, 0.5); bm = patterns(G, -0.5)
    G1[str(r0)] = dict(E_j0_kappa=E0*bp[0][0], E_jm1_kappa=E0*bm[0][0],
        least_with_neighbours_kappa={str(m): E0*min(bp[m][0], bm[m][0]) for m in (1, 2, 3)},
        pattern_with_neighbours={str(m): [(int(share[nb[i]]), s) for i, s in (bp[m][1] if bp[m][0] <= bm[m][0] else bm[m][1])] for m in (1, 2, 3)})
    log('A', r0, A[str(r0)]['least_cost_kappa'], 'G1', G1[str(r0)])
out['A'] = A; out['G1'] = G1
out['A2_holds'] = all(min(v['least_cost_kappa'].values()) > TOL for v in A.values())
out['G1_holds'] = all(abs(v['E_j0_kappa']-v['E_jm1_kappa']) < TOL and min(v['least_with_neighbours_kappa'].values()) >= v['E_j0_kappa'] - TOL for v in G1.values())

# ---------- G2: the straight path ----------
r0 = 0
offd = np.abs(P[:, r0]).copy(); offd[r0] = 0
out['G2'] = dict(max_offdiag_P=float(offd.max()), nearest_other_ring_to_half_turn=float(0.5 - 0.5*offd.max()),
                 r0_rest_turns=float(0.5*(1-P[r0, r0])), holds=bool(0.5*offd.max() < 0.5 - 1e-6))
log('G2', out['G2'])

# ---------- G3 and I1 ----------
G3 = {}
for L, t in T.items():
    S = PRE*float(np.trace(t['Mih']))/t['K'].shape[0]
    G3[str(t['N'])] = dict(S=S, exp_minus_S=math.exp(-S), exp_minus_S_over_Rmax=math.exp(-S)/RMAX, word=word(S),
        static_energy_kappa=E0*0.25*(1-t['rank']/t['K'].shape[0]), static_energy_hbarc_d=KAP*E0*0.25*(1-t['rank']/t['K'].shape[0]))
G3['unbounded_static_energy_kappa'] = math.pi**2/3
out['G3'] = G3; out['I1'] = dict(S=G3['256']['S'], note='same formula as G3: a slip of r0 alone')
log('G3', G3)

# ---------- C1, C3, G4: k dead rings round one contact ----------
contacts_r0 = [int(c) for c in np.nonzero(K[r0])[0]]
Cres = {}; fam = {k: dict(cost=[], S=[], Eg=[]) for k in range(10)}
c1_ok = True
for c0 in contacts_r0:
    others = [int(r) for r in np.nonzero(K[:, c0])[0] if r != r0]
    assert len(others) == 9
    per = {k: dict(cost=[], S=[]) for k in range(10)}
    for k in range(10):
        for dead in itertools.combinations(others, k):
            keep = [r for r in range(R) if r not in dead]
            Pp, Mihp, rk = spec(K[keep])
            i0 = keep.index(r0)
            cost = E0*(1-Pp[i0, i0]); S = PRE*Mihp[i0, i0]
            per[k]['cost'].append(cost); per[k]['S'].append(S)
            fam[k]['cost'].append(cost); fam[k]['S'].append(S); fam[k]['Eg'].append(0.25*cost)
    Cres[str(c0)] = {str(k): dict(n=len(per[k]['cost']), cost_min=min(per[k]['cost']), cost_max=max(per[k]['cost']),
                                   S_min=min(per[k]['S']), S_max=max(per[k]['S'])) for k in range(10)}
    for k in range(9):
        if min(per[k]['cost']) <= TOL: c1_ok = False
    if max(per[9]['cost']) > TOL: c1_ok = False
    log('C', c0, 'k=8 cost', Cres[str(c0)]['8']['cost_min'], 'k=9 cost', Cres[str(c0)]['9']['cost_max'], 'S9', Cres[str(c0)]['9']['S_min'])
out['C'] = Cres; out['C1_holds'] = c1_ok
out['C3'] = {c: dict(S=v['9']['S_min'], word=word(v['9']['S_min'])) for c, v in Cres.items()}
out['G4'] = {str(k): dict(n=len(fam[k]['S']), S_min=min(fam[k]['S']), S_max=max(fam[k]['S']),
                          E_min_kappa=min(fam[k]['Eg']), E_max_kappa=max(fam[k]['Eg']),
                          words=sorted(set(word(s) for s in fam[k]['S']))) for k in range(10)}
# self-check of the two forms of the exponent at k = 9
c0 = contacts_r0[0]; others = [int(r) for r in np.nonzero(K[:, c0])[0] if r != r0]
keep = [r for r in range(R) if r not in others]; Kp = K[keep]
wv, Vv = np.linalg.eigh(Kp.T @ Kp); wv = np.clip(wv, 0, None)
out['C3_selfcheck'] = dict(S_contact_form=PRE*float((Vv[c0]**2*np.sqrt(wv)).sum()), S_ring_form=Cres[str(c0)]['9']['S_min'])
log('C3 selfcheck', out['C3_selfcheck'])
K9 = Kp.copy()

# ---------- D: r0 fully alone ----------
nb, share = nbrs(r0)
keep = [r for r in range(R) if r not in nb]; KD = K[keep]; i0 = keep.index(r0)
PD, MihD, rkD = spec(KD)
out['D'] = dict(neighbours_removed=len(nb), contacts_of_r0_in_other_live_rings=int(np.abs(KD[[i for i in range(len(keep)) if i != i0]][:, contacts_r0]).sum()),
    cost_r0_alone_kappa=E0*(1-PD[i0, i0]), S=PRE*MihD[i0, i0], word=word(PRE*MihD[i0, i0]),
    rank=rkD, motions_without_restoring_force_added=int(t4['rank']-rkD))
log('D', out['D'])

# ---------- E: a missing contact ----------
def hole(dead_contacts):
    dead_rings = sorted(set(int(r) for c in dead_contacts for r in np.nonzero(K[:, c])[0]))
    keepr = [r for r in range(R) if r not in dead_rings]; keepc = [c for c in range(C) if c not in dead_contacts]
    Kh = K[np.ix_(keepr, keepc)]
    Ph, _, rkh = spec(Kh)
    cost = E0*(1-np.diag(Ph))
    # rim rings: remaining rings sharing a contact with a removed ring
    dead_cont_union = (absK[dead_rings].sum(0) > 0)
    rim = [i for i, r in enumerate(keepr) if (absK[r] * dead_cont_union).sum() > 0]
    info = []
    for i in rim:
        r = keepr[i]
        n_dead_rings = int(sum(1 for q in dead_rings if (absK[r]*absK[q]).sum() > 0))
        n_shared = int((absK[r]*dead_cont_union).sum())
        info.append((float(cost[i]), n_dead_rings, n_shared))
    info.sort()
    far = float(np.max(cost))
    return Kh, dict(dead_rings=len(dead_rings), dead_contacts=len(dead_contacts), rank=rkh, rim_rings=len(rim),
        least_cost_kappa=info[0][0], least_at=dict(removed_rings_touched=info[0][1], contacts_shared_with_removed=info[0][2]),
        greatest_rim_cost_kappa=info[-1][0], greatest_cost_anywhere_kappa=far,
        holds=bool(info[0][0] > TOL),
        lowest_five=[dict(cost=a, removed_rings_touched=b, contacts_shared=c) for a, b, c in info[:5]])
KE, out['E'] = hole([contacts_r0[0]])
log('E', out['E'])
# ---------- F: a missing sphere ----------
s0 = int(t4['tail'][contacts_r0[0]])
cs = [int(c) for c in np.nonzero((t4['tail'] == s0) | (t4['head'] == s0))[0]]
assert len(cs) == 3
KF, out['F'] = hole(cs)
log('F', out['F'])

json.dump(out, open('/tmp/calc/ring/ring_tests.json', 'w'), indent=1)

# ---------- B1, C2, D1, E2, F2: second states ----------
sec = {}
sec['B1_256'] = second_state_test(K, 1); log('B1 256', sec['B1_256'])
sec['C2'] = second_state_test(K9, 2); log('C2', sec['C2'])
sec['D1'] = second_state_test(KD, 3); log('D1', sec['D1'])
sec['E2'] = second_state_test(KE, 4); log('E2', sec['E2'])
sec['F2'] = second_state_test(KF, 5); log('F2', sec['F2'])
json.dump(dict(out, second=sec), open('/tmp/calc/ring/ring_tests.json', 'w'), indent=1)
sec['B1_500'] = second_state_test(T[5]['K'], 6, max_minors=12); log('B1 500', sec['B1_500'])
sec['rank_mod_2_block_256'] = rank_mod_p(np.rint(K).astype(np.int64), 2)
sec['rank_mod_3_block_256'] = rank_mod_p(np.rint(K).astype(np.int64), 3)
out['second'] = sec
json.dump(out, open('/tmp/calc/ring/ring_tests.json', 'w'), indent=1)
log('done')
