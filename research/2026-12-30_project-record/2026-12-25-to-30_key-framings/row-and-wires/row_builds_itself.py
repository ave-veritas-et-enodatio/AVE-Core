"""Does a row of waves at a port find its own strong and weak steps? My own short check of the simulation thread's
numbers of December 25, 17:27 Pacific (section 9ZE on the branch). Plain rounds of "each step = what it was given + pull x
its own traffic", with singular values, on a grid of my own. Energies in beats (hbar c / d).

One kind of particle, a cubic net with spacing one, places n = 1..N in each voxel, each with a left and a right wave of two
spins. Left n to right n+1: a strong step a. Right n to left n+1: a weak step b. Walls: tie t times the sum of (1 - cos k).
Put in: t, the even tie g given to each step, the pull U, levels filled to the half.
"""
import numpy as np
t = 0.75 * (2 / np.sqrt(3)) / 1.232            # the wall tie used on the branch, 0.703 beats
A, B = 0.9 * t, 0.9 / 2.45 * t                 # the two steps that had been put in by hand
BEAT_J, BEAT_EV = 903.3, 5.638e21              # a beat for voxels 3.5e-29 m apart

def grid(L):
    k = 2 * np.pi * (np.arange(L) + 0.5) / L
    kx, ky, kz = np.meshgrid(k, k, k, indexing="ij")
    S = np.sin(kx)**2 + np.sin(ky)**2 + np.sin(kz)**2
    T = t * (3 - np.cos(kx) - np.cos(ky) - np.cos(kz))
    key = np.round(np.stack([S.ravel(), T.ravel()], 1), 12)
    u, c = np.unique(key, axis=0, return_counts=True)
    return u[:, 0], u[:, 1], c / c.sum()

def row(T, a, b, m=0.0):
    N = len(a) + 1; W = np.zeros((len(T), N, N)); i = np.arange(N)
    W[:, i, i] = T[:, None] + m; W[:, i[:-1], i[1:]] = -a; W[:, i[1:], i[:-1]] = -b
    return W

def answer(S, T, w, a, b):
    U, s, Vt = np.linalg.svd(row(T, a, b)); r = np.sqrt(S[:, None] + s**2)
    E = -2 * float(w @ r.sum(1))
    G = np.einsum("k,knj,kj,kjm->nm", w, U, s / r, Vt)
    i = np.arange(len(a)); return E, -G[i, i + 1], -G[i + 1, i]

def settle(S, T, w, N, pull, given, start, rounds=4000, tol=1e-12):
    a, b = start
    for n in range(rounds):
        E, Xa, Xb = answer(S, T, w, a, b)
        na, nb = given + pull * Xa, given + pull * Xb
        step = max(np.abs(na - a).max(), np.abs(nb - b).max())
        a, b = a + 0.7 * (na - a), b + 0.7 * (nb - b)
        if step < tol: break
    E, Xa, Xb = answer(S, T, w, a, b)
    return a, b, E + (((a - given)**2).sum() + ((b - given)**2).sum()) / pull, n

def least(a, b, m=0.0):
    return np.linalg.svd(row(np.zeros(1), a, b, m)[0], compute_uv=False)[::-1]

if __name__ == "__main__":
    S, T, w = grid(12); print("waves of my own on the grid:", len(w), " wall tie %.4f, steps put in %.4f and %.4f" % (t, A, B))
    # 1. what one more place gives off, with the steps that were put in
    E = {N: answer(S, T, w, np.full(N - 1, A), np.full(N - 1, B))[0] for N in (4, 5, 10, 11, 20, 21, 28, 29)}
    for N in (4, 10, 20, 28): print("one place more than %2d gives off %.4f beats, %.0f J" % (N, E[N] - E[N + 1], (E[N] - E[N + 1]) * BEAT_J))
    # 2. what even tie and pull fit the two steps in the middle of a long row
    _, Xa, Xb = answer(S, T, w, np.full(39, A), np.full(39, B)); xa, xb = Xa[19], Xb[19]
    U = (A - B) / (xa - xb); g = A - U * xa
    print("traffic %.4f on the strong step, %.4f on the weak. Pull that fits %.4f beats, even tie given %.4f" % (xa, xb, U, g))
    # 3. from chance starts, with that pull
    rng = np.random.default_rng(3)
    for N in (14, 28):
        for tr in range(4):
            st = (g + 0.4 * rng.random(N - 1), g + 0.4 * rng.random(N - 1))
            a, b, F, n = settle(S, T, w, N, U, g, st)
            s = least(a, b); mid = N // 2 - 1
            print("N %2d start %d: middle steps %.4f and %.4f, ends %.4f and %.4f, least level %.3g beats = %.1f dB under a beat (%d rounds)" % (N, tr, a[mid], b[mid], a[0], b[0], s[0], -20 * np.log10(s[0]), n))
    # 4. a little more or less pull
    base = None
    for f in (0.99, 1.0, 1.0034, 1.01):
        a, b, F, n = settle(S, T, w, 28, f * U, g, (np.full(27, A), np.full(27, B)))
        s = least(a, b)[0]; base = base or {}; base[f] = s
        print("pull x %.4f: least level %.3g beats, %.1f dB, %.3g of the one that fits" % (f, s, -20 * np.log10(s), s / base[1.0] if 1.0 in base else np.nan))
    print("1 percent more pull makes the row's leak %.0f times smaller" % (base[1.0] / base[1.01]))
    # 5. one voxel by itself: no neighbors, so no S and no T
    S0, T0, w0 = np.zeros(1), np.zeros(1), np.ones(1)
    best = None
    for tr in range(12):
        st = (g + 0.4 * rng.random(27), g + 0.4 * rng.random(27))
        a, b, F, n = settle(S0, T0, w0, 28, U, g, st)
        if best is None or F < best[0]: best = (F, a, b, least(a, b)[0])
    print("one voxel alone: steps left to right", np.round(best[1][:6], 3), "right to left", np.round(best[2][:6], 3), "least level %.3g beats" % best[3])
    # 6. where the arrow sets in, on a row of 28
    for f in (0.95, 0.97, 0.98, 0.985, 0.99):
        a, b, F, n = settle(S, T, w, 28, f * U, g, (np.full(27, A), np.full(27, B)), rounds=6000, tol=1e-10)
        print("pull %.4f (x %.3f): middle steps %.4f, %.4f" % (f * U, f, a[13], b[13]))
    # 7. known forces against the pull that is needed
    for name, x in (("color", 0.059), ("light", 0.014)): print("%s pulls %.0f times too weakly" % (name, 2.187 / x))
