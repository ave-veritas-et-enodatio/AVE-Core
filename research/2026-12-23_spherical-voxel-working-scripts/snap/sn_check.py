"""A second code for the main numbers of this folder. The first one goes by singular values and by formulas for small changes; this one lays the pattern out on a ring (or an open row) of real
places, writes the whole table with both hands and both spins at each wave, and adds up its levels. No symmetry used. Small changes by small differences.
Same coarse grid for both (10 by 10 by 10 waves, 12 places), so the numbers have to agree to the last digits that differences allow.
Writes out/check.txt by way of sn_all.sh."""
from multiprocessing import Pool

import sn_row as sn
from sn_row import np, sb

import sb_steps as st
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import minimize_scalar

SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
L, N = 10, 12


def table(k, a, b, own=1.0, ring=True):
    """Order: place, hand, spin. a[n]: left n to right n+1, b[n]: right n to left n+1; on a ring with half a turn at the seam"""
    n = len(a) if ring else len(a) + 1
    H = np.zeros((n, 2, 2, n, 2, 2), complex)
    K = sum(np.sin(x) * s for x, s in zip(k, SIG))
    T = own * sb.TIE * (3 - np.cos(k).sum())
    one = np.eye(2)
    for i in range(n):
        H[i, 0, :, i, 0, :] += K
        H[i, 1, :, i, 1, :] -= K
        H[i, 0, :, i, 1, :] += T * one
        H[i, 1, :, i, 0, :] += T * one
    for i in range(len(a)):
        j, f = (i + 1) % n, -1.0 if ring and i == n - 1 else 1.0
        for p, q, t in ((0, 1, a[i]), (1, 0, b[i])):
            H[i, p, :, j, q, :] -= f * t * one
            H[j, q, :, i, p, :] -= f * t * one
    return H.reshape(4 * n, 4 * n)


def part(job):
    ks, a, b, own, ring = job
    e = 0.0
    for k in ks:
        w = np.linalg.eigvalsh(table(k, a, b, own, ring))
        e += w[:len(w) // 2].sum()
    return e


def energy(pool, a, b, own=1.0, ring=True, alone=False):
    x = 2 * np.pi * (np.arange(L) + 0.5) / L
    ks = np.array([[0, 0, 0]]) if alone else np.array([[p, q, r] for p in x for q in x for r in x])
    return sum(pool.map(part, [(c, np.asarray(a, float), np.asarray(b, float), own, ring) for c in np.array_split(ks, 1 if alone else 8)])) / len(ks)


def main():
    c, x, one = sn.C, sn.LEAN, np.ones(N)
    grid = sb.waves(L)
    say = lambda name, mine, first: print(f"{name}: second code {mine:.9g}, first {first:.9g}, apart {mine - first:+.1e}")  # noqa: E731
    with Pool(4) as p:
        even = energy(p, c * one, c * one)
        say("filled levels of the even row, beats a place", even / N, sn.slopes(grid, 2 * c, 0.0, count=N)[0])
        say("  at the trial's lean", energy(p, c * np.exp(x) * one, c * np.exp(-x) * one) / N, sn.lean(grid, c, x, count=N)[0])
        h = 1e-3
        own = -(energy(p, c * one, c * one, np.exp(h)) - energy(p, c * one, c * one, np.exp(-h))) / (2 * h) / N
        say("loss for each unit of ln(own ties)", own, sn.slopes(grid, 2 * c, 0.0, count=N)[1])
        st.S0 = 2 * c
        bend = c * sn.slopes(grid, 2 * c, 0.0, count=N)[2]
        turn = np.where(np.arange(N) % 2 == 0, 1.0, -1.0)
        h = 0.02
        second = lambda f: -(f(h) + f(-h) - 2 * even) / (2 * h * h) / N       # noqa: E731
        at = lambda P: st.answer((np.zeros(3), P, L, N))                      # noqa: E731
        say("a slide or a lean alike everywhere gives way under", second(lambda y: energy(p, c * np.exp(y) * one, c * np.exp(-y) * one)), 2 * c * c * at(0.0)["arrow"] + bend)
        say("a lean that turns over from gap to gap", second(lambda y: energy(p, c * np.exp(y * turn), c * np.exp(-y * turn))), 2 * c * c * at(np.pi)["arrow"] + bend)
        say("whole places in turn, pairs", second(lambda y: energy(p, c * np.exp(y * turn), c * np.exp(y * turn))), 2 * c * c * at(np.pi)["plain"] + bend)
        up = np.full(14, x)
        flip = up.copy(); flip[7:] *= -1                                                                      # noqa: E702
        E = [energy(p, c * np.exp(y), c * np.exp(-y), ring=False) for y in (up, flip)]
        F = [sb.levels(*grid, c * np.exp(y), c * np.exp(-y), traffic=False) for y in (up, flip)]
        say("a flip in an open row of 15, joined voxels", E[1] - E[0], F[1] - F[0])
        A = [energy(p, c * np.exp(y), c * np.exp(-y), ring=False, alone=True) for y in (up, flip)]
        G = [sb.levels(np.full(1, 1e-12), np.zeros(1), np.ones(1), c * np.exp(y), c * np.exp(-y), traffic=False) for y in (up, flip)]
        say("the same for one voxel alone", A[1] - A[0], G[1] - G[0])
    # the push: least energy instead of the root of a slope, grid of 24
    g24 = sb.waves(24)
    F0 = c * sn.slopes(g24, 2 * c, 0.0)[2]
    for beta in (3.0078, 2.4475):
        r = minimize_scalar(lambda y: sn.lean(g24, c, y)[0] + 2 * F0 / beta * np.cosh(beta * y), bounds=(0.05, 1.6), method="bounded", options=dict(xatol=1e-9))
        print(f"push falling {beta} times as fast: least energy at a lean of {r.x:.4f} (first code {x if beta > 3 else 1.1512:.4f})")
    # a trembling core on a grid of points, its answer by one linear solve and not by a sum over states
    from scipy.linalg import solve_banded
    M = 4000
    y = np.linspace(-x, x, M + 2)[1:-1]
    dx = y[1] - y[0]

    def loop(I):
        t, V = 1 / (2 * I * dx * dx), np.zeros(M)
        for _ in range(60):
            e, f = eigh_tridiagonal(2 * t + V, np.full(M - 1, -t), select="i", select_range=(0, 0))
            f = f[:, 0]
            m = c * float((f * f * np.exp(y)).sum())
            V = -sn.slopes(g24, 2 * m, 0.0)[2] * c * 2 * np.cosh(y)
        band = np.zeros((3, M))
        band[0, 1:], band[1], band[2, :-1] = -t, 2 * t + V - e[0], -t
        band[1] += 1e-13
        r = np.sinh(y) * f                                                    # odd, so nothing of the even lowest state in it
        return 4 * sn.answers(g24, m) * c * c * 2 * float(r @ solve_banded((1, 1), band, r))

    lo, hi = 300.0, 3000.0
    for _ in range(30):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if loop(mid) < 1 else (lo, mid)
    print(f"a core takes a side from an inertia of {hi:.1f} on (first code 963)")
    sn.sys.path.insert(0, sn.os.path.join(sn.HERE, "..", "trapped"))
    import tj_audit as tj
    j = tj.unit(sn.COAT / 1e3)
    w = tj.lowest((15, 15), 0, j, j)
    print(f"an electron on two pieces of 15 with the trial's steps, all levels with 60 digits: {w[0] * 1e3:.4f} MeV, its partner {w[1]:.1f} GeV (formula {sn.weight(x):.4f} MeV)")


if __name__ == "__main__":
    main()
