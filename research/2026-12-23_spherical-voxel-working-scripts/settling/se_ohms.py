"""Q2646, Q2650 (the even part), Q2651 and Q2652 on foams without order: do ohms, pace and the electron's step sum stay one whatever a wall does; a gap of its own; flat films in balance; tilted walls."""
from se_lib import *
from se_ports import fields

say = Say("se_ohms.txt")
r = np.random.default_rng(17)
one = np.eye(3)


def some(n, seed, spread):
    """cells round points thrown at random, with size numbers thrown too, so rooms are unlike"""
    X, L = hd.dart(n, .7, seed)
    return hd.Foam(X, spread * np.random.default_rng(seed).standard_normal(n), L)


foams = []
for seed in range(20):
    for spread in (0.0, .1):
        F = some(24, 100 + seed, spread)
        if (F.V > 0).all():
            foams.append(F)
miss = np.array([[abs(q - one).max() for q in fields(F)] for F in foams])
say("Q2646 %d foams of 24 voxels without order, rooms from %.2f to %.2f: epsilon misses one by %.0e at most, 1/mu by %.0e, the step sum by %.0e" % (len(foams), min(F.V.min() for F in foams), max(F.V.max() for F in foams), *miss.max(0)))

# ---- a gap that is a thing of its own: capacity A/g, coil times g (each seam takes the mean of its three walls)
F = foams[0]
for g in (1.01, 1.1):
    say("Q2650 all gaps %.2f times the way: epsilon %.6f, mu %.6f, ohms %.6f, pace %.6f" % (g, np.trace(fields(F)[0]) / 3 / g, g / (np.trace(fields(F)[1]) / 3), g, 1.0))

# ---- flat films in balance
say("\nQ2651 which pulls of flat walls balance at every seam? unknown pulls, three to a seam")
for name, F in [("Kelvin's foam, 16 voxels", hd.Foam(*(lambda q: (q[0], np.zeros(16), q[1]))(hd.bcc(2))))] + [("without order %d" % i, foams[i]) for i in range(0, 12, 2)]:
    # in the plane square to a seam each wall leaves the seam along (seam x normal); the three normals run round the ring of three voxels
    tv = F.y[F.tv[:, 1]] - F.y[F.tv[:, 0]]
    ok = np.linalg.norm(tv, axis=1) > 1e-7
    M = np.zeros((3 * F.nt, F.m))
    for q in range(3):
        n = F.tg[:, q][:, None] * F.u[F.tc[:, q]]                             # normal of the q-th wall, taken round the ring
        M[np.arange(F.nt)[:, None] * 3 + np.arange(3), F.tc[:, q][:, None]] += n
    M = M[np.repeat(ok, 3)]                                                   # three pulls at right angles to three normals balance when the same three numbers times the normals add up to nought
    sv, vt = np.linalg.svd(M)[1:]
    v = vt[-1] / vt[-1].mean()
    say("  %-26s walls %3d, seams %3d: lowest singular values %.1e, %.1e; the pull that balances over the way between the voxels is the same to %.1e" % (name, F.m, F.nt, sv[-1], sv[-2], abs(v / F.l / np.mean(v / F.l) - 1).max()))

# ---- tilt: the walls stay, the middles move by chance, so the way between two voxels no longer stands square to their wall
say("\nQ2652 walls stay, middles strewn by chance: capacity = area over way, coil = triangle over seam. Ohms and pace of the foam, voltages settled by the net")


def own(F, X):
    """epsilon and mu of the foam with its middles at X and its walls where they were; voltages free to settle at every voxel, currents free on every ring"""
    n, m = F.n, F.m
    P = (X[None] + (F.P.reshape(-1, n, 3) - F.X[None])).reshape(-1, 3)
    dd_ = P[F.c] - P[F.a]
    l = np.linalg.norm(dd_, axis=1)
    V = abs(np.linalg.det(F.L))
    tilt = np.degrees(np.arccos(np.clip((dd_ * F.u).sum(1) / l, -1, 1)))
    cap = F.A / l
    K = np.zeros((n, n))
    np.add.at(K, (F.i, F.i), cap), np.add.at(K, (F.j, F.j), cap), np.add.at(K, (F.i, F.j), -cap), np.add.at(K, (F.j, F.i), -cap)
    b = np.zeros((n, 3))
    np.add.at(b, F.i, cap[:, None] * dd_), np.add.at(b, F.j, -cap[:, None] * dd_)
    phi = np.linalg.lstsq(K, b, rcond=1e-12)[0]                               # the net's own voltages under a unit field along each axis
    drop = dd_ + phi[F.j] - phi[F.i]
    eps = np.einsum("w,wa,wb->ab", cap, drop, drop) / V
    e1, e2 = P[F.tp[:, 1]] - P[F.tp[:, 0]], P[F.tp[:, 2]] - P[F.tp[:, 0]]
    a = .5 * np.cross(e1, e2)
    stiff = F.le / np.linalg.norm(a, axis=1)
    # least energy of a steady B: flux through each triangle a.B plus what currents of the walls add, curl of a number on each wall
    B = F.curl(np.zeros(3)).real
    M = B.T @ (stiff[:, None] * B)
    q = np.linalg.lstsq(M, -B.T @ (stiff[:, None] * a), rcond=1e-10)[0]
    flux = a + B @ q
    nu = np.einsum("t,ta,tb->ab", stiff, flux, flux) / V
    return eps, np.linalg.inv(nu), np.sqrt((F.A * tilt ** 2).sum() / F.A.sum())


K16 = hd.Foam(*(lambda q: (q[0], np.zeros(16), q[1]))(hd.bcc(2)))
rows = []
for name, F in [("Kelvin", K16)] + [("without order", f) for f in foams[:6:2]]:
    for size in (.01, .02, .05, .1):
        z, c_, tl, sp = [], [], [], []
        for k in range(6):
            e, mu, t = own(F, F.X + size * r.standard_normal(F.X.shape))
            z.append(np.sqrt(np.trace(mu) / np.trace(e)) - 1), c_.append(1 / np.sqrt(np.trace(mu) * np.trace(e) / 9) - 1), tl.append(t)
            sp.append(max(np.ptp(np.linalg.eigvalsh(e)), np.ptp(np.linalg.eigvalsh(mu))))
        rows.append((np.mean(tl), np.mean(z), np.mean(c_), np.abs(z).max(), np.max(sp)))
        say("  %-14s tilt %5.2f degrees: ohms %+.2e (largest %.1e), pace %+.2e, spread over directions %.1e; ohms per degree squared %+.2e, pace %+.2e" % (name, rows[-1][0], rows[-1][1], rows[-1][3], rows[-1][2], rows[-1][4], rows[-1][1] / rows[-1][0] ** 2, rows[-1][2] / rows[-1][0] ** 2))
q = np.array(rows)
say("  largest shift of the mean ohms per degree squared %.1e, of the pace %.1e, of the spread %.1e" % (abs(q[:, 3] / q[:, 0] ** 2).max(), abs(q[:, 2] / q[:, 0] ** 2).max(), abs(q[:, 4] / q[:, 0] ** 2).max()))
# Kelvin's foam with films alike: flat walls meet at 109.47 and 125.26 degrees where films ask for 120
say("  flat walls of Kelvin's foam miss the 120 degrees of like films by %.2f and %.2f degrees" % (np.degrees(np.arccos(-1 / 3)) - 120, np.degrees(np.arccos(-1 / np.sqrt(3))) - 120))
say.keep()
