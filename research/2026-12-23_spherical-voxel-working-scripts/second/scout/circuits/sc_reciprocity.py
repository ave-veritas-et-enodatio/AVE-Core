"""Simple cubic, half a turn through every square, doubled cell.
(1) Which clean links read the same run backwards (real amplitudes in real space)?
(2) Can a level seated on a pair of same-colour spheres (across a face) link one copy and not the other?"""
import numpy as np, itertools
np.set_printoptions(precision=4, suppress=True, linewidth=160)
sites = list(itertools.product((0, 1), repeat=3)); idx = {s: i for i, s in enumerate(sites)}
def eta(mu, r):
    x, y, z = r; return (1, (-1)**x, (-1)**(x+y))[mu]
def nb(r, mu):
    r = list(r); r[mu] ^= 1; return tuple(r)
# slopes at k0 = (pi/2,pi/2,pi/2): A_mu[r, r+mu] = -2 eta_mu(r)
A = []
for mu in range(3):
    M = np.zeros((8, 8), complex)
    for r in sites: M[idx[r], idx[nb(r, mu)]] = -2*eta(mu, r)
    A.append(M)
eps = np.diag([(-1)**sum(r) for r in sites]).astype(complex)
def is_clean(M): return all(np.allclose(M@a+a@M, 0, atol=1e-9) for a in A)
def T_even(M): return np.allclose(M, eps@M.conj()@eps, atol=1e-9)

# basis by contact count
basis = []
for i, r in enumerate(sites):
    for j, s in enumerate(sites):
        if j < i: continue
        rng = sum(a != b for a, b in zip(r, s))
        if i == j:
            E = np.zeros((8, 8), complex); E[i, i] = 1; basis.append((rng, E))
        else:
            E = np.zeros((8, 8), complex); E[i, j] = 1; E[j, i] = 1; basis.append((rng, E))
            E = np.zeros((8, 8), complex); E[i, j] = 1j; E[j, i] = -1j; basis.append((rng, E))
def clean_space(B):
    rows = []
    for E in B:
        v = np.concatenate([(E@a+a@E).ravel() for a in A]); rows.append(np.concatenate([v.real, v.imag]))
    u, s, vt = np.linalg.svd(np.array(rows).T)
    return [sum(c*E for c, E in zip(vec, B)) for vec in vt[np.sum(s > 1e-9):]]
print("contact count : number of clean links : read the same run backwards?")
ev_links, odd_links = [], []
for rng in range(4):
    cs = clean_space([E for g, E in basis if g == rng])
    flags = [T_even(M) for M in cs]
    print(f"   {rng}          : {len(cs)}                     : {flags}")
    for M, f in zip(cs, flags): (ev_links if f else odd_links).append(M/np.sqrt(np.trace(M@M).real/8))
print("reversal-even clean links:", len(ev_links), "  reversal-odd:", len(odd_links))
rng_ = np.random.default_rng(0); worst = 0
for _ in range(2000):
    c = rng_.normal(size=len(ev_links)); M = sum(ci*Mi for ci, Mi in zip(c, ev_links))
    e = np.abs(np.linalg.eigvalsh(M)); worst = max(worst, (e.max()-e.min())/e.max())
print("any mix of reversal-even clean links: largest relative spread of the copies' rates over 2000 random mixes =", f"{worst:.1e}")
worst = 0
for _ in range(2000):
    c = rng_.normal(size=len(odd_links)); M = sum(ci*Mi for ci, Mi in zip(c, odd_links))
    e = np.abs(np.linalg.eigvalsh(M)); worst = max(worst, (e.max()-e.min())/e.max())
print("any mix of reversal-odd clean links alone: largest relative spread =", f"{worst:.1e}")
# the commutant of the slopes (what tells the two copies apart) and how reversal acts on it
B = [E for g, E in basis]
rows = []
for E in B:
    v = np.concatenate([(E@a-a@E).ravel() for a in A]); rows.append(np.concatenate([v.real, v.imag]))
u, s, vt = np.linalg.svd(np.array(rows).T)
comm = [sum(c*E for c, E in zip(vec, B)) for vec in vt[np.sum(s > 1e-9):]]
print("hermitian matrices commuting with all three slopes (copy labels):", len(comm), " of which reversal-even:", sum(T_even(M) for M in comm))

# (2) level seated on face-diagonal pairs with relative phase sigma in {1,-1,i,-i} and sign s
k0 = np.array([np.pi/2]*3)
hits = {}
for plane in range(3):
    flip = [1, 1, 1]; flip[plane] = 0
    pairs = []
    seen = set()
    for r in sites:
        if r in seen: continue
        rp = tuple(a ^ f for a, f in zip(r, flip)); seen.add(r); seen.add(rp); pairs.append((r, rp))
    for ss in itertools.product((1, -1), repeat=4):
        for sg in itertools.product((1, -1, 1j, -1j), repeat=4):
            M = np.zeros((8, 8), complex)
            for (r, rp), s_, g_ in zip(pairs, ss, sg):
                d = np.array(rp)-np.array(r); ph = np.exp(1j*k0@d)
                i, j = idx[r], idx[rp]
                M[i, i] += s_/2; M[j, j] += s_/2
                M[i, j] += s_*g_*ph/2; M[j, i] += np.conj(s_*g_*ph)/2
            if is_clean(M):
                e = tuple(np.round(np.sort(np.abs(np.linalg.eigvalsh(M))), 6))
                hits.setdefault((plane, e, bool(T_even(M))), 0); hits[(plane, e, bool(T_even(M)))] += 1
print("\nlevel seated on face-diagonal pairs: clean cases found (plane, absolute levels, reversal-even?) : count")
for k, v in sorted(hits.items(), key=str): print("  ", k, ":", v)
if not hits: print("   none")
