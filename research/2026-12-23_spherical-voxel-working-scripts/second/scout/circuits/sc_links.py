"""Simple cubic, half a turn through every square, doubled cell of 8 spheres.
At the meeting point of the eight levels: which patterns (by how many contacts they span) are clean links,
which pairs give the two copies equal rates, which pairs split them.  Fixed 8x8 matrices only.
Also the zero-point spread of a contact's angle on simple cubic (a static sum)."""
import numpy as np, itertools
np.set_printoptions(precision=4, suppress=True, linewidth=160)

sites = list(itertools.product((0, 1), repeat=3))
idx = {s: i for i, s in enumerate(sites)}
def eta(mu, r):
    x, y, z = r
    return (1, (-1)**x, (-1)**(x+y))[mu]
def nb(r, mu):
    r = list(r); r[mu] ^= 1; return tuple(r)

def H(k):
    M = np.zeros((8, 8), complex)
    for r in sites:
        for mu in range(3):
            M[idx[r], idx[nb(r, mu)]] += eta(mu, r)*np.exp(1j*k[mu])
            M[idx[nb(r, mu)], idx[r]] += eta(mu, r)*np.exp(-1j*k[mu])
    return M
k0 = np.array([np.pi/2]*3)
print("levels at the meeting point:", np.round(np.linalg.eigvalsh(H(k0)), 12))
h = 1e-6
A = [(H(k0+h*np.eye(3)[m])-H(k0-h*np.eye(3)[m]))/(2*h) for m in range(3)]
for m in range(3):
    for n in range(m, 3):
        ac = A[m]@A[n]+A[n]@A[m]
        print(f"slopes {m}{n}: anticommutator = {ac[0,0].real:.4f} x unit ?", np.allclose(ac, ac[0, 0]*np.eye(8), atol=1e-6))

# real-linear basis of hermitian 8x8, tagged by range (number of coordinates in which the two spheres differ)
basis = []
for i, r in enumerate(sites):
    for j, s in enumerate(sites):
        if j < i: continue
        rng = sum(a != b for a, b in zip(r, s))
        if i == j:
            E = np.zeros((8, 8), complex); E[i, i] = 1; basis.append((rng, 'level', E))
        else:
            E = np.zeros((8, 8), complex); E[i, j] = 1; E[j, i] = 1; basis.append((rng, 're', E))
            E = np.zeros((8, 8), complex); E[i, j] = 1j; E[j, i] = -1j; basis.append((rng, 'im', E))

def clean_space(sel):
    B = [b for b in basis if sel(b)]
    if not B: return []
    # solve sum c_b {B_b, A_mu} = 0
    rows = []
    for (_, _, E) in B:
        v = np.concatenate([(E@A[m]+A[m]@E).ravel() for m in range(3)])
        rows.append(np.concatenate([v.real, v.imag]))
    Mx = np.array(rows).T
    u, s, vt = np.linalg.svd(Mx)
    null = vt[np.sum(s > 1e-9):]
    return [sum(c*E for c, (_, _, E) in zip(vec, B)) for vec in null]

allc = clean_space(lambda b: True)
print("\nclean links in all (64 real dims of patterns):", len(allc))
by = {}
for rng in range(4):
    cs = clean_space(lambda b, rng=rng: b[0] == rng)
    by[rng] = cs
    kinds = {}
    for knd in ('level', 're', 'im'):
        kinds[knd] = len(clean_space(lambda b, rng=rng, knd=knd: b[0] == rng and b[1] == knd))
    print(f"spanning {rng} contacts: clean links = {len(cs)}   (levels {kinds['level']}, matrix-real {kinds['re']}, matrix-imaginary {kinds['im']})")

def norm(M): return M/np.sqrt(np.trace(M@M).real/8)
def orth(Ms):
    out = []
    for M in Ms:
        for N in out: M = M - np.trace(N@M).real/8*N
        out.append(norm(M))
    return out
L = {rng: orth(by[rng]) for rng in range(4)}
names, mats = [], []
for rng in range(4):
    for n, M in enumerate(L[rng]):
        names.append(f"{rng}link#{n}"); mats.append(M)
print("\neach clean link squared is the unit matrix?", [bool(np.allclose(M@M, np.eye(8), atol=1e-8)) for M in mats])
print("\npair table: A = anticommute (equal rates sqrt(a^2+b^2)); C = commute (rates |a+b|, |a-b|); S = neither, with the rates of a+b printed")
for i in range(len(mats)):
    row = []
    for j in range(len(mats)):
        if i == j: row.append(" . "); continue
        ac = mats[i]@mats[j]+mats[j]@mats[i]; cm = mats[i]@mats[j]-mats[j]@mats[i]
        if np.allclose(ac, 0, atol=1e-8): row.append(" A ")
        elif np.allclose(cm, 0, atol=1e-8): row.append(" C ")
        else: row.append(" S ")
    print(f"{names[i]:9s}", "".join(row))
print("\nrates (absolute levels at the meeting point) of equal-weight sums of two clean links:")
for i in range(len(mats)):
    for j in range(i+1, len(mats)):
        ev = np.round(np.sort(np.abs(np.linalg.eigvalsh(mats[i]+mats[j]))), 6)
        u = sorted(set(ev))
        if len(u) > 1: print(f"  {names[i]} + {names[j]} : distinct rates {u}")

# is any pattern confined to ONE contact-count class a splitter by itself?  generic member of each class
rngs = np.random.default_rng(1)
for rng in range(4):
    if len(L[rng]) < 2: continue
    worst = 0
    for _ in range(200):
        c = rngs.normal(size=len(L[rng]))
        M = sum(ci*Mi for ci, Mi in zip(c, L[rng]))
        ev = np.abs(np.linalg.eigvalsh(M)); worst = max(worst, ev.max()-ev.min())
    print(f"class spanning {rng} contacts: largest spread of the two copies' rates over 200 random mixes = {worst:.2e}")

# a level seated on rings / on cubes (projector on the upper modes of each square or cube), staggered by sign patterns
def ring_projector(corners):
    P = np.zeros((8, 8), complex)
    ii = [idx[c] for c in corners]
    h0 = H(k0)*0
    # the ring's own hop matrix at the meeting point is the restriction of dH: use the real-space ring: build 4x4
    return ii

# ---- static sum: zero-point spread of one contact's angle on simple cubic
n = 240
q = (np.arange(n)+0.5)/n*2*np.pi - np.pi
s2 = 4*np.sin(q/2)**2
W = 0.0; G = 0.0
for a in s2:
    w2 = a + s2[:, None] + s2[None, :]
    W += np.sum(1/np.sqrt(w2)); G += np.sum(1/w2)
W /= n**3; G /= n**3
alpha = 7.2973525693e-3
print(f"\nW = <1/omega> over the zone (simple cubic) = {W:.5f}   [<1/omega^2> = {G:.5f}, known 0.25273]")
kappa = 2*np.pi/3*W
print(f"<theta^2> on a contact = (4 pi alpha/3) W = {4*np.pi*alpha/3*W:.6f};  hop reduced by 1 - kappa*alpha with kappa = (2 pi/3) W = {kappa:.4f}")
for nl in (1, 2, 3):
    print(f"  mean-contact estimate only, links differing by {nl} contacts: lighter/heavier = {nl}*kappa*alpha/2 -> ratio {2/(nl*kappa*alpha):.1f}")
