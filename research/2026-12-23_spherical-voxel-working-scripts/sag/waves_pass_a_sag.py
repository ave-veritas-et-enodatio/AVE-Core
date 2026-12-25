"""Q1700: how far do the vacuum's own light waves pass a sag on, on the four-port net?

Two voxels run slow by small shares u and v. To second order the waves' lowest energy changes by
   E(x) = -2 u v  int_0^inf dt < h_x(t) h_0(0) >,   t = time turned through a right angle,
with h_x the energy that sits on voxel x: half of each of its four contacts, a sixth of each of its twelve rings.
Wick's rule turns the bracket into squares of light's own correlations, summed here by Fourier transform.
Three cases: C and L both up (the sag), C alone, L alone.
"""

import sys

import numpy as np
from net import CELL, DELTA, K, RINGS, ROOM, U, int_offset, k_grid, light, place, shells

L = int(sys.argv[1]) if len(sys.argv) > 1 else 64
NT = int(sys.argv[2]) if len(sys.argv) > 2 else 44
FAR = 24  # steps


def voxel_parts():
    """Which contacts and rings touch voxel A and voxel B of cell 0: lists of (kind index, cell offset)."""
    con = {0: [(i, np.zeros(3, int)) for i in range(4)], 1: []}
    for i in range(4):  # voxel B sits at DELTA[0]; contact i of cell R ends at R + DELTA[i]
        con[1].append((i, int_offset(DELTA[0] - DELTA[i])))
    ring = {0: [], 1: []}
    for r, (_, voxels) in enumerate(RINGS):
        for n, v in enumerate(voxels):
            s = n % 2
            base = int_offset(v - (DELTA[0] if s else 0.0))  # ring of cell R touches voxel s of cell R + base
            ring[s].append((r, -base))
    assert len(con[1]) == 4 and len(ring[0]) == 12 and len(ring[1]) == 12
    return con, ring


CON, RING = voxel_parts()


def correlations(t, w, a, b):
    """Real-space <n n>, <phi phi>, <phi n> at turned time t, arrays (4, 4, L, L, L); index R = first minus second."""
    dec = np.exp(-w * t)
    with np.errstate(divide="ignore", invalid="ignore"):
        inv = np.where(w > 1e-9, 1.0 / np.where(w > 1e-9, w, 1.0), 0.0)
    keep = (w > 1e-9).astype(float)
    nn = np.einsum("kia,kja,ka->ijk", a, a.conj(), dec * w / (2 * U))
    pp = np.einsum("kia,kja,ka->ijk", b, b.conj(), dec * U * inv / 2)
    pn = np.einsum("kia,kja,ka->ijk", b, a.conj(), dec * keep / 2)  # times +-i, so its square counts minus
    f = lambda x: np.fft.ifftn(x.reshape(4, 4, L, L, L), axes=(2, 3, 4))
    return f(nn), f(pp), f(pn)


def at(arr, i, j, off):
    return arr[i, j, off[0] % L, off[1] % L, off[2] % L]


def main():
    k = k_grid(L)
    w, a, b = light(k)
    a[0] = 0
    b[0] = 0
    sh = shells(FAR)
    sites = [(s, c, n) for (s, c), n in sh.items() if n >= 4]
    S = np.array([s for s, _, _ in sites])
    C = np.array([c for _, c, _ in sites])
    steps = np.array([n for _, _, n in sites])
    r = np.array([np.linalg.norm(place(s, c)) for s, c, _ in sites])
    x, wx = np.polynomial.legendre.leggauss(NT)
    x = 0.5 * (x + 1)
    wx = 0.5 * wx
    t0 = 5.0
    ts = t0 * x / (1 - x)
    wt = wx * t0 / (1 - x) ** 2
    ee = np.zeros(len(sites))
    mm = np.zeros(len(sites))
    em = np.zeros(len(sites))
    for t, q in zip(ts, wt):
        nn, pp, pn = correlations(t, w, a, b)
        for s in (0, 1):
            m = np.where(S == s)[0]
            cs = C[m]
            for i, oi in CON[s]:
                for j, oj in CON[0]:
                    o = cs + oi - oj
                    ee[m] += q * 2 * (U / 4) ** 2 * np.abs(nn[i, j, o[:, 0] % L, o[:, 1] % L, o[:, 2] % L]) ** 2
                for g, og in RING[0]:  # contact at x, ring at 0
                    o = cs + oi - og
                    em[m] -= q * 2 * (U / 4) * (K / 12) * np.abs(pn[g, i, -o[:, 0] % L, -o[:, 1] % L, -o[:, 2] % L]) ** 2
            for g, og in RING[s]:
                for h, oh in RING[0]:
                    o = cs + og - oh
                    mm[m] += q * 2 * (K / 12) ** 2 * np.abs(pp[g, h, o[:, 0] % L, o[:, 1] % L, o[:, 2] % L]) ** 2
                for j, oj in CON[0]:  # ring at x, contact at 0
                    o = cs + og - oj
                    em[m] -= q * 2 * (U / 4) * (K / 12) * np.abs(pn[g, j, o[:, 0] % L, o[:, 1] % L, o[:, 2] % L]) ** 2
    E = {"L and C": -2 * (ee + mm + em), "C alone": -2 * ee, "L alone": -2 * mm, "cross": -2 * em}
    print(f"block {L}^3 cells, {NT} times; {len(sites)} voxels 4 to {FAR} steps away")
    pref = -(ROOM**2) / (2 * np.pi**3)
    formula = {"L and C": pref, "C alone": pref * 23 / 32, "L alone": pref * 23 / 32, "cross": -pref * 14 / 32}
    print("smooth-space formula, E = coefficient (d/r)^7 u v:", {n: round(v, 5) for n, v in formula.items()})
    for name, e in E.items():
        print(f"\n{name}: steps, mean distance, mean of E r^7 over directions, spread, over the formula")
        for n in list(range(4, 13)) + list(range(14, FAR + 1, 2)):
            m = steps == n
            v = e[m] * r[m] ** 7
            print("  %2d  %6.3f  %10.5f  %8.5f  %7.3f" % (n, r[m].mean(), v.mean(), v.std(), v.mean() / formula[name]))
    for name in ("L and C", "C alone", "L alone"):
        e = E[name]
        print(f"\n{name}: all of one sign, a pull: {bool((e < 0).all())}")
        for lo, hi in ((5, 12), (12, 18), (18, 24)):
            m = (steps >= lo) & (steps <= hi)
            A = np.stack([np.log(r[m]), np.ones(m.sum())], 1)
            p, _ = np.linalg.lstsq(A, np.log(-e[m]), rcond=None)[0]
            print(f"   fitted power over steps {lo} to {hi}: {p:.3f}")
        n = np.arange(12, FAR + 1)
        rr = np.array([r[steps == i].mean() for i in n])
        vv = np.array([(e * r**7)[steps == i].mean() for i in n])
        c7, _ = np.linalg.lstsq(np.stack([np.ones(len(n)), rr**-2.0], 1), vv, rcond=None)[0]
        print(f"   steps {n[0]} to {n[-1]} carried back along the law to one step: {c7:.5f}, over the formula {c7 / formula[name]:.3f}")


if __name__ == "__main__":
    main()
