"""Diamond with the turning two-step hop, in the cube cell (8 spheres, 16 contacts, 16 levels).
The three X meetings fold to k = 0: a 12-fold meeting = three four-part copies.
Fixed 16x16 matrices.  Questions (outcomes not known beforehand):
 (i)  do period-doubling patterns of contact strength give clean links BETWEEN copies?
 (ii) what does a single changed contact in each cube cell do (one copy linked, two not)?
 (iii) what do patterns that keep a three-fold axis give (1+2)?"""
import itertools
import numpy as np
np.set_printoptions(precision=5, suppress=True, linewidth=180)
sig = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
dvec = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / 4.0
fcc = np.array([[0, 0, 0], [0, .5, .5], [.5, 0, .5], [.5, .5, 0]])
pos = [f for f in fcc] + [f + dvec[0] for f in fcc]      # 0..3 A, 4..7 B
def find(p):
    for i, q in enumerate(pos):
        dlt = (p - q) - np.round(p - q)
        if np.abs(dlt).max() < 1e-9:
            return i
    raise ValueError
contacts = []   # (A index, B index, bond vector)
for a in range(4):
    for n in range(4):
        contacts.append((a, find(pos[a] + dvec[n]), dvec[n], n))
LAM = 0.125   # one speed (computed in b_diamond_three_valleys.py)

def H(k, strength=None, level=None, scale_two_step=False):
    s = np.ones(16) if strength is None else strength
    h = np.zeros((16, 16), complex)
    nbr = {i: [] for i in range(8)}
    for c, (a, b, dv, n) in enumerate(contacts):
        ph = np.exp(1j * k @ dv)
        h[2 * a:2 * a + 2, 2 * b:2 * b + 2] += s[c] * ph * np.eye(2)
        h[2 * b:2 * b + 2, 2 * a:2 * a + 2] += s[c] * np.conj(ph) * np.eye(2)
        nbr[a].append((b, dv, c)); nbr[b].append((a, -dv, c))
    for i in range(8):
        for (mid, d1, c1) in nbr[i]:
            for (j, d2, c2) in nbr[mid]:
                if np.allclose(d1 + d2, 0):
                    continue
                w = (s[c1] * s[c2]) if scale_two_step else 1.0
                cr = np.cross(d1, d2)
                amp = 1j * 16 * LAM * w * sum(cr[x] * sig[x] for x in range(3)) * np.exp(1j * k @ (d1 + d2))
                h[2 * i:2 * i + 2, 2 * j:2 * j + 2] += amp
    if level is not None:
        for i in range(8):
            h[2 * i:2 * i + 2, 2 * i:2 * i + 2] += level[i] * np.eye(2)
    assert np.abs(h - h.conj().T).max() < 1e-12
    return h

e0, v0 = np.linalg.eigh(H(np.zeros(3)))
print("levels at k=0 in the cube cell:", np.round(e0, 8))
Z = v0[:, np.abs(e0) < 1e-9]
print("size of the meeting space:", Z.shape[1])
G = []
for i in range(3):
    q = np.zeros(3); q[i] = 1e-6
    G.append(Z.conj().T @ ((H(q) - H(-q)) / 2e-6) @ Z)
worst = max(np.abs(G[i] @ G[j] + G[j] @ G[i] - 2 * (i == j) * np.eye(12)).max() for i in range(3) for j in range(3))
print("slopes satisfy G_iG_j + G_jG_i = 2 delta_ij (one speed 1) to", f"{worst:.1e}")

def split(V):
    """rest-rate part R (anticommutes with all slopes), level part L (commutes with all), remainder"""
    # projector onto anticommuting part: R = (1/8) sum over the group generated ... use direct averaging:
    # A -> (A - G_i A G_i)/2 keeps the part anticommuting with G_i (G_i^2 = 1)
    R = V.copy(); L = V.copy()
    for i in range(3):
        R = (R - G[i] @ R @ G[i]) / 2
        L = (L + G[i] @ L @ G[i]) / 2
    return R, L, V - R - L

def rates(R):
    ev = np.sort(np.abs(np.linalg.eigvalsh((R + R.conj().T) / 2)))
    return ev[::4]

