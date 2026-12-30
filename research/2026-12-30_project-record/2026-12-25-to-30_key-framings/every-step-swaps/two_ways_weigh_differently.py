"""Every step trades the two wires and turns the whirl, with the sign put in by hand (a film run backwards twice counts -1), and minus ends carry an extra minus.
The two ways of making a pair at a cut, line first or partner line first, cancel exactly only if they weigh the same. gyro.py puts equal weights in: (one + two) / 2.
Here they may differ: (A one + B two) / 2. Which signs are left, how many levels meet at rest, and is that end the only light thing in the net?
Usage: python3 two_ways_weigh_differently.py <folder with gyro.py> <folder with lp_common.py and lp_cover.py>      (about 40 s)"""
import sys, collections, types
import numpy as np
from scipy.optimize import minimize
here, lop = (sys.argv + ["", ""])[1:3]; here = here or "/mnt/project-files/swapped-wires"; lop = lop or "/mnt/project-files/lopsided"
sys.path.insert(0, lop); src = open(here + "/gyro.py").read()
i = src.index("P='"); j = src.index("'", i + 3); src = src[:i] + "P='" + lop + src[j:]
line = "v=cut*(one+two)/2"; assert src.count(line) == 1
gy = types.ModuleType("gyro_w"); gy.A_, gy.B_ = 1., 1.; sys.argv = ["x"]
exec(compile(src.replace(line, "v=cut*(A_*one+B_*two)/2"), "gyro_w", "exec"), gy.__dict__)
table, pl, net, n, D, co = gy.table, gy.pl, gy.net, gy.n, gy.D, gy.co
E, I = np.array([[0, -1], [1, 0]]), np.eye(n); M = co.mirror(net.x, net.z); kk = [np.array([.3, -.2, .5]), np.array([1.1, .4, -.7])]
print("1. Signs, every step trades")
for weights in ((1., 1.), (1.3, .7)):
    gy.A_, gy.B_ = weights
    for sign in (1, -1):
        fs = [net.fold(table(pl, p, sign, (1, 1), 1., .6, 1.3)) for p in (0., 2.2)]; U = np.kron(np.eye(2), np.kron(E, I)); assert max(abs(U @ f.at(-k).conj() @ U.T - f.at(k)).max() for f in fs for k in kk) < 1e-9
        for s2 in (1, -1):
            for b1 in (1, -1):
                for b2 in (1, -1):
                    a, b = np.kron(np.diag([1, s2]), I), np.kron(np.diag([b1, b2]), I); X = np.block([[np.zeros((2 * n, 2 * n)), a], [b, np.zeros((2 * n, 2 * n))]])
                    if max(abs(X @ f.at(-k).conj() @ X.T + f.at(k)).max() for f in fs for k in kk) > 1e-9: continue
                    S = U @ X.conj(); A = M @ S @ M.conj().T; q = "turns" if abs(A + S).max() < 1e-9 else "keeps" if abs(A - S).max() < 1e-9 else "neither"
                    print(f"   weights {weights}, minus ends {'as plus ends ' if sign == 1 else 'extra minus  '}: film twice {int((U @ U.conj())[0, 0]):+d}, line turned round twice {int((X @ X.conj())[0, 0]):+d}, mirror {q} the sign of the two together")
gy.A_, gy.B_ = 2., 0.                                                        # only the difference counts: tie at a cut = 'cut' times one way
a = np.abs(pl.wd).max(); G = 2 * np.pi / a; ways = [np.array(v) / np.linalg.norm(v) for v in ((1, 0, 0), (1, 1, 0), (1, 1, 1), (.3, .5, -.8))]
print("2. Balances at rest, one way only (steps across walls = 1)")
for sign in (1, -1):
    C = collections.Counter()
    for seam in (.2, .5, 1., 2., 5.):
        for cut in (.1, .3, 1., 1.6):
            f = net.fold(table(pl, 0., sign, (1, 1), 1., seam, cut)); H = f.at((0, 0, 0)); w = np.linalg.eigvals(-(D[:, None] * H)); r = np.sort(w[abs(w.imag) < 1e-5].real); r = r[r > -1e-6]
            for g in (np.split(r, np.where(np.diff(r) > 1e-5)[0] + 1) if len(r) else []):
                e, v = np.linalg.eigh(H + g.mean() * np.diag(D)); Z = v[:, abs(e) < 1e-5]; m = Z.shape[1]
                if m: C[(m, "straight" if min(abs(np.linalg.eigvalsh(Z.conj().T @ (f.at(1e-4 * d) - f.at(-1e-4 * d)) @ Z / 2e-4)).min() for d in ways) > 1e-3 else "not straight")] += 1
    print("   minus ends", "as plus ends:" if sign == 1 else "extra minus:", dict(C) or "none")
print("3. Is it alone? Lightest thing elsewhere at that price, grid of 864 waves, then downhill from the lowest six")
g = (np.arange(-6, 6) + .5) / 6
for seam, cut, want in ((1., 1., .313), (5., 1.6, 4.400), (5., 1.6, 5.257)):
    f = net.fold(table(pl, 0., -1, (1, 1), 1., seam, cut)); H = f.at((0, 0, 0)); w = np.linalg.eigvals(-(D[:, None] * H)); r = w[abs(w.imag) < 1e-6].real; p = r[np.argmin(abs(r - want))]
    low = lambda k: abs(np.linalg.eigvalsh(f.at(k) + p * np.diag(D))).min(); q = int((abs(np.linalg.eigvalsh(H + p * np.diag(D))) < 1e-5).sum())
    ks = [G * np.array((x, y, z)) for x in g if x > 0 for y in g for z in g]; v = np.array([low(k) for k in ks])
    rest = min(s.fun for s in (minimize(low, ks[i], method="Nelder-Mead", options={"xatol": 1e-4, "fatol": 1e-6, "maxiter": 150}) for i in np.argsort(v)[:6]) if np.linalg.norm((s.x / G + 1) % 2 - 1) > .05)
    sp = [np.sort(abs(np.linalg.eigvalsh(f.at(1e-3 * d) + p * np.diag(D))))[:4] / 1e-3 for d in ways]
    print(f"   seams {seam}, tie at a cut {cut}: price {p:.3f}, {q} levels at rest, speed {np.min(sp):.3f} to {np.max(sp):.3f} in all directions, next lightest {rest:.3f} steps", flush=True)
