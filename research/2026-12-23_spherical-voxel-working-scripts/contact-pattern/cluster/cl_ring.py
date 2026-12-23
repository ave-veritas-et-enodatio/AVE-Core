"""Exact levels on a ring of ten of the one-number-per-contact medium. Static eigenvalue problems only.
Parts: empty ring (R1-R3), one unit with its line of push leaving at sphere 0 (R4, R5).
Units d = hbar = c = 1."""
import sys, json, itertools, time
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
ALPHA = 7.2973525693e-3; R32 = np.sqrt(32.0)
out = {}

def consts(g2):
    return 1/(R32*g2), g2/R32           # kappa, hbar^2/rho

def vk(kappa, k):
    return kappa*np.pi**2/6 if k == 0 else kappa*(-1.0)**k/k**2

# ---------------- empty ring ----------------
def empty_ring(g2, L, theta=0.0):
    kappa, h2r = consts(g2)
    ls = np.arange(-L, L+1)
    H = np.array([[vk(kappa, int(a-b)) for b in ls] for a in ls])
    H += np.diag(5*h2r*(ls+theta)**2)
    w, v = np.linalg.eigh(H)
    return w, v, ls, kappa, h2r

g2 = 4*np.pi*ALPHA
res = {}
for L in (12, 16):
    w, v, ls, kappa, h2r = empty_ring(g2, L)
    psi = v[:, 0]
    # ring sum Phi is conjugate to l: <Phi^2> via Fourier: psi(Phi) = sum_l psi_l e^{i l Phi}/sqrt(2 pi)
    # <Phi^2> on (-pi,pi): matrix elements of Phi^2 between l, l': pi^2/3 (l=l'), 2(-1)^k/k^2*... -> same Fourier series as V/(kappa/2)
    P2 = np.array([[ (np.pi**2/3 if a == b else 2*(-1.0)**int(a-b)/(a-b)**2) for b in ls] for a in ls])
    phi2 = psi @ P2 @ psi
    l2 = psi @ (ls**2*psi)
    wh, _, _, _, _ = empty_ring(g2, L, theta=0.5)
    res[f'L{L}'] = dict(E0=w[0], E1=w[1], rms_rad=np.sqrt(phi2), rms_turn=np.sqrt(phi2)/(2*np.pi), l2=l2,
                        E0_half=wh[0], slip_change=wh[0]-w[0])
res['formula'] = dict(E0=0.5*np.sqrt(10/32), rms_turn=np.sqrt(np.sqrt(10/32)/(2*kappa))/(2*np.pi), hw=np.sqrt(10/32),
                      exponent=np.pi**2/(g2*np.sqrt(10)))
out['empty_4pi_alpha'] = res
g2x = np.pi/ALPHA
w, v, ls, kx, hx = empty_ring(g2x, 12)
out['empty_pi_over_alpha'] = dict(weight_zero=float(v[12, 0]**2), E1_minus_E0=w[1]-w[0], five_h2r=5*hx, rel=(w[1]-w[0])/(5*hx)-1,
                                  E2_minus_E0=w[2]-w[0])
sigma2 = out['empty_4pi_alpha']['L16']['l2']; F = np.exp(-1/(800*sigma2))
out['F'] = dict(sigma2=sigma2, F=F)

# ---------------- one unit on the ring, line leaving at sphere 0 ----------------
kappa, h2r = consts(g2)
def configs(Q, P):
    """all count vectors n (10 sites) with sum Q and sum|n| <= |Q| + 2P"""
    res = []
    maxabs = abs(Q) + 2*P
    def rec(i, cur, s, a):
        if i == 10:
            if s == Q: res.append(tuple(cur))
            return
        rem = 9 - i
        for x in range(-maxabs, maxabs+1):
            a2 = a + abs(x)
            if a2 > maxabs: continue
            s2 = s + x
            # remaining sites must be able to bring sum to Q within the budget
            if abs(Q - s2) > maxabs - a2: continue
            cur.append(x); rec(i+1, cur, s2, a2); cur.pop()
    rec(0, [], 0, 0)
    return res