def action(strength=None, level=None, scale=False, h=1e-6):
    base = np.ones(16)
    sp = base + h * (strength if strength is not None else 0)
    sm = base - h * (strength if strength is not None else 0)
    lp = h * level if level is not None else None
    lm = -h * level if level is not None else None
    V = (H(np.zeros(3), sp, lp, scale) - H(np.zeros(3), sm, lm, scale)) / (2 * h)
    return Z.conj().T @ V @ Z

def report(name, **kw):
    V = action(**kw)
    R, L, rem = split(V)
    n = lambda M: np.sqrt(np.real(np.trace(M @ M.conj().T)))
    print(f"{name:62s} rest-rate {n(R):.4f} level {n(L):.4f} remainder {n(rem):.4f} | copies' rates {np.round(rates(R), 5)}")
    return R

print("\n-- single objects --")
e = np.eye(16)
report("one contact in each cube cell stronger", strength=e[0])
report("the same, two-step hops through it scaled too", strength=e[0], scale=True)
report("one kind of contact (all four of direction 0) stronger", strength=np.array([1.0 if c[3] == 0 else 0 for c in contacts]))
report("contacts in proportion to u.d, u along z", strength=np.array([4 * c[2][2] for c in contacts]))
report("one sphere in each cube cell raised", level=np.eye(8)[0])
report("two colours of sphere, level +1 / -1", level=np.array([1, 1, 1, 1, -1, -1, -1, -1.0]))
report("all contacts at one sphere stronger", strength=np.array([1.0 if c[0] == 0 else 0 for c in contacts]))
report("the same with two-step hops scaled", strength=np.array([1.0 if c[0] == 0 else 0 for c in contacts]), scale=True)

print("\n-- families: how many independent clean links --")
def fam_dim(mats):
    Rs = [split(V)[0] for V in mats]
    C = np.array([np.concatenate([M.real.ravel(), M.imag.ravel()]) for M in Rs])
    Call = np.array([np.concatenate([M.real.ravel(), M.imag.ravel()]) for M in mats])
    clean = 0
    # clean links: combinations whose level part and remainder vanish
    Rest = np.array([np.concatenate([(V - split(V)[0]).real.ravel(), (V - split(V)[0]).imag.ravel()]) for V in mats])
    u, s, vt = np.linalg.svd(Rest)
    nullv = vt[np.sum(s > 1e-7):] if Rest.shape[0] > np.sum(s > 1e-7) else np.zeros((0, len(mats)))
    cl = [sum(c * V for c, V in zip(nv, mats)) for nv in nullv]
    cl = [M for M in cl if np.abs(M).max() > 1e-7]
    Ccl = np.array([np.concatenate([M.real.ravel(), M.imag.ravel()]) for M in cl]) if cl else np.zeros((1, 1))
    return int(np.sum(np.linalg.svd(Call, compute_uv=False) > 1e-7)), int(np.sum(np.linalg.svd(C, compute_uv=False) > 1e-7)), int(np.sum(np.linalg.svd(Ccl, compute_uv=False) > 1e-7)), cl
cont = [action(strength=e[c]) for c in range(16)]
lev = [action(level=np.eye(8)[i]) for i in range(8)]
for name, mats in (("16 contact strengths", cont), ("8 sphere levels", lev), ("both", cont + lev)):
    a, b, c, cl = fam_dim(mats)
    print(f"{name:22s}: independent actions {a}, rest-rate parts {b}, clean links {c}")
a, b, c, cl = fam_dim(cont + lev)
# can clean links give three different rates?  and do any two clean links fail to anticommute to a multiple of 1?
rng = np.random.default_rng(1)
best = None
for t in range(2000):
    co = rng.normal(size=len(cl))
    M = sum(x * y for x, y in zip(co, cl))
    r = rates(M)
    if best is None or (r[0] / r[2]) < best[0]:
        best = (r[0] / r[2], r)
print("random mixtures of clean links: the three rates are in general", np.round(best[1], 4), "(smallest ratio found", round(best[0], 5), ")")
np.save("dia_clean.npy", np.array(cl)); np.save("dia_G.npy", np.array(G))
