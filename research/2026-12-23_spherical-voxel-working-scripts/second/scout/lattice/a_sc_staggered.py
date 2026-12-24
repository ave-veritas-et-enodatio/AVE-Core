"""Simple cubic, half a turn through every square, doubled cell of 8 spheres.
Small fixed matrices only.  Questions:
 1. The space of rest-rate parts at the meeting (matrices anticommuting with all three slopes).
 2. How time reversal (a real pattern) sorts it; whether real patterns always hold the copies equal.
 3. Which geometric families hold the copy-splitting (time-odd) rest-rate parts.
 4. Whether a single 'pair-orbital' level gives a link to one copy only.
"""
import itertools
import numpy as np

np.set_printoptions(precision=4, suppress=True, linewidth=160)
sites = [np.array(s) for s in itertools.product((0, 1), repeat=3)]
idx = {tuple(s): i for i, s in enumerate(sites)}
E = np.eye(3, dtype=int)


def eta(x, i):
    # Kogut-Susskind signs: half a turn through every square
    if i == 0:
        return 1.0
    if i == 1:
        return (-1.0) ** x[0]
    return (-1.0) ** (x[0] + x[1])


def sign_of_step(x, step):
    """product of KS signs along a path of unit steps, starting at lattice point x"""
    s = 1.0
    x = np.array(x).copy()
    for (i, sg) in step:
        if sg > 0:
            s *= eta(x, i)
            x[i] += 1
        else:
            x[i] -= 1
            s *= eta(x, i)
    return s


def bloch_from_hops(hops, k):
    """hops: list of (a_site(tuple in cell), displacement vector, amplitude). Adds h.c."""
    H = np.zeros((8, 8), complex)
    for a, dvec, amp in hops:
        a = np.array(a)
        b = (a + dvec) % 2
        ph = np.exp(1j * np.dot(k, dvec))
        H[idx[tuple(a)], idx[tuple(b)]] += amp * ph
        H[idx[tuple(b)], idx[tuple(a)]] += np.conj(amp * ph)
    return H


def base_hops():
    hops = []
    for a in sites:
        for i in range(3):
            hops.append((tuple(a), E[i], eta(a, i)))
    return hops


k0 = np.array([np.pi / 2] * 3)
H0 = bloch_from_hops(base_hops(), k0)
print("levels at k0:", np.round(np.linalg.eigvalsh(H0), 12))
# slopes
G = []
for i in range(3):
    dk = 1e-6
    kp = k0.copy(); kp[i] += dk
    km = k0.copy(); km[i] -= dk
    G.append((bloch_from_hops(base_hops(), kp) - bloch_from_hops(base_hops(), km)) / (2 * dk))
for i in range(3):
    for j in range(3):
        ac = G[i] @ G[j] + G[j] @ G[i]
        assert np.allclose(ac, 8 * (i == j) * np.eye(8), atol=1e-6), (i, j)
print("slopes anticommute, v = 2")
X = 1j * G[0] @ G[1] @ G[2] / 8
print("hand X eigenvalues:", np.round(np.linalg.eigvalsh((X + X.conj().T) / 2), 6))

# Hermitian basis
def herm_basis(n=8):
    B = []
    for a in range(n):
        M = np.zeros((n, n), complex); M[a, a] = 1; B.append(M)
    for a in range(n):
        for b in range(a + 1, n):
            M = np.zeros((n, n), complex); M[a, b] = 1; M[b, a] = 1; B.append(M / np.sqrt(2))
            M = np.zeros((n, n), complex); M[a, b] = 1j; M[b, a] = -1j; B.append(M / np.sqrt(2))
    return B


HB = herm_basis()


def coords(M):
    return np.array([np.real(np.trace(B.conj().T @ M)) for B in HB])


# rest-rate space: null space of M -> {M,G_i}
rows = []
for B in HB:
    rows.append(np.concatenate([coords(B @ G[i] + G[i] @ B) for i in range(3)]))
A = np.array(rows).T  # maps coords of M to coords of anticommutators
u, s, vt = np.linalg.svd(A)
null = vt[np.sum(s > 1e-9):]
print("dimension of the rest-rate space:", null.shape[0])
Pm = null.T @ null  # projector onto the rest-rate space (coords)


def rest_part(V):
    c = Pm @ coords(V)
    return sum(ci * B for ci, B in zip(c, HB))


