"""Added after the lines were run: the weak point of the hum's block. The lines hold each wall and each seam by a pull of its own that is steady on a log scale. How much hangs on that, and on how a wall and a seam are built?

(a) Pulls that stiffen or give way. A part's store is P (e^(k y) - 1)/k for a shift y of its ln C or ln L, P being the hum's push at the even state. k = 0 is the steady pull of the lines. For a wall whose gap d sets C ~ 1/d it is a force that opens the gap and goes as 1/d^(1+k): k = -1 a force that never changes, k = 0 a gas at one temperature.
(b) Builds. Ohms that change at an unchanged delay, by three rules: free, ln C = -t and ln L = +t each at its own place; gap, one thickness for each wall with C ~ 1/t and L ~ the mean of the three at the seam (the foam circuit of section 9YC); voxel, one number for each voxel, two half walls and three thirds of a seam in series.
"""
from lr_foam_lib import *


def store(P, y, k): return P @ (np.expm1(k * y) / k if k else y)


def laws(tries=200):
    f = Foam(2, 2, 2); T = [f.turn(k) for k in f.grid(2)]; e0, pc, pl = f.hum(np.zeros(f.nw), np.zeros(f.ns), T, True); rng = np.random.default_rng(8); sets = [(rng.normal(size=f.nw), rng.normal(size=f.ns)) for _ in range(tries)]; x = .1; out = {}
    H = [f.hum(x * a, x * b, T) - e0 for a, b in sets]
    for k in (-1., -.75, -.5, -.25, 0., .5, 1.):
        E = [(h + store(pc, x * a, k) + store(pl, x * b, k)) / f.nv / x ** 2 for h, (a, b) in zip(H, sets)]; out["k = %+.2f: uneven sets below the even one, of %d; mean cost per voxel" % (k, tries)] = [int(sum(e < 0 for e in E)), float(np.mean(E))]
    s = .1; out["overall ohms up or down by 10 per cent, k = -0.5, 0, 0.5: cost per voxel over s^2"] = [(f.hum(np.full(f.nw, -s), np.full(f.ns, s), T) - e0 + store(pc, np.full(f.nw, -s), k) + store(pl, np.full(f.ns, s), k)) / f.nv / s ** 2 for k in (-.5, 0., .5)]
    return out


def shift(f, rule, t_wall, t_vox):
    if rule == "gap":                                                                             # t_wall: ln of each wall's thickness
        r = np.zeros(f.ns); np.add.at(r, f.rows, np.exp(t_wall[f.cols]) / 3); return -t_wall, np.log(r)
    Z = np.exp(t_vox); return -np.log(Z[f.wall_ends].mean(1)), np.log(Z[f.seam_vox].mean(1))


def builds(rule, M=8, n=(6, 6, 1), a=.02):
    f = Foam(1, 1, M); T = [f.turn(k) for k in f.grid(n)]; e0 = f.hum(np.zeros(f.nw), np.zeros(f.ns), T); q = 2 * np.pi / f.box[2]; e = 0.
    for s in (a, -a):
        if rule == "free": lc, ll = -s * np.cos(q * f.wall_at[:, 2]), s * np.cos(q * f.seam_at[:, 2])
        else: lc, ll = shift(f, rule, s * np.cos(q * f.wall_at[:, 2]), s * np.cos(q * f.vox[:, 2]))
        e += .5 * (f.hum(lc, ll, T) - e0)
    return 2 * e / f.nv / (a * a / 2) / (q * WIDTH) ** 2 / .6299604986989791                      # kappa in hbar c over the width squared


def random_builds(rule, tries=60, x=.05):
    f = Foam(2, 2, 2); T = [f.turn(k) for k in f.grid(2)]; e0 = f.hum(np.zeros(f.nw), np.zeros(f.ns), T); rng = np.random.default_rng(9); v = []
    for _ in range(tries):
        t = rng.normal(size=f.nw if rule == "gap" else f.nv); v.append(sum(.5 * (f.hum(*shift(f, rule, s * x * t, s * x * t), T) - e0) for s in (1, -1)) / f.nv / x ** 2)
    return [int(sum(e < 0 for e in v)), tries, float(min(v)), float(np.mean(v)), float(max(v))]


def alike(rule):
    """All voxels alike: second derivatives of the hum over the logs of the seven walls' thicknesses, with the even way left out. The signs of the six ways to trade."""
    f = Foam(1, 1, 1); T = [f.turn(k) for k in f.grid(8)]; h = .02; e = lambda t: f.hum(*shift(f, "gap", np.tile(t, 2), None), T) / f.nv; E = np.eye(7) * h; o = np.zeros(7)
    Hs = np.array([[(e(E[i] + E[j]) - e(E[i] - E[j]) - e(E[j] - E[i]) + e(-E[i] - E[j])) / (4 * h * h) for j in range(7)] for i in range(7)]); g = np.array([(e(E[i]) - e(-E[i])) / (2 * h) for i in range(7)]); P = np.eye(7) - 1 / 7
    return {"first push on each wall's thickness": g, "even way": [float(g.sum()), float(Hs.sum() / 7)], "six ways to trade, second derivative": np.linalg.eigvalsh(P @ Hs @ P)}


if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as ex:
        a = ex.submit(laws); b = {(r, M): ex.submit(builds, r, M) for r in ("free", "gap", "voxel") for M in (4, 8, 12)}; c = {r: ex.submit(random_builds, r) for r in ("gap", "voxel")}; d = ex.submit(alike, "gap")
        save("build", {"pulls": a.result(), "kappa of a ripple of the ohms along the depth, hbar c over the width squared, 8, 16 and 24 layers": {r: [b[r, M].result() for M in (4, 8, 12)] for r in ("free", "gap", "voxel")},
                       "chance sets, hum alone: below the even one, of, least, mean, most (per voxel over the square of the unevenness)": {r: v.result() for r, v in c.items()}, "all voxels alike, gap build": d.result()})
