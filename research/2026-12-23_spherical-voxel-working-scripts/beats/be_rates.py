"""Q2039, Q2040, Q2042, Q2043. Time as beats counted: what counting alone gives, whether the order of two
neighbors' beats can be told, the sign of the tie to the own last beat, and whether a beat left free
settles at a length of one spacing. Only levels of tables and shares are worked, nothing is stepped.
"""
import itertools

import numpy as np
import scipy.sparse as sp

rng = np.random.default_rng(2039)
eps3 = np.zeros((3, 3, 3))
for i, j, k in itertools.permutations(range(3)):
    eps3[i, j, k] = np.linalg.det(np.eye(3)[[i, j, k]])

# ---- Q2039: pulses that cross one wall a beat
print("Q2039. Pulses on a net with six neighbors, one wall a beat, nothing lost")
ports6 = [(i, s) for i in range(3) for s in (1, -1)]
S6 = np.ones((6, 6)) / 3 - np.eye(6)
ports12 = [(i, s, j) for i in range(3) for s in (1, -1) for j in range(3) if j != i]
S12 = np.zeros((12, 12))
for b, (i, s, j) in enumerate(ports12):
    k = 3 - i - j
    for a, (p, t, q) in enumerate(ports12):
        S12[b, a] += 0.5 * (q == j) - (p == i and t == -s and q == j)
        if k not in (p, q):                                              # the turning current round k
            S12[b, a] += s * eps3[i, j, k] * 0.5 * (-t * eps3[p, q, k])
for name, S in (("plain wave, 6 pulses", S6), ("light, 12 pulses", S12)):
    print(f"   {name}: energy kept to {np.abs(S.T @ S - np.eye(len(S))).max():.0e}")


def beat(S, ports, k):
    """One beat: share out what has come in, then hand it across the walls."""
    n = len(ports)
    C = np.zeros((n, n), complex)
    for b, p in enumerate(ports):
        i, s, rest = p[0], p[1], p[2:]
        C[ports.index((i, -s) + rest), b] = np.exp(-1j * s * k[i])       # what leaves on one side comes in on the other
    return C @ S


for name, S, ports, many in (("plain wave", S6, ports6, 1), ("light", S12, ports12, 2)):
    out = []
    for _ in range(100):
        u = rng.normal(size=3)
        u /= np.linalg.norm(u)
        w = np.angle(np.linalg.eigvals(beat(S, ports, 0.01 * u)))
        w = np.sort(w[(w > 1e-5) & (w < 0.1)])
        assert len(w) == many
        out.append(w / 0.01)
    out = np.array(out)
    print(f"   {name}: pace {out.min():.6f} to {out.max():.6f} walls a beat in 100 directions ({many} wave{'s' if many > 1 else ''} each)")

# ---- Q2040: two orders of beats on a row
print("\nQ2040. A row of 4,000 voxels: first N then M beats against first M then N, small numbers of beats")
n = 4000
x = np.arange(n)
q = 2 * np.pi / n
N, M = 1 + 0.4 * np.cos(q * x), 1 + 0.4 * np.sin(q * x)                  # how far each voxel's count runs on
area = N * 0.4 * q * np.cos(q * x) + M * 0.4 * q * np.sin(q * x)         # N dM/dx - M dN/dx
right = sp.csr_matrix((np.ones(n), (x, (x + 1) % n)), (n, n))


def walls(N, c):
    """Pull across the walls, each wall's energy shared half and half by its two voxels."""
    w = 0.5 * (N + np.roll(N, -1)) * c * c
    return sp.diags(w + np.roll(w, 1)) - sp.diags(w) @ right - (sp.diags(w) @ right).T


def hop(N, c):
    """An electron half that runs to the right."""
    w = 0.5 * (N + np.roll(N, -1)) * c / 2
    return -1j * (sp.diags(w) @ right - (sp.diags(w) @ right).T)