def unit_levels(U, J, P, L=10, nev=8, ext=1):
    cf = configs(ext, P); idx = {c: i for i, c in enumerate(cf)}
    nc = len(cf); nl = 2*L+1; ls = np.arange(-L, L+1)
    # contact numbers relative to l: e_9 = l ; e_0 = l + n_0 - ext ; e_c = e_{c-1} + n_c
    f = np.zeros((nc, 10))
    for i, n in enumerate(cf):
        e = n[0] - ext; f[i, 0] = e
        for c in range(1, 10): e += n[c]; f[i, c] = e
        assert abs(f[i, 9]) < 1e-12
    diagc = 0.5*U*np.array([sum(x*x for x in n) for n in cf])
    rows = []; cols = []; vals = []
    # diagonal: capacitor energy + U + v0
    for i in range(nc):
        d = 0.5*h2r*((f[i][None, :] + ls[:, None])**2).sum(axis=1) + diagc[i] + vk(kappa, 0)
        base = i*nl
        rows.extend(range(base, base+nl)); cols.extend(range(base, base+nl)); vals.extend(d)
    # ring term: shifts l by k for all k != 0 (same config)
    Vl = np.array([[0.0 if a == b else vk(kappa, int(a-b)) for b in ls] for a in ls])
    r0, c0 = np.nonzero(Vl); v0 = Vl[r0, c0]
    R = np.concatenate([r0 + i*nl for i in range(nc)]); Cc = np.concatenate([c0 + i*nl for i in range(nc)]); Vv = np.tile(v0, nc)
    # hops: E_c^+ raises e_c: n_c += 1, n_{c+1} -= 1 ; for c = 9 also l += 1 (e_9 = l), and then f recomputed (n_0 changes by -1 keeps e_0)
    hr = []; hc = []; hv = []
    for i, n in enumerate(cf):
        for c in range(10):
            m = list(n); m[c] += 1; m[(c+1) % 10] -= 1; m = tuple(m)
            j = idx.get(m)
            if j is None: continue
            if c < 9:
                a = np.arange(nl); b = a
            else:
                a = np.arange(nl-1); b = a + 1          # l -> l+1
            hr.extend(j*nl + b); hc.extend(i*nl + a); hv.extend([-0.5*J]*len(a))
            hr.extend(i*nl + a); hc.extend(j*nl + b); hv.extend([-0.5*J]*len(a))
    N = nc*nl
    H = sp.csr_matrix((np.concatenate([np.array(vals), Vv, np.array(hv)]),
                       (np.concatenate([np.array(rows), R, np.array(hr)]), np.concatenate([np.array(cols), Cc, np.array(hc)]))), shape=(N, N))
    assert abs(H - H.T).max() < 1e-12
    if N <= 3000:
        w = np.linalg.eigvalsh(H.toarray())[:nev]
    else:
        w = np.sort(sla.eigsh(H, k=nev, which='SA', tol=1e-12, ncv=max(40, 4*nev))[0])
    return w, N

def first_order(J):
    s = np.arange(10)
    H = np.diag(0.5*h2r*s*(10-s)/10.0)
    for a in range(10):
        b = (a+1) % 10; H[a, b] += -0.5*J*F; H[b, a] += -0.5*J*F
    return np.linalg.eigvalsh(H)

if __name__ == '__main__':
    t0 = time.time()
    rows = []
    for U in (1.0, 0.25):
        for r in (0.01, 0.05, 0.1, 1/6):
            J = r*U; fo = first_order(J)
            rec = dict(U=U, J_over_U=r, J=J, first_gaps=list(np.diff(fo[:5])))
            for P in (0, 1, 2):
                w, N = unit_levels(U, J, P)
                rec[f'P{P}_gaps'] = list(np.diff(w[:5])); rec[f'P{P}_N'] = N; rec[f'P{P}_E0'] = w[0]
                print(f'U={U} J/U={r:.4f} P={P} N={N} gaps={np.diff(w[:5])} t={time.time()-t0:.0f}s', flush=True)
            rec['R4_maxdiff_over_J'] = float(np.max(np.abs(np.array(rec['P0_gaps']) - np.array(rec['first_gaps'])))/J)
            g0, g1, g2_, gf = rec['P0_gaps'][0], rec['P1_gaps'][0], rec['P2_gaps'][0], rec['first_gaps'][0]
            rec['R5_dep_over_J2U'] = (g2_ - gf)/(J*J/U); rec['R5_conv'] = abs(g2_-g1)/abs(g1-g0) if g1 != g0 else None
            rec['frac_dep_lowest_gap'] = (g2_ - gf)/gf
            rows.append(rec)
    out['unit'] = rows
    json.dump(out, open('ring.json', 'w'), indent=1, default=float)
    for k in ('empty_4pi_alpha', 'empty_pi_over_alpha', 'F'): print(k, out[k])
    for r in rows: print({k: r[k] for k in ('U', 'J_over_U', 'R4_maxdiff_over_J', 'R5_dep_over_J2U', 'R5_conv', 'frac_dep_lowest_gap')})
