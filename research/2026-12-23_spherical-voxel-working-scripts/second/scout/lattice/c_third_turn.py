"""Simple cubic with a THIRD of a turn through every square (flux along the body diagonal).
The translations then close only up to a cube root of one, and every level comes in threes.
Question (outcome not known beforehand): at one-third or two-thirds filling, does the sea's top
touch the empty levels at points only?"""
import itertools
import numpy as np
phi = 2 * np.pi / 3
cell = [(x, y) for x in range(3) for y in range(3)]
ix = {c: i for i, c in enumerate(cell)}

def H(k, phi=phi):
    h = np.zeros((9, 9), complex)
    for (x, y) in cell:
        a = ix[(x, y)]
        # hop +x, phase 0
        b = ix[((x + 1) % 3, y)]
        h[a, b] += np.exp(1j * k[0]); h[b, a] += np.exp(-1j * k[0])
        # hop +y, phase phi*x
        b = ix[(x, (y + 1) % 3)]
        amp = np.exp(1j * (phi * x + k[1]))
        h[a, b] += amp; h[b, a] += np.conj(amp)
        # hop +z, phase phi*(y-x), same site in the 3x3x1 cell
        h[a, a] += 2 * np.cos(phi * (y - x) + k[2])
    return h

# flux check through the three kinds of square, by the phases themselves
print("levels at k=0:", np.round(np.linalg.eigvalsh(H(np.zeros(3))), 5))
# degeneracy by threes at a random k
k = np.array([0.31, -0.57, 1.13])
print("levels at a random k (expect each three times):", np.round(np.linalg.eigvalsh(H(k)), 6))

def gaps(k):
    e = np.linalg.eigvalsh(H(k))
    return e[3] - e[2], e[6] - e[5], e

# scan: reduced zone is kx, ky in [0, 2pi/3), kz in [0, 2pi)
n = 36
best = [(9, None), (9, None)]
lo = [np.inf, -np.inf, np.inf, -np.inf, np.inf, -np.inf]
for a, b, c in itertools.product(np.linspace(0, 2 * np.pi / 3, n, endpoint=False), np.linspace(0, 2 * np.pi / 3, n, endpoint=False), np.linspace(0, 2 * np.pi, n, endpoint=False)):
    g1, g2, e = gaps(np.array([a, b, c]))
    if g1 < best[0][0]: best[0] = (g1, (a, b, c))
    if g2 < best[1][0]: best[1] = (g2, (a, b, c))
    lo = [min(lo[0], e[0]), max(lo[1], e[2]), min(lo[2], e[3]), max(lo[3], e[5]), min(lo[4], e[6]), max(lo[5], e[8])]
print("band extents (lowest three / middle three / top three):", np.round(lo, 4))
print("least direct gap found on the grid, 1/3 filling:", best[0], " 2/3 filling:", best[1])

def refine(k, which):
    k = np.array(k, float); step = 0.05
    f = lambda kk: gaps(kk)[which]
    for it in range(500):
        cur = f(k); mv = None
        for s in itertools.product((-1, 0, 1), repeat=3):
            kk = k + step * np.array(s)
            v = f(kk)
            if v < cur - 1e-15:
                cur, mv = v, kk
        if mv is None: step /= 2
        else: k = mv
        if step < 1e-10: break
    return f(k), k
for which in (0, 1):
    g, kk = refine(best[which][1], which)
    e = np.linalg.eigvalsh(H(kk))
    print(f"filling {which+1}/3: refined least direct gap {g:.3e} at k = {np.round(kk, 5)}, levels there {np.round(e, 5)}")
    # is the band overlap indirect (a surface) or do the sets of levels just touch?