for wave in (200, 20):
    k = 2 * np.pi / wave
    f = np.cos(k * x)
    df = 0.5 * (np.roll(f, -1) - np.roll(f, 1))
    ratio = {}
    for c in (1.0, 0.99):
        D = sp.diags(M) @ walls(N, c) @ f - sp.diags(N) @ walls(M, c) @ f
        ratio["light", c] = (D @ (area * df)) / ((area * df) @ (area * df))
        psi = np.exp(1j * k * x)
        dpsi = 0.5 * (np.roll(psi, -1) - np.roll(psi, 1))
        E = -(hop(N, c) @ (hop(M, c) @ psi) - hop(M, c) @ (hop(N, c) @ psi))
        ratio["electron half", c] = (np.vdot(area * dpsi, E) / np.vdot(area * dpsi, area * dpsi)).real
    print(f"   waves {wave} voxels long: shift over (area between the two orders), light {ratio['light', 1.0]:.5f}, electron half {ratio['electron half', 1.0]:.5f};"
          f" with a top speed 1 in 100 lower {ratio['electron half', 0.99]:.5f}, smaller by {100 * (1 - ratio['electron half', 0.99] / ratio['electron half', 1.0]):.3f} in 100")

# ---- Q2042: the sign of the tie to the own last beat
print("\nQ2042. A film in which the own last beat pushes as hard as g neighbors pull")
m = 160
s = np.sin((np.arange(m) + 0.5) * np.pi / m) ** 2                         # sin^2(k/2) over one turn of k
grow = lambda g, top=1.0: (s[:, None, None] + s[None, :, None] + s[None, None, :] > g * top).mean()
print("   six neighbors:", ", ".join(f"g = {g}: {100 * grow(g):.1f} in 100 of all waves grow" for g in (1, 1.5, 2, 2.5, 2.9, 3)))
a = (np.arange(m) + 0.5) * 2 * np.pi / m
kx, ky, kz = np.meshgrid(a, a, a, indexing="ij")
f4 = np.abs(1 + np.exp(1j * kx) + np.exp(1j * ky) + np.exp(1j * kz))      # four neighbors, diamond's net
print("   four neighbors:", ", ".join(f"g = {g}: {50 * ((4 + f4 > 4 * g).mean() + (4 - f4 > 4 * g).mean()):.1f} in 100" for g in (1, 1.5, 1.9, 2)))
print(f"   the same sign as a neighbor's: every wave grows; a wave w long by exp(2 pi) = {np.exp(2 * np.pi):.0f} times while light crosses w")
print("   in the sum with equal grips cosh E = 1 + sum of (1 - cos k), never under one: one real level for every wave (identity)")

# ---- Q2043: a beat whose length is left free
print("\nQ2043. How the vacuum's weight changes when a beat is made longer and the spacings shorter, as many beats for each stretch of room and time")


def push(m, step=0.05):
    """Second derivative of minus the logarithm of the weight for each beat of each voxel, by the ratio of grips."""
    a = (np.arange(m) + 0.5) * 2 * np.pi / m
    y, z = 1 - np.cos(a), np.sin(a) ** 2
    three = np.stack(np.meshgrid(a, a, a, indexing="ij"), -1).reshape(-1, 3)
    three = three[(three[:, 0] <= three[:, 1]) & (three[:, 1] <= three[:, 2])]
    copies = np.array([len(set(itertools.permutations(t))) for t in map(tuple, np.round(three, 9))]) if m <= 24 else None
    if copies is None:
        same01, same12 = np.isclose(three[:, 0], three[:, 1]), np.isclose(three[:, 1], three[:, 2])
        copies = np.where(same01 & same12, 1, np.where(same01 | same12, 3, 6))
    Y, Z = (1 - np.cos(three)).sum(1), (np.sin(three) ** 2).sum(1)
    g = {}
    for e in (-step, 0.0, step):
        ct, cr = np.exp(3 * e / 8), np.exp(-e / 8)                        # one over the beat's length, one over the spacing
        light = electron = 0.0
        for yt, zt in zip(y, z):
            light += (copies * np.log(ct**2 * 2 * yt + cr**2 * 2 * Y)).sum()
            electron += (copies * np.log((ct * yt + cr * Y) ** 2 + ct**2 * zt + cr**2 * Z)).sum()
        g[e] = np.array([light, -2 * electron]) / m**4                    # two waves at a half each; four states of the electron
    return (g[step] + g[-step] - 2 * g[0.0]) / step**2


for m in (16, 24, 32, 48):
    l, e = push(m)
    print(f"   {m}^4 waves: light {l:+.5f}, one electron {e:+.5f}; the electron pushes {-e / l:.4f} times as strongly as light pulls")
print(f"   all known kinds, 12 like light and 22.5 electrons' worth: {-22.5 * e / 12 / l:.2f} times")
