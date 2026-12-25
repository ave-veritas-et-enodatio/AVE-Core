"""Second ways for the figures of this folder.

ring    the ring of fc_ring.py by waves round it (4 by 4 for each) against all points at once, and on much longer rings.
tube    a short tube of fc_ends.py with all its points at once against the sum over its waves.
sides   what the rule of fc_ends.py gives for heavy ends by turns, at random and all on one side, against all rates, weights 1.1 to 1.
faces   the distance of the two faces that holds the net, with their energy written out in full, 2 kappa d^2 K^2 / (1 + K d^2), on the exact
        films, the film kept.
net     what the rule gives on the four-port net of fc_net.py for ends drawn by lot, over all on one side, against all rates (heavy to light 2 to 1).
search  the same distance from the shapes of least energy (fc_hold.py thick), where the slowest wave reaches the speed asked for.

Usage: fc_check.py ring | tube | sides | faces | net | search
Writes check_<argument>.json in the current folder."""
import json, math, sys

import numpy as np
import scipy.linalg as la
from scipy.optimize import brentq

import fc_ends, fc_hold, fc_net, fc_ring
from fc_sort import arrangements


def ring():
    """The ring in a frame that goes round with the pieces: a wave with l nodes round it turns by 2 pi l / N from piece to piece."""
    out = {}
    for name, change in (("base", {}), ("crossed springs a quarter", {"cross": .25})):
        p = dict(fc_ring.BASE, **change); heavy, light = 2 * p["weights"] / (1 + p["weights"]), 2 / (1 + p["weights"]); row = {}
        for N in (40, 160, 640, 2560):
            r, _, _, _ = fc_ring.ring(N, p); turn = 2 * math.pi / N; slant = math.hypot(1, p["thickness"]); q = turn * np.arange(N); H = np.zeros((N, 4, 4), complex)
            for a, b, x, k, rest in ((0, 0, 1, 1., 1.), (1, 1, 1, 1., 1.), (0, 1, 0, p["rung"], p["thickness"]), (0, 1, 1, p["cross"], slant), (1, 0, 1, p["cross"], slant)):
                c, s = math.cos(turn * x), math.sin(turn * x); v = r[b] * np.array([c, s]) - np.array([r[a], 0]); size = np.linalg.norm(v); v /= size
                along = np.outer(v, v); B = k * ((1 - rest / size) * (np.eye(2) - along) + along); D = np.zeros((N, 2, 4), complex)
                D[:, :, 2 * a:2 * a + 2] -= np.eye(2); D[:, :, 2 * b:2 * b + 2] += np.array([[c, -s], [s, c]]) * np.exp(1j * q * x)[:, None, None]
                H += np.einsum("nia,ij,njb->nab", D.conj(), B, D)
            half = []
            for m in ((heavy, light), (light, heavy)):
                w = np.repeat(1 / np.sqrt(m), 2); half.append(float(np.sqrt(np.clip(np.linalg.eigvalsh(H * w[:, None] * w), 0, None)).sum() / 2))
            row[str(N)] = {"half quanta, heavy outside and inside": half, "outside less inside, times radius for each piece": (half[0] - half[1]) * (r[0] + r[1]) / 2 / N}
        out[name] = row
    return out


