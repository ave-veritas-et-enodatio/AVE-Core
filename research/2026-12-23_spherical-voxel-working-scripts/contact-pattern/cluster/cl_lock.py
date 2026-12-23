"""How well a lone ring of ten holds its spheres' angles in step. Field at rest; depends on J/U only (U = 1).
H = (1/2) sum n_i^2 - J sum cos(angle difference - A/10), counts n_i with sum zero, |n_i| <= m.
Static eigenvalue problems only: the two lowest levels at A = 0 and A = pi."""
import sys, json, time
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
out = {}
def build(m):
    B = 2*m+1; N = B**10
    codes = np.arange(N, dtype=np.int64)
    dig = np.empty((10, N), dtype=np.int8); x = codes.copy()
    for c in range(10): dig[c] = x % B; x //= B
    keep = (dig.astype(np.int16).sum(axis=0) == 10*m)
    kc = codes[keep]; d = dig[:, keep].astype(np.int16) - m          # counts n_i
    idx = np.full(N, -1, dtype=np.int32); idx[kc] = np.arange(len(kc), dtype=np.int32)
    diag = 0.5*(d.astype(np.float64)**2).sum(axis=0)
    hops = []                                                         # (rows, cols) for raising n_c, lowering n_{c+1}
    for c in range(10):
        c2 = (c+1) % 10
        ok = (d[c] < m) & (d[c2] > -m)
        new = kc[ok] + B**c - B**c2
        hops.append((idx[new].astype(np.int64), np.nonzero(ok)[0].astype(np.int64)))
    # opposite spheres: raise n_0, lower n_5
    ok = (d[0] < m) & (d[5] > -m); new = kc[ok] + 1 - B**5
    T05 = (idx[new].astype(np.int64), np.nonzero(ok)[0].astype(np.int64))
    return len(kc), diag, hops, T05
def ham(n, diag, hops, J, sign9):
    rows = [np.arange(n)]; cols = [np.arange(n)]; vals = [diag]
    for c, (r, cc) in enumerate(hops):
        a = -0.5*J*(sign9 if c == 9 else 1.0)
        rows += [r, cc]; cols += [cc, r]; vals += [np.full(len(r), a), np.full(len(r), a)]
    return sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n))
CL = 10*(1-np.cos(np.pi/10))
t0 = time.time()
for m in (1, 2):
    n, diag, hops, T05 = build(m)
    print('cut', m, 'states', n, f't={time.time()-t0:.0f}s', flush=True)
    for r in (1/6, 0.5, 1.0, 2.0):
        J = r
        H0 = ham(n, diag, hops, J, 1.0); Hp = ham(n, diag, hops, J, -1.0)
        w0, v0 = sla.eigsh(H0, k=3, which='SA', tol=1e-11, ncv=40); o = np.argsort(w0); w0 = w0[o]; v0 = v0[:, o]
        wp = np.sort(sla.eigsh(Hp, k=3, which='SA', tol=1e-11, ncv=40)[0])
        psi = v0[:, 0]; Tm = sp.csr_matrix((np.ones(len(T05[0])), T05), shape=(n, n))
        c5 = float(psi @ (Tm @ psi))
        n2 = float(psi @ (2*diag*psi))/10
        # nearest neighbour correlation for reference
        T01 = sp.csr_matrix((np.ones(len(hops[0][0])), hops[0]), shape=(n, n)); c1 = float(psi @ (T01 @ psi))
        dE = wp[0]-w0[0]
        rec = dict(cut=m, J_over_U=r, E0_0=w0[0], E1_0=w0[1], E0_pi=wp[0], E1_pi=wp[1], dE=dE, R=dE/(CL*J),
                   slip_ratio=(wp[1]-wp[0])/dE, gap0=w0[1]-w0[0], cos05=c5, cos01=c1, n2=n2)
        out[f'm{m}_r{r:.4f}'] = rec
        print({k: (round(v, 8) if isinstance(v, float) else v) for k, v in rec.items()}, f't={time.time()-t0:.0f}s', flush=True)
json.dump(out, open('lock.json', 'w'), indent=1, default=float)