def copy_rates(M):
    """rest rates of the two copies for a rest-rate matrix M: |eigenvalues| (each 4 times -> 2 values)"""
    ev = np.sort(np.abs(np.linalg.eigvalsh(M)))
    return ev


# time reversal at k0: H(k) -> conj(H(-k)); -k0 = k0 - (pi,pi,pi): gauge matrix D = diag(exp(i pi.(r)))
eps = np.diag([(-1.0) ** (s.sum()) for s in sites])


def time_reverse(V):
    return eps @ V.conj() @ eps


# check on base hops: H(k0+q) under T
q = np.array([0.13, -0.07, 0.21])
Hq = bloch_from_hops(base_hops(), k0 + q)
Hmq = bloch_from_hops(base_hops(), k0 - q)
print("T check (should be ~0):", np.abs(time_reverse(Hq) - Hmq).max())

# families of patterns: first-order action at k0
fam = {}
# levels
fam["levels(8)"] = [np.diag([1.0 if j == i else 0.0 for j in range(8)]).astype(complex) for i in range(8)]
# contacts: real change / imaginary change (a static angle of light on the contact)
re_c, im_c = [], []
for a in sites:
    for i in range(3):
        re_c.append(bloch_from_hops([(tuple(a), E[i], eta(a, i))], k0))
        im_c.append(bloch_from_hops([(tuple(a), E[i], 1j * eta(a, i))], k0))
fam["contact real(24)"] = re_c
fam["contact angle, i.e. imaginary(24)"] = im_c
# second neighbours (face diagonals): 48 bonds per cell
re_2, im_2 = [], []
for a in sites:
    for (i, j) in ((0, 1), (1, 2), (0, 2)):
        for sj in (1, -1):
            d = E[i] + sj * E[j]
            re_2.append(bloch_from_hops([(tuple(a), d, 1.0)], k0))
            im_2.append(bloch_from_hops([(tuple(a), d, 1j)], k0))
fam["second neighbour real(48)"] = re_2
fam["second neighbour imaginary(48)"] = im_2
# straight two-step (distance 2 along an axis): 24 per cell
re_s, im_s = [], []
for a in sites:
    for i in range(3):
        re_s.append(bloch_from_hops([(tuple(a), 2 * E[i], 1.0)], k0))
        im_s.append(bloch_from_hops([(tuple(a), 2 * E[i], 1j)], k0))
fam["straight two-step real(24)"] = re_s
fam["straight two-step imaginary(24)"] = im_s
# body diagonals: 32 per cell
re_3, im_3 = [], []
for a in sites:
    for sy in (1, -1):
        for sz in (1, -1):
            d = E[0] + sy * E[1] + sz * E[2]
            re_3.append(bloch_from_hops([(tuple(a), d, 1.0)], k0))
            im_3.append(bloch_from_hops([(tuple(a), d, 1j)], k0))
fam["body diagonal real(32)"] = re_3
fam["body diagonal imaginary(32)"] = im_3


def span_dim(mats, tol=1e-9):
    if not mats:
        return 0, None
    C = np.array([coords(M) for M in mats])
    s = np.linalg.svd(C, compute_uv=False)
    return int(np.sum(s > tol)), C


print("\nfamily: independent actions | rest-rate parts | T-even? ")
rest_spaces = {}
for name, mats in fam.items():
    d_all, _ = span_dim(mats)
    rp = [rest_part(M) for M in mats]
    d_rest, C = span_dim(rp)
    # T parity of the family (physical patterns: a real pattern is T-even by construction)
    par = max(np.abs(time_reverse(M) - M).max() for M in mats), max(np.abs(time_reverse(M) + M).max() for M in mats)
    rest_spaces[name] = rp
    print(f"  {name:36s} {d_all:3d} | {d_rest:2d} | dev from T-even {par[0]:.1e}, from T-odd {par[1]:.1e}")

# T-even and T-odd subspaces of the rest-rate space
mass_basis = [sum(ci * B for ci, B in zip(v, HB)) for v in null]
Tmat = np.array([[np.real(np.trace(Mi.conj().T @ time_reverse(Mj))) for Mj in mass_basis] for Mi in mass_basis])
w, V = np.linalg.eigh((Tmat + Tmat.T) / 2)
print("\nT acting on the 8 rest-rate parts, eigenvalues:", np.round(w, 6))
even = [sum(V[i, j] * mass_basis[i] for i in range(8)) for j in range(8) if w[j] > 0.5]
odd = [sum(V[i, j] * mass_basis[i] for i in range(8)) for j in range(8) if w[j] < -0.5]
print("T-even rest-rate parts:", len(even), " T-odd:", len(odd))


