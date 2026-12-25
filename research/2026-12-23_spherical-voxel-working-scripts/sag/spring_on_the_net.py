"""Q1702, Q1703, Q1710: a sag spread by springs between touching voxels, on the four-port net.

Energy (k/2) sum over contacts of (u_i - u_j)^2 + (kappa/2) sum u_i^2 - sum q_i u_i, with k = 1, d = 1.
The endless net is reached by a sum over wave numbers on blocks of growing size, with the known first corrections
for a block with its ends joined taken off (a constant that falls as 1/size, and the even counter-load's r^2 term).
"""

import numpy as np
from net import CELL, DELTA, ROOM, k_grid, place, shells

STIFF = np.sqrt(3) / 4  # smooth spring K of the net for k = d = 1


def green(L, kappa=0.0):
    """Sag at (sublattice, cell) for a unit load on voxel A of cell 0, block of L^3 cells. Even part left out if kappa = 0."""
    k = k_grid(L)
    f = np.exp(-1j * (k @ (DELTA - DELTA[0]).T)).sum(1)
    det = (4 + kappa) ** 2 - np.abs(f) ** 2
    if kappa == 0.0:
        det[0] = 1.0
    ga = (4 + kappa) / det
    gb = f / det
    if kappa == 0.0:
        ga[0] = gb[0] = 0.0
    a = np.fft.ifftn(ga.reshape(L, L, L)).real
    b = np.fft.ifftn(gb.reshape(L, L, L)).real
    return a, b


def endless(sites):
    """Sag on the endless net, from blocks of two sizes."""
    vals = []
    sizes = (64, 96)
    for L in sizes:
        a, b = green(L)
        g = np.array([(b if s else a)[c[0] % L, c[1] % L, c[2] % L] for s, c in sites])
        r2 = np.array([np.sum(place(s, c) ** 2) for s, c in sites])
        room = 2 * L**3 * ROOM
        vals.append(g - r2 / (6 * STIFF * room))
    L1, L2 = sizes
    return (vals[1] * L2 - vals[0] * L1) / (L2 - L1)


def main():
    sh = shells(20)
    sites = list(sh)
    n = np.array([sh[x] for x in sites])
    r = np.array([np.linalg.norm(place(*x)) for x in sites])
    u = endless(sites)
    print("Q1702. sag at the load: %.5f q/k (known for this net: 1.3446610732/3 = %.5f);  at the next voxel: %.5f" % (u[n == 0][0], 1.3446610732 / 3, u[n == 1].mean()))
    c = 1 / (4 * np.pi * STIFF)
    print("       far out: c d/r with c = 1/(sqrt3 pi) = %.5f" % c)
    print("       steps, voxels at that step, sag times r over c: lowest, mean, highest")
    for m in (1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 16, 20):
        x = u[n == m] * r[n == m] / c
        print("       %2d  %5d   %.4f  %.4f  %.4f" % (m, (n == m).sum(), x.min(), x.mean(), x.max()))
    far = [m for m in range(1, 21) if np.abs(u[n >= m] * r[n >= m] / c - 1).max() < 0.01]
    print("       within 1 per cent for every voxel from step", far[0], "on")
    # what crosses from step n to step n + 1 is the whole load, at every step
    print("       load that crosses from step m to m+1 (should be 1):", end=" ")
    look = {x: i for i, x in enumerate(sites)}
    from net import int_offset

    off = [tuple(int_offset(DELTA[i] - DELTA[0])) for i in range(4)]
    for m in (0, 1, 2, 5, 10, 19):
        tot = 0.0
        for (s, cc), i in look.items():
            if n[i] != m:
                continue
            for o in off:
                q = (1, tuple(np.add(cc, o))) if s == 0 else (0, tuple(np.subtract(cc, o)))
                if q in look and n[look[q]] == m + 1:
                    tot += u[i] - u[look[q]]
        print("%.5f" % tot, end=" ")
    print()
    print("       a net of the same voxels with no closed rings: contacts from step m to m+1 are 4 * 3^m, so the sag's drop per contact is")
    drop = [1 / (4 * 3**m) for m in range(12)]
    lev = [sum(drop[m:]) + drop[-1] / 2 for m in range(6)]
    print("       sag at steps 0 to 5:", np.round(lev, 6).tolist(), " ratio", round(lev[4] / lev[3], 4))

    print("\nQ1703. with a level spring kappa: reach found on the net, and d sqrt(2k/(3 kappa))")
    for kappa in (0.1, 0.03, 0.01):
        a, b = green(96, kappa)
        far = [(x, rr) for x, rr in zip(sites, r) if 6 < rr < 13]
        y = np.array([np.log((b if s else a)[cc[0] % 96, cc[1] % 96, cc[2] % 96] * rr) for (s, cc), rr in far])
        slope = np.polyfit([rr for _, rr in far], y, 1)[0]
        print("       kappa/k = %.2f: reach %.3f d, formula %.3f d" % (kappa, -1 / slope, np.sqrt(2 / (3 * kappa))))
    d, lam = 3.5e-29, 3.93e16
    print("       d = 3.5e-29 m, reach over 3.93e16 m: kappa/k under %.2g;  at the Planck length %.2g" % (2 / 3 * (d / lam) ** 2, 2 / 3 * (1.616e-35 / lam) ** 2))

    print("\nQ1710. two loads of 1 and 3 brought from far to m steps apart: change of the loads' own energies, of the sag's, and what comes out,")
    print("       as shares of k u q (the product of one load and the other's sag); worked on a block with both loads in it")
    L = 32
    a, b = green(L)
    for m in (1, 2, 5, 12):
        s, cc = sites[int(np.where(n == m)[0][0])]
        q1, q2 = 1.0, 3.0
        # sag of both at every voxel; then every term added up contact by contact and voxel by voxel
        A1, B1 = a, b
        if s == 0:
            A2, B2 = np.roll(a, cc, (0, 1, 2)), np.roll(b, cc, (0, 1, 2))
        else:  # load on a voxel B: turn the net about the middle of a contact
            flip = lambda x: np.roll(np.flip(x, (0, 1, 2)), 1, (0, 1, 2))
            A2, B2 = np.roll(flip(b), cc, (0, 1, 2)), np.roll(flip(a), cc, (0, 1, 2))

        def parts(x, y):
            UA, UB = x * A1 + y * A2, x * B1 + y * B2
            store = 0.0
            for o in off:
                store += 0.5 * ((UA - np.roll(UB, tuple(-np.array(o)), (0, 1, 2))) ** 2).sum()
            at2 = (UB if s else UA)[cc[0] % L, cc[1] % L, cc[2] % L]
            own = -(x * UA[0, 0, 0] + y * at2)
            return own, store

        both, one, two = parts(q1, q2), parts(q1, 0), parts(0, q2)
        d_own = both[0] - one[0] - two[0]
        d_store = both[1] - one[1] - two[1]
        unit = q1 * q2 * (b if s else a)[cc[0] % L, cc[1] % L, cc[2] % L]
        print("       %2d steps: loads %.10f   sag %+.10f   comes out %+.10f" % (m, d_own / unit, d_store / unit, -(d_own + d_store) / unit))


if __name__ == "__main__":
    main()
