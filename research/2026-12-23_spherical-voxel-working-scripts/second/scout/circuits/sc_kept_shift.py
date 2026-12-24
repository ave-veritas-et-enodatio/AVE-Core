import numpy as np, itertools
sites = list(itertools.product((0, 1), repeat=3)); idx = {s: i for i, s in enumerate(sites)}
def eta(mu, r):
    x, y, z = r; return (1, (-1)**x, (-1)**(x+y))[mu]
def nb(r, mu):
    r = list(r); r[mu] ^= 1; return tuple(r)
A = []
for mu in range(3):
    M = np.zeros((8, 8), complex)
    for r in sites: M[idx[r], idx[nb(r, mu)]] = -2*eta(mu, r)
    A.append(M)
zeta = [lambda r: (-1)**(r[1]+r[2]), lambda r: (-1)**r[2], lambda r: 1]
U = []
for mu in range(3):
    M = np.zeros((8, 8), complex)
    for r in sites: M[idx[r], idx[nb(r, mu)]] = zeta[mu](r)
    U.append(M)
def is_clean(M): return all(np.allclose(M@a+a@M, 0, atol=1e-9) for a in A)
k0 = np.array([np.pi/2]*3)
for plane in range(3):
    flip = [1, 1, 1]; flip[plane] = 0
    i_, j_ = [m for m in range(3) if m != plane]
    F = U[i_]@U[j_]
    pairs, seen = [], set()
    for r in sites:
        if r in seen: continue
        rp = tuple(a ^ f for a, f in zip(r, flip)); seen.add(r); seen.add(rp); pairs.append((r, rp))
    out = set()
    for ss in itertools.product((1, -1), repeat=4):
        for sg in itertools.product((1j, -1j), repeat=4):
            M = np.zeros((8, 8), complex)
            for (r, rp), s_, g_ in zip(pairs, ss, sg):
                d = np.array(rp)-np.array(r); ph = np.exp(1j*k0@d); i, j = idx[r], idx[rp]
                M[i, i] += s_/2; M[j, j] += s_/2; M[i, j] += s_*g_*ph/2; M[j, i] += np.conj(s_*g_*ph)/2
            if is_clean(M):
                kept = np.allclose(F@M@F.conj().T, M, atol=1e-9)
                # label of the linked and of the unlinked copy under F
                w, v = np.linalg.eigh(M@M)
                P_un = v[:, w < 1e-9]; P_li = v[:, w > 0.5]
                lab_un = np.round(np.linalg.eigvals(P_un.conj().T@F@P_un), 6)
                lab_li = np.round(np.linalg.eigvals(P_li.conj().T@F@P_li), 6)
                out.add((kept, tuple(sorted(set(lab_un), key=lambda z: (z.real, z.imag))), tuple(sorted(set(lab_li), key=lambda z: (z.real, z.imag)))))
    print("plane", plane, ": face shift kept?, its values on the unlinked copy, on the linked copy:", out)