def max_contrast(mats, trials=4000, seed=1):
    rng = np.random.default_rng(seed)
    best = 0
    for _ in range(trials):
        c = rng.normal(size=len(mats))
        M = sum(ci * Mi for ci, Mi in zip(c, mats))
        r = copy_rates(M)
        m1, m2 = r[0], r[-1]
        best = max(best, (m2 - m1) / (m2 + m1))
    return best


print("largest contrast of the copies over mixtures of T-even parts:", f"{max_contrast(even):.2e}")
print("largest contrast over mixtures of T-odd parts:", f"{max_contrast(odd):.2e}")
print("largest contrast over mixtures of all eight:", f"{max_contrast(even + odd):.4f}")

# which T-odd parts split the copies when added to the two-colour level?
beta = rest_part(eps.astype(complex))
print("\ntwo-colour level is a pure rest-rate part:", np.abs(beta - eps).max() < 1e-9)
for j, Mo in enumerate(odd):
    Mo = Mo / np.sqrt(np.real(np.trace(Mo @ Mo)) / 8)
    comm = np.abs(beta @ Mo - Mo @ beta).max()
    acomm = np.abs(beta @ Mo + Mo @ beta).max()
    r = copy_rates(beta + 0.5 * Mo)
    print(f"  T-odd part {j}: commutes with two-colour level {comm<1e-9}, anticommutes {acomm<1e-9}; rates with level 1 + 0.5 of it:",
          np.round(np.unique(np.round(r, 6)), 4))

# in which geometric families do the T-odd rest-rate parts lie?
print("\nrest-rate parts by family (dimension), and overlap with T-odd space:")
for name, rp in rest_spaces.items():
    d, C = span_dim(rp)
    if d == 0:
        continue
    # dimension of the span within T-odd / T-even
    Co = np.array([[np.real(np.trace(Mo.conj().T @ M)) for Mo in odd] for M in rp])
    Ce = np.array([[np.real(np.trace(Me.conj().T @ M)) for Me in even] for M in rp])
    print(f"  {name:36s} total {d}, in T-even {int(np.sum(np.linalg.svd(Ce, compute_uv=False) > 1e-9))}, in T-odd {int(np.sum(np.linalg.svd(Co, compute_uv=False) > 1e-9))}")

# splitting parts commuting with beta among T-odd, and their family
print("\nT-odd parts commuting with the two-colour level (these split the copies):")
odd_c = []
# diagonalise the action M -> beta M beta on the odd space
S = np.array([[np.real(np.trace(Mi.conj().T @ (beta @ Mj @ beta))) for Mj in odd] for Mi in odd]) / np.array(
    [[np.sqrt(np.real(np.trace(Mi @ Mi)) * np.real(np.trace(Mj @ Mj))) for Mj in odd] for Mi in odd])
w2, V2 = np.linalg.eigh((S + S.T) / 2)
print("  eigenvalues of conjugation by the two-colour level on the T-odd space:", np.round(w2, 6))
odd_comm = [sum(V2[i, j] * odd[i] for i in range(len(odd))) for j in range(len(odd)) if w2[j] > 0.5]
odd_anti = [sum(V2[i, j] * odd[i] for i in range(len(odd))) for j in range(len(odd)) if w2[j] < -0.5]
print("  commuting:", len(odd_comm), " anticommuting:", len(odd_anti))
for name, mats in fam.items():
    # overlap of raw family actions with the commuting T-odd parts
    Cc = np.array([[np.real(np.trace(Mo.conj().T @ M)) for Mo in odd_comm] for M in mats])
    Ca = np.array([[np.real(np.trace(Mo.conj().T @ M)) for Mo in odd_anti] for M in mats]) if odd_anti else np.zeros((1, 1))
    print(f"  {name:36s} reaches {int(np.sum(np.linalg.svd(Cc, compute_uv=False) > 1e-9))} of the {len(odd_comm)} splitting parts, "
          f"{int(np.sum(np.linalg.svd(Ca, compute_uv=False) > 1e-9))} of the {len(odd_anti)} others")

np.save("sc_G.npy", np.array(G))
np.save("sc_odd_comm.npy", np.array(odd_comm))
np.save("sc_beta.npy", beta)