def tube(N=12, long=8, cross=.25, d=.5):
    """All points at once; the tube is closed on itself lengthwise after an even number of steps."""
    wall = fc_ends.bonds(d, 1., cross); rest = [np.linalg.norm([x, y, d if a != b else 0]) for a, b, x, y, k, u in wall]; turn = 2 * math.pi / N
    put = lambda e, x, y, r: np.array([r[e] * math.cos(turn * x), r[e] * math.sin(turn * x), r[2] * y])
    energy = lambda r: sum(k / 2 * (np.linalg.norm(put(b, x, y, r) - put(a, 0, 0, r)) - l) ** 2 for (a, b, x, y, k, u), l in zip(wall, rest))
    from scipy.optimize import minimize
    r = minimize(energy, [N / 2 / math.pi + d / 2, N / 2 / math.pi - d / 2, 1.], method="BFGS", options={"gtol": 1e-12}).x
    number = lambda e, x, y: (e * N * long + (x % N) * long + y % long); H = np.zeros((2 * N * long, 3, 2 * N * long, 3))
    for (a, b, sx, sy, k, u), l in zip(wall, rest):
        for x in range(N):
            for y in range(long):
                v = put(b, x + sx, y + sy, r) - put(a, x, y, r); size = np.linalg.norm(v); v /= size; along = np.outer(v, v); B = k * ((1 - l / size) * (np.eye(3) - along) + along)
                i, j = number(a, x, y), number(b, x + sx, y + sy); H[i, :, i] += B; H[j, :, j] += B; H[i, :, j] -= B; H[j, :, i] -= B
    n = 6 * N * long; H = H.reshape(n, n); each = {}
    for name, m in (("heavy outside", (4 / 3, 2 / 3)), ("heavy inside", (2 / 3, 4 / 3))):
        each[name] = fc_ends.half(H, np.repeat(m, N * long)) / N / long
    # the same by waves: phases 2 pi / long times whole numbers here, where fc_ends.py takes halves in between
    kx, ky = np.meshgrid(turn * np.arange(N), 2 * math.pi * np.arange(long) / long, indexing="ij"); W = np.zeros(kx.shape + (6, 6), complex); I = np.eye(3)
    for (a, b, x, y, k, u), l in zip(wall, rest):
        v = put(b, x, y, r) - put(a, 0, 0, r); size = np.linalg.norm(v); v /= size; along = np.outer(v, v); B = k * ((1 - l / size) * (I - along) + along); c, s = math.cos(turn * x), math.sin(turn * x); D = np.zeros(kx.shape + (3, 6), complex)
        D[..., :, 3 * a:3 * a + 3] -= I; D[..., :, 3 * b:3 * b + 3] += np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]]) * np.exp(1j * (kx * x + ky * y))[..., None, None]; W += np.einsum("...ia,ij,...jb->...ab", D.conj(), B, D)
    waves = {}
    for name, m in (("heavy outside", (4 / 3, 2 / 3)), ("heavy inside", (2 / 3, 4 / 3))):
        q = np.repeat(1 / np.sqrt(m), 3); waves[name] = float(np.sqrt(np.clip(np.linalg.eigvalsh(W * q[:, None] * q), 0, None)).sum() / 2 / N / long)
    return {"measures": r.tolist(), "all points at once": each, "by waves": waves}


def sides(n=16, eta=1 / 21):
    out = {}
    for cross in (.25, 1.):
        wall = fc_ends.bonds(.5, 1., cross); H = fc_ends.whole(n, wall); J = fc_ends.pull(wall, n); sort = arrangements(); row = {}
        base = fc_ends.half(H, np.r_[np.full(n * n, 1 + eta), np.full(n * n, 1 - eta)]) / n ** 2
        for name in ("by turns", "stripes 2 wide", "at random 0"):
            s = sort[name]; F = abs(np.fft.fft2(s.reshape(n, n)) / n ** 2) ** 2
            row[name] = {"by the rule": float((F * J).sum() - J[0, 0]) * eta ** 2, "from all rates": fc_ends.half(H, np.r_[1 + eta * s, 1 - eta * s]) / n ** 2 - base}
        out["crossed %.2f" % cross] = row
    return out


