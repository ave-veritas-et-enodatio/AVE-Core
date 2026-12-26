"""Second ways. 1. The hum by an integral over imaginary rates in place of levels. 2. The state that Q2507 found. 3. The foam's bookkeeping. 4. kappa from the pushes and from a momentum cut-off by hand. 5. The slab against the textbook's formula. 6. The cost of a step by its closed form."""
from lr_foam_lib import *
import lr_hum as h1
from scipy.integrate import quad


def by_imaginary_rates(lnC, lnL):
    """(1/2 pi) int d(xi) ln det(1 + M/xi^2), the determinant from pivots; no levels are found. xi = tan-like map."""
    B = h1.table(lnC, lnL); M = B.T @ B; n = len(M); x, w = np.polynomial.legendre.leggauss(400); th = (x + 1) * np.pi / 4; tot = 0.
    for t, ww in zip(th, w * np.pi / 4):
        xi = np.tan(t); tot += ww / np.cos(t) ** 2 * (np.linalg.slogdet(xi * xi * np.eye(n) + M)[1] - 2 * n * math.log(xi))
    return tot / (2 * np.pi)


if __name__ == "__main__":
    out = {}; rng = np.random.default_rng(21); N = 40; lc, ll = .3 * rng.normal(size=N), .3 * rng.normal(size=N); out["hum of an uneven ring of 40: levels, imaginary rates"] = [hum(lc, ll), by_imaginary_rates(lc, ll)]
    # 2
    N = 200; x = np.arange(N); g = .2 * np.exp(-((x - N / 2) ** 2) / (2 * 20. ** 2)); from scipy.optimize import minimize
    f = lambda s: (lambda r: (r[0], r[1] - r[2]))(hum(g - s, g + s, True)); r = minimize(f, np.zeros(N) + 1e-3 * rng.normal(size=N), jac=True, method="L-BFGS-B", options=dict(maxiter=4000, maxcor=40, ftol=1e-16, gtol=1e-11)); s = r.x - r.x.mean()
    out["Q2507's state again, from another start"] = {"hum there and at even ohms, by levels": [r.fun, f(np.zeros(N))[0]], "the same by imaginary rates": [by_imaginary_rates(g - s, g + s), by_imaginary_rates(g, g)], "ohms, every 20th cell": s[::20], "delay as the waves meet it, seam to next wall, every 20th cell": (.5 * (g + s + np.roll(g - s, -1)))[::20], "delay as held, every 20th cell": g[::20]}
    # 3
    F = Foam(2, 2, 2); D = F.turn(); G = np.zeros((F.nw, F.nv)); i = np.arange(F.nw); np.add.at(G, (i, F.wall_ends[:, 1]), 1.); np.add.at(G, (i, F.wall_ends[:, 0]), -1.); per = np.zeros(F.nw); np.add.at(per, F.cols, 1.)
    out["foam"] = {"turn of a pure shift of the voxels' own phases, largest": float(np.abs(D @ G).max()), "seams on a six-sided and a four-sided wall": [per[0], per[4]], "walls at a seam": 3, "waves of no rate per voxel": float((Foam(1, 1, 1).modes(np.array([.3, .2, .5]))[0] < 1e-9).sum() / 2)}
    # 4
    M, n, s1 = 8, (6, 6, 2), .02; F = Foam(1, 1, M); T = [F.turn(k) for k in F.grid(n)]; q = 2 * np.pi / F.box[2]; o = F.hum(np.zeros(F.nw), np.zeros(F.ns), T, True); cw, cs = np.cos(q * F.wall_at[:, 2]), np.cos(q * F.seam_at[:, 2]); e, pc, pl = F.hum(-s1 * cw, s1 * cs, T, True)
    slope = ((o[2] - pl) @ cs - (o[1] - pc) @ cw) / F.nv; energy = (e - o[1] @ (s1 * cw) + o[2] @ (s1 * cs) - o[0]) / F.nv; c = light_speed()["along an edge"][0]
    out["kappa, ripple of 16 layers"] = {"from the energy": 2 * energy / (s1 ** 2 / 2) / (q * WIDTH) ** 2 / (c / WIDTH), "from the pushes": slope / (s1 / 2) / (q * WIDTH) ** 2 / (c / WIDTH), "by hand, two waves up to a sharp cut": 5 * (6 * math.pi ** 2) ** (2 / 3) / (48 * math.pi ** 2)}
    # 5
    slab = json.load(open(os.path.join(OUT, "slab.json"))); k = .4 / WIDTH; rows = {}
    for deg in (0, 30, 45, 60):
        t = math.radians(deg); p = []
        for rho in (-1., 0., 1.):
            e1, m1 = 1.05, 1 + .05 * rho; kz0, kz1 = k * math.cos(t), k * math.sqrt(e1 * m1 - math.sin(t) ** 2); tot = 0.
            for z0, z1 in ((1 / kz0, m1 / kz1), (kz0, kz1 / e1)): G = (z1 - z0) / (z1 + z0); d = kz1 * 8.; tot += 1 - 1 / (1 + (2 * G / (1 - G * G)) ** 2 * math.sin(d) ** 2)
            p.append(tot / .05 ** 2 * 4)
        got = slab["%d degrees" % deg]["power back over x^2/4 at shares -1.5, -1.25, ... 1.5"]; rows["%d degrees, share -1, 0, 1: foam, textbook" % deg] = [[got[2], got[6], got[10]], p]
    out["slab"] = rows
    # 6
    I = quad(lambda x: (math.log(1 / math.tan(x / 2)) / math.cos(x)), 0, math.pi / 2 - 1e-9)[0]; out["closed form of a step's cost over Gamma^2"] = I / math.pi ** 2
    save("audit", out)
