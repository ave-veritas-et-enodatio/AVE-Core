"""Checks of the step on a partner by other means. Each part is its own run and writes check_<part>.json here.
net    the four-port medium built again from nothing: other signs on the hops, the boundary's distance from a numerical slope, all levels at once in place of a search
sums   the charge's own steady field added up place by place in a large box, in place of sums over waves
boxes  uneven boxes solved in full, and the textbook second-order formula for the weight they leave
index  the count of a knot of field from waves on a small four-way net (the sign of Wilson's operator), for a charge and for the three colors of a quark
units  the arithmetic in SI units, with the constants typed in again
Usage: pa_check.py net|sums|boxes|index|units"""
import glob, itertools, json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); load = lambda n: json.load(open(os.path.join(HERE, n + ".json")))


def net():
    def levels(A, g, share):
        start = (.25 if (A // 2) % 4 == 1 else .75); X = np.stack(np.meshgrid(*[np.arange(A)] * 3, indexing="ij"), -1).reshape(-1, 3); w = 2 * math.pi / A
        f = lambda x: np.cos(w * x[:, 0]) * np.cos(w * x[:, 1]) * np.cos(w * x[:, 2]) - np.sin(w * x[:, 0]) * np.sin(w * x[:, 1]) * np.sin(w * x[:, 2]); at = X + start; h = 1e-5
        F = f(at); slope = np.sqrt(sum(((f(at + h * e) - f(at - h * e)) / 2 / h) ** 2 for e in np.eye(3))); side = lambda c: np.clip(2 * (F - c) / np.maximum(slope, 1e-12), -1, 1); lo, hi = -.5, .5
        for _ in range(60):
            c = (lo + hi) / 2; lo, hi = (c, hi) if (1 + side(c)).mean() / 2 > share else (lo, c)
        c = 0. if share == .5 else c; n = A ** 3; H = np.zeros((n, n)); index = {tuple(x): i for i, x in enumerate(X)}
        # signs of the hops in another gauge, with a turn that makes every hop real: i^(x+y+z) in front of each place
        for i, (x, y, z) in enumerate(X):
            for axis, s in enumerate(((-1) ** (y + z), (-1) ** z, 1)):
                t = [x, y, z]; t[axis] += 1; wrap = t[axis] == A; t[axis] %= A; j = index[tuple(t)]; amp = s * .5 * (1j ** ((t[0] + t[1] + t[2]) - (x + y + z)) / 1j).real; H[i, j] += amp; H[j, i] += amp
        H[np.diag_indices(n)] = g * (-1.) ** X.sum(1) * side(c); e = np.linalg.eigvalsh(H); return e[np.argsort(abs(e))][:10] * A / 4, c
    out = {}
    for A, g, sh in ((10, 1., .5), (10, .5, .48), (14, .5, .5), (14, 1., .48)):
        e, c = levels(A, g, sh)
        if sh == .5: d = load("sides_%d_%s_1" % (A, g)); mine = [float(abs(e[:8]).max()), float(abs(e[8]))]; theirs = [max(map(abs, d["eight levels, v/R"])), d["next level, v/R"]]
        else: d = load("share_%d_%s" % (A, g))["rows"][0]; mine = [float(np.ptp(e[:8]) / 2), float(abs(e[8]))]; theirs = [d["weight, half their spread, v/R"], d["next level, v/R"]]
        out["%d steps, strength %s, share %s" % (A, g, sh)] = {"all levels at once (size of the eight, next)": mine, "search": theirs, "largest difference, v/R": max(abs(a - b) for a, b in zip(mine, theirs))}
    return out


def sums():
    """Exchange for a weight of 0.1 and 0.05: the sum over places of (1/r) times how far the sea reaches, from a box of 128 steps a side, with a fast transform. For one wave, boxes of 64, 96, 128 carried on to an endless one."""
    out = {}; field = load("field")
    def box(n):
        x = np.fft.fftfreq(n, 1 / n); r = np.sqrt(x[:, None, None] ** 2 + x[None, :, None] ** 2 + x[None, None, :] ** 2); p = 2 * math.pi * np.fft.fftfreq(n); return x, r, p
    n = 128; x, r, p = box(n); s = np.sin(p / 2) ** 2; S = s[:, None, None] + s[None, :, None] + s[None, None, :]; inv = np.where(r > 0, 1 / np.maximum(r, 1), 0) * (r < n / 2)
    for m in (.1,): reach = np.fft.ifftn(1 / np.sqrt(S + m * m)).real; a = float((inv * reach).sum() / 4); b = field["grain of two waves"]["%g" % m]["exchange, over alpha"]; out["two waves, weight %g: place by place, by waves" % m] = [a, b, a / b - 1]
    # black less white of the sea, times what black and white feel of one another; the lattice sum of (+-1)/r by cubes of alternating charge
    m = .1; dens = float((1 / np.sqrt(S + m * m)).mean()); k = np.arange(-40, 41); g = np.stack(np.meshgrid(k, k, k, indexing="ij"), -1).reshape(-1, 3); rr = np.sqrt((g ** 2).sum(1)); w = np.prod(np.where(abs(g) == 40, .5, 1.), 1); q = rr > 0; mad = float(((-1.) ** g[q].sum(1) * w[q] / rr[q]).sum()); out["sum of (+-1)/r, by cubes"] = mad; b = field["grain of two waves"]["0.1"]["density, over alpha"]; out["two waves, weight 0.1, density: other way, first way"] = [-mad / 2 * dens, b, -mad / 2 * dens / b - 1]
    vals = []
    for n in (64, 96, 128):
        x, r, p = box(n); c = 1 - np.cos(p); W = c[:, None, None] + c[None, :, None] + c[None, None, :]; q = np.sin(p) ** 2; E = np.sqrt(q[:, None, None] + q[None, :, None] + q[None, None, :] + W * W); reach = np.fft.ifftn(np.divide(W, E, out=np.zeros_like(W), where=E > 1e-12)).real; ball = (r > 0) & (r < n / 2); vals.append(float((reach[ball] / r[ball]).sum() / 2))
    f = np.polyfit([1 / n ** 2 for n in (64, 96, 128)], vals, 1); b = field["grain of one wave"]["over alpha"]; out["one wave: boxes of 64, 96, 128, carried on, by waves"] = vals + [float(f[1]), b, float(f[1]) / b - 1]; return out


def boxes():
    import pa_uneven as U, scipy.sparse as sp
    out = {}
    for kind, L, seed in (("two", 8, 0), ("one", 6, 0)):
        H, P, UD, parts = U.grain(kind, L); g = np.random.default_rng(1000 * L + seed); m = P.shape[1]; H = H.toarray(); UD = UD.toarray(); worst = 0; rows = load("uneven_%s_%d_40_%d" % (kind, L, seed) if kind == "two" else "uneven_%s_%d_30_%d" % (kind, L, seed))["rows (spread, signed weight, least overlap with the even medium's waves)"]
        for i in range(4):
            V = np.repeat(.2 * (g.exponential(size=L ** 3) - 1), parts); e, u = np.linalg.eigh(H + np.diag(V)); o = np.argsort(abs(e - V.mean()))[:m]; e, u = e[o], u[:, o]; a, s, b = np.linalg.svd(P.conj().T @ u); Q = a @ b; F = (Q * e) @ Q.conj().T; mine = [np.sqrt(((e - e.mean()) ** 2).mean()), np.trace(P.conj().T @ UD @ P @ F).real / m]
            worst = max(worst, abs(mine[0] - rows[i][0]), abs(mine[1] - rows[i][1])); g.normal(size=len(V))                      # the search in pa_uneven.py draws its starting wave too
        out["%s, box %d, four draws in full, largest difference, v/a" % (kind, L)] = float(worst)
    for L in (6, 8, 10):                                                                          # second order: minus the mean of w / E^2 over the waves of the box but the four at nought
        p = 2 * math.pi * np.arange(L) / L; X = np.stack(np.meshgrid(p, p, p, indexing="ij"), -1).reshape(-1, 3); w = (1 - np.cos(X)).sum(1); E2 = (np.sin(X) ** 2).sum(1) + w * w; q = E2 > 1e-12; out["one wave, box %d, second order over unevenness squared; drawn" % L] = [float(-(w[q] / E2[q]).sum() / L ** 3), load("uneven")["one"]["0.2, %d" % L]["mean over unevenness squared"]]
    return out


def index():
    """Even fields with n12 and n34 units through two pairs of directions of a net of 4 x 4 x 4 x 4 places."""
    L = 4; X = np.stack(np.meshgrid(*[np.arange(L)] * 4, indexing="ij"), -1).reshape(-1, 4); N = L ** 4; at = lambda y: (((y[:, 0] % L) * L + y[:, 1] % L) * L + y[:, 2] % L) * L + y[:, 3] % L
    s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; G = [np.kron(s[1], k) for k in s] + [np.kron(s[0], np.eye(2))]; g5 = G[0] @ G[1] @ G[2] @ G[3]; g5 = g5 / np.sqrt((g5 @ g5)[0, 0]); assert abs(g5 @ g5 - np.eye(4)).max() < 1e-12

    def count(a, b, M=1.4):
        H = np.zeros((4 * N, 4 * N), complex); one = np.eye(N)
        for pair, n in (((0, 1), a), ((2, 3), b)):
            i, j = pair; phase_i = np.exp(-2j * math.pi * n * X[:, j] / L ** 2); phase_j = np.where(X[:, j] == L - 1, np.exp(2j * math.pi * n * X[:, i] / L), 1.)
            for mu, ph in ((i, phase_i), (j, phase_j)): T = np.zeros((N, N), complex); T[np.arange(N), at(X + np.eye(4, dtype=int)[mu])] = ph; H += np.kron((T - T.conj().T) / 2, G[mu]) - np.kron((T + T.conj().T) / 2, np.eye(4))
        H += (4 - M) * np.eye(4 * N); H = np.kron(one, g5) @ H; assert abs(H - H.conj().T).max() < 1e-12; e = np.linalg.eigvalsh(H); return int(round((np.sign(e)).sum() / 2)), float(abs(e).min())
    table = {}; sign = None; bad = []
    for a, b in itertools.product((-2, -1, 0, 1, 2), (0, 1, 2)):
        c, gap = count(a, b); table["%d, %d" % (a, b)] = [c, gap]
        if a * b and sign is None: sign = c // (a * b)
        if c != (sign or 1) * a * b: bad.append([a, b, c])
    k = lambda a, b: sign * table["%d, %d" % (a, b) if b >= 0 else "%d, %d" % (-a, -b)][0]; sets = []
    for n, m in ((1, 1), (1, 0), (0, 0), (1, 2)):                                                 # electron, up and down for a few knots, colors as in pa_count.py
        for d1, d2 in (((-n, 0, 0), (0, -m, 0)), ((-n, 0, 0), (-m, 0, 0)), ((1, -1 - n, 0), (1, -1 - m, 0))):
            if max(map(abs, d1 + d2 + tuple(x + n for x in d1) + tuple(x + m for x in d2))) <= 2: sets.append({"units through 1-2 and 3-4": [n, m], "colors": [d1, d2], "electron, up, down": [k(n, m), sum(k(x + n, y + m) for x, y in zip(d1, d2)), sum(k(x, y) for x, y in zip(d1, d2))]})
    return {"count and level nearest nought, by units through the two pairs": table, "count is the product of the units, but for one sign, except": bad, "knots": sets, "up is electron and down together in all of them": all(s["electron, up, down"][1] == s["electron, up, down"][0] + s["electron, up, down"][2] for s in sets)}


def units():
    c, h, e, me, mp, yr = 299792458., 1.054571817e-34, 1.602176634e-19, 9.1093837e-31, 1.67262192e-27, 365.25 * 86400; d = 5e-28; p = load("paper"); f = load("field"); out = {}
    W = .11e18 * e ** 2; Lam = h * c / d; rate = mp * c * c / h / (32 * math.pi) * (1 - (134.9768 / 938.27209) ** 2) ** 2 * (W / Lam ** 2) ** 2; life = 1 / rate / yr; far = d * (life / 2.4e34) ** .25
    al = e * e / (4 * math.pi * 8.8541878128e-12 * h * c); k = 45.6e9 * e / (h * c); w = math.sqrt(2 * math.pi / (k * k * d * 48 * 3600 * c)); mu = (119 / 36 - math.pi ** 2 / 3) * (al / math.pi) ** 2; lam = h / me / c
    pairs = {"proton's life, years": (life, p["price"]["life at 5e-28 m, years"]["as it stands"]), "largest spacing, m": (far, p["price"]["largest spacing, m"]["as it stands"]), "electron's weight, v/a": (d / lam, f["electron's weight at 5e-28 m, v/a"]), "twin in the moment": (mu, p["twin"]["shift of the magnetic moment by a loop of a twin"]),
             "random part": (w, p["ring"]["45.6 GeV, 48 hours"]["random part allowed, over hbar c / spacing, at 5e-28 m"]), "own weight of one wave, electrons": (abs(f["grain of one wave"]["over alpha"]) * al * lam / d, f["grain of one wave"]["in electrons"])}
    return {k: {"other units": a, "first": b, "ratio less one": a / b - 1} for k, (a, b) in pairs.items()}


if __name__ == "__main__":
    r = globals()[sys.argv[1]](); json.dump(r, open(os.path.join(HERE, "check_%s.json" % sys.argv[1]), "w"), indent=1); print(sys.argv[1], json.dumps(r, indent=1)[:4200])