def faces():
    x = {}; f = fc_hold.Family("edge", 400); z = f.z; base = f.steps(14.); per = 7.6756 / 3
    def sheet(m, d):
        """The sum of K^2 / (1 - |K| d^2) over a voxel's boundary, d and all in R."""
        P = abs(f.p(z, m)); up, across = f.steps(m); R = (16 * across ** 2 * up / 16) ** (1 / 3); K = 4 * P / f.over * R ** 2
        return float((K / (1 - K * d * d) * f.area).sum())
    def second(d, e=.01):
        v = {}
        for y in (e, -e):
            m = brentq(lambda m: (lambda s: s[0] / s[1])(f.steps(m)) / (base[0] / base[1]) - (1 + y) / (1 - y / 2), 10.5, 18., xtol=1e-13); v[y] = sheet(m, d)
        return (v[e] + v[-e] - 2 * sheet(14., d)) / e ** 2
    hold = lambda d: 2 * d * d * second(d) / 3 - per
    x["faces off the middle by, energy in full"] = brentq(hold, .1, .2, xtol=1e-8)
    x["with k2 = 4 kappa d^2 alone"] = brentq(lambda d: 2 * d * d * second(0.) / 3 - per, .1, .2, xtol=1e-8)
    x["largest K d^2 there"] = float((4 * abs(f.p(z, 14.)) / f.over).max() * (base[1] ** 2 * base[0]) ** (2 / 3) * x["faces off the middle by, energy in full"] ** 2)
    return x


def net(seed=0, drawings=6):
    """Mean of an arrangement and the one with every piece turned over, so that only even powers of the difference of the weights are left."""
    out = {}
    for cross in (.25, 1.5):
        N = fc_net.Net(seed, cross); P = N.P; dice = np.random.default_rng(7); sides = [np.ones(P)] + list(np.where(dice.random((drawings, P)) < .5, 1, -1))
        e = N.half(sides + [-s for s in sides]); direct = (e[:len(sides)] + e[len(sides):]) / 2; told = np.zeros(len(sides))
        for k in N.phases:
            w2, v = la.eigh(N.springs(k)); w = np.sqrt(np.clip(w2, 0, None)); size = w[:, None] + w[None, :]
            for a, s in enumerate(sides):
                mix = abs((v.conj().T * np.repeat(np.r_[s, -s] / 3, 3)) @ v) ** 2; told[a] += float((mix * (w[:, None] - w[None, :]) ** 2 / np.where(size > 1e-9, size, 1)).sum()) / 32 / len(N.phases) / 2
        out["crossed %.2f" % cross] = {"by lot over all on one side, from all rates": (direct[1:] - direct[0]).tolist(), "by the rule": (told[1:] - told[0]).tolist()}
    return out


def search():
    out = {}
    for g in (20, 28):
        speeds = {}
        for line in ("edge", "port"):
            r = json.load(open("thick_%d_%s_5_10_20.json" % (g, line)))["rows"]; speeds[line] = {}
            for k2, v in r.items():
                q = [(v[str(e)]["energy"] + v[str(-e)]["energy"] - 2 * v["0"]["energy"]) / (e / 100) ** 2 for e in (1, 2)]; keep = [(v[str(e)]["energy if the film stays"] + v[str(-e)]["energy if the film stays"] - 2 * v["0"]["energy if the film stays"]) / (e / 100) ** 2 for e in (1, 2)]
                a, b = (4 * q[0] - q[1]) / 3, (4 * keep[0] - keep[1]) / 3; speeds[line][k2] = {"speed squared over X squared": a / 7.6756, "taken off the hold by the film": 1 - a / b}
        k = [0, 5, 10, 20]; y = [0] + [speeds["edge"][str(z)]["speed squared over X squared"] for z in k[1:]]; need = brentq(lambda t: np.polyval(np.polyfit(k, y, 3), t) - 1, 5, 20)
        z = [0] + [speeds["port"][str(t)]["speed squared over X squared"] for t in k[1:]]
        out[str(g)] = {"rows": speeds, "k2 for the slowest wave to reach X, over kappa R^2": need / 100, "faces off the middle by": math.sqrt(need / 400), "speed squared along a port there": float(np.interp(need, k, z))}
    return out


if __name__ == "__main__":
    a = sys.argv[1]; r = {"ring": ring, "tube": tube, "sides": sides, "faces": faces, "net": net, "search": search}[a]()
    json.dump(r, open("check_%s.json" % a, "w"), indent=1); print(json.dumps(r, indent=1))
