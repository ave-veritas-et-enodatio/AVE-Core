"""Is the one-copy link (level seated on face-diagonal pairs with a quarter turn) invariant under
reversal combined with a shift by one grain?  Fixed 8x8 matrices."""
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
eps = np.diag([(-1)**sum(r) for r in sites]).astype(complex)
zeta = [lambda r: (-1)**(r[1]+r[2]), lambda r: (-1)**r[2], lambda r: 1]
U = []
for mu in range(3):
    M = np.zeros((8, 8), complex)
    for r in sites: M[idx[r], idx[nb(r, mu)]] = zeta[mu](r)
    U.append(M)
    print(f"shift {mu}: commutes with the three slopes?", all(np.allclose(M@a, a@M) for a in A), " unitary?", np.allclose(M@M.conj().T, np.eye(8)))
print("shifts anticommute pairwise?", [bool(np.allclose(U[i]@U[j], -U[j]@U[i])) for i, j in ((0, 1), (0, 2), (1, 2))])
def is_clean(M): return all(np.allclose(M@a+a@M, 0, atol=1e-9) for a in A)
def rev(M): return eps@M.conj()@eps
k0 = np.array([np.pi/2]*3)
ops = {"reversal alone": np.eye(8)}
for mu in range(3): ops[f"reversal x shift {mu}"] = U[mu]
ops["reversal x shift 0 x shift 1"] = U[0]@U[1]; ops["reversal x shift 0 x shift 2"] = U[0]@U[2]; ops["reversal x shift 1 x shift 2"] = U[1]@U[2]
ops["reversal x three shifts"] = U[0]@U[1]@U[2]
tally = {}
for plane in range(3):
    flip = [1, 1, 1]; flip[plane] = 0
    pairs, seen = [], set()
    for r in sites:
        if r in seen: continue
        rp = tuple(a ^ f for a, f in zip(r, flip)); seen.add(r); seen.add(rp); pairs.append((r, rp))
    for ss in itertools.product((1, -1), repeat=4):
        for sg in itertools.product((1, -1, 1j, -1j), repeat=4):
            M = np.zeros((8, 8), complex)
            for (r, rp), s_, g_ in zip(pairs, ss, sg):
                d = np.array(rp)-np.array(r); ph = np.exp(1j*k0@d); i, j = idx[r], idx[rp]
                M[i, i] += s_/2; M[j, j] += s_/2; M[i, j] += s_*g_*ph/2; M[j, i] += np.conj(s_*g_*ph)/2
            if is_clean(M):
                inv = tuple(name for name, V in ops.items() if np.allclose(V@rev(M)@V.conj().T, M, atol=1e-9))
                sh = tuple(f"shift {mu}" for mu in range(3) if np.allclose(U[mu]@M@U[mu].conj().T, M, atol=1e-9))
                tally.setdefault((plane, inv, sh), 0); tally[(plane, inv, sh)] += 1
for k, v in tally.items(): print("plane", k[0], "| invariant under:", k[1], "| plain shifts kept:", k[2], "| cases:", v)
