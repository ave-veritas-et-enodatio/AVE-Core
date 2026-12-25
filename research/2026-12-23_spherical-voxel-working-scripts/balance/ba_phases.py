"""Q1126 to Q1128. What a balance of phases holds on the four-port net, and what it does not.

Very many plain waves on the net can be solved exactly: the least energy per voxel and wave for a given amount rho (mean square, hbar c/a = 1, a contact length) is e(rho) = T(rho) + U(rho).
T is what trembling costs: with rates w^2 = s + M^2 over the net's waves, rho = <1/w>/2 and T = <w>/2 - M^2 rho/2. Above rho_c, the amount that trembles at M = 0, T stays at its least value and the rest, rho - rho_c, is the steady bias squared.
U = u2 rho^2 + u3 rho^3 + u4 rho^4 is the store beyond its setting; the setting itself drops out, because the amount is given.
Two phases lie equally deep where a straight line touches e twice: the vacuum mixes them, and the slope of the line, the store's setting, is the same for every amount in between.
Modes: `net` (rho_c, T, the free knob), `lots` (makes drawn by lot), `digits` (window times trim for 174 GeV). Without a word: all. Writes out/phases_<mode>.json."""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "bias"))
import numpy as np
from mpmath import mp, mpf, log, sqrt, exp, findroot
from scipy.spatial import ConvexHull
from bi_lib import HC, MH, V, ROOM, endless, plain

SIZES = {"3.5e-29 m": 3.5e-29, "Planck length": 1.616255e-35}; ROOM4 = ROOM["four ports"]
put = lambda n, o: (json.dump(o, open(os.path.join(HERE, "out", "phases_" + n + ".json"), "w"), indent=1), print(json.dumps(o, indent=1)))


def trembling():
    """Amount and cost at the switch-on point, endless net."""
    return endless(lambda n: float((.5 / np.sqrt(plain("four ports", n))).mean()), (64, 96, 144))[0], endless(lambda n: float(.5 * np.sqrt(plain("four ports", n)).mean()), (48, 72, 96), 4)[0]


def cost(rho, n=48):
    """T on a table of amounts, below rho_c from the net's waves, above it flat."""
    s = plain("four ports", n).ravel(); M = np.concatenate([[0], np.geomspace(1e-3, 60, 500)]); r, t = [], []
    for m in M:
        w = np.sqrt(s + m * m); a = float((.5 / w).mean()); r.append(a); t.append(float(.5 * w.mean()) - .5 * m * m * a)
    r, t = np.array(r[::-1]), np.array(t[::-1])
    return np.interp(rho, r, t)


def net():
    rc, tc = trembling(); curv = {}
    for m in (.4, .2, .1, .05):
        s = plain("four ports", 220); curv[m] = -float(((s + m * m) ** -1.5).mean()) / 8
    ms = list(curv); per = {f"{a} to {b}": (curv[b] - curv[a]) / math.log(a / b) for a, b in zip(ms, ms[1:])}
    put("net", {"amount that trembles at the switch-on point, one wave": rc, "its cost": tc,
                "curvature of the least energy in the store's setting, one wave and voxel, by the wave's own weight": curv, "its growth for each neper": per, "the same by the long waves alone, room/(16 pi^2)": -ROOM4 / (16 * math.pi ** 2),
                "ice: k times 273.15 K over the heat that melts one molecule": 8.314462618 * 273.15 / 6010., "steam over ice at 0 degrees, density over density": 4.85e-3 / 917.})


def lots(seed=1126, top=6.):
    """Makes u2, u3 from -3 to 3 and u4 from 0 to 3, all drawn evenly; two other ranges beside it. The upper phase has to lie under `top`."""
    rng = np.random.default_rng(seed); rc, tc = trembling(); out = {}; r = np.linspace(.02, top + 1, 1400); T = cost(r)

    def whole(n, reach):
        """Each make solved whole: least straight line under e(rho). One amount, 0 to 2, drawn by lot for each make as well."""
        found, both = [], []
        for a, b, c, g in np.stack([rng.uniform(-reach, reach, n), rng.uniform(-reach, reach, n), rng.uniform(0, reach, n), rng.uniform(0, 2, n)], 1):
            e = T + a * r ** 2 + b * r ** 3 + c * r ** 4
            if not (np.diff(e, 2) < 0).any(): continue
            h = ConvexHull(np.stack([r, e], 1)); low = sorted(set(h.simplices[h.equations[:, 1] < 0].ravel()))
            for i, k in zip(low, low[1:]):
                if k - i > 3 and i and r[k] < top: found.append((r[i] - rc, r[k] - rc, r[i] < g < r[k]))
        l, u, hit = np.array(found).T; hit = hit > 0
        near = lambda x: ((l > 0) & (l < x * x)) | ((u > 0) & (u < x * x))
        return {"makes": n, "with two phases": len(l), "lower phase has its bias off, share": float((l <= 0).mean()), "window over what trembles: 10, 50 and 90 of 100": [float(q) for q in np.quantile((u - l) / rc, (.1, .5, .9))],
                "windows between 0.3 and 10 times what trembles, share": float((((u - l) / rc > .3) & ((u - l) / rc < 10)).mean()),
                "lower phase with a bias on but under x, share of all makes": {str(x): float(((l > 0) & (l < x * x)).sum() / n) for x in (.6, .4, .3, .2)},
                "given amount by lot too: in balance, and a phase with a bias on but under x": {str(x): float((hit & near(x)).sum() / n) for x in (.6, .4, .3, .2)}}

    out["whole search, strengths up to 3"] = w = whole(60000, 3.)
    for k in (1., 10.): out[f"whole search, strengths up to {k:g}"] = whole(20000, k)
    # The same from the closed form of the double touch, which holds as soon as the lower phase has a bias: u3 = -2 u4 (rho1 + rho2), u2 = u4 ((rho1 + rho2)^2 + 2 rho1 rho2).
    X = np.array([.6, .4, .3, .2]); hits = np.zeros(4); N = 0
    for _ in range(6):
        m = 4000000; N += m; a, b, c = rng.uniform(-3, 3, m), rng.uniform(-3, 3, m), rng.uniform(0, 3, m); p = -b / (2 * c); d = 3 * p * p - 2 * a / c; ok = d > 0
        l, u = (p[ok] - np.sqrt(d[ok])) / 2, (p[ok] + np.sqrt(d[ok])) / 2; l = l[(l > rc) & (u < top)] - rc; hits += [(l < x * x).sum() for x in X]
    out["closed form by lot"] = {"makes": N, "share by x": dict(zip(map(str, X), (hits / N).tolist()))}
    # And as an integral, down to any x: the lot's density in (rho1, rho2, u4) is 4 u4^2 (rho2 - rho1)/108 as long as u2, u3, u4 stay in their ranges.
    def density(l):
        u = np.linspace(l, top, 40001); s = u + l; most = np.minimum(3, np.minimum(3 / (s * s + 2 * u * l), 3 / (2 * s))); return float(np.trapezoid(4 * (u - l) * most ** 3 / 3 / 108, u))
    def share(x): q, wt = np.polynomial.legendre.leggauss(24); return float(sum(w_ * density(rc + x * x * (1 + q_) / 2) for q_, w_ in zip(q, wt)) * x * x / 2)
    xs = [.6, .4, .3, .2] + [.1, .03, .01, .003, .001]; S = [share(x) for x in xs]
    out["integral"] = {"share by x": dict(zip(map(str, xs), S)), "power of x between neighbors": {f"{a:g} to {b:g}": math.log(p / q) / math.log(a / b) for a, b, p, q in zip(xs, xs[1:], S, S[1:])}, "power of x from 0.1 to 0.001": math.log(S[4] / S[8]) / math.log(100)}
    k = "lower phase with a bias on but under x, share of all makes"
    out["whole search over integral"] = {str(x): w[k][str(x)] / S[xs.index(x)] for x in (.6, .4, .3, .2)}; out["lot over integral"] = {str(x): float(h / N / S[xs.index(x)]) for x, h in zip(X, hits)}
    put("lots", out)


def digits():
    """Window times trim for a bias of 174 GeV. Amounts are of |H|^2 (four waves, half their sum of squares); what trembles is 4/2 rho_c/room of a voxel's unit squared."""
    mp.dps = 90; rc = mpf(trembling()[0]); f1 = mpf(V) / sqrt(2); l1 = mpf(MH) ** 2 / (2 * mpf(V) ** 2); out = {}
    for name, d in SIZES.items():
        L = mpf(HC) / mpf(d); A = 2 * rc / ROOM4 * L ** 2; unit = (f1 / L) ** 2; o = {"the bias over the voxel's level, squared": float(unit), "what trembles, over the voxel's level squared": float(A / L ** 2)}; row = {}
        def add(label, W, T):
            row[label] = {"window": float(W), "trim": float(T), "digits, window": float(-log(W, 10)), "digits, trim": float(-log(T, 10)), "digits in all": float(-log(W * T, 10)), "window times trim over the bias squared": float(W * T / unit), "the same if the bias may move by a factor of 2.7": float(W * T / unit * ((exp(2) - 1) if "second" in label else 1))}
        # on and off: self-push b ln(phi/phi0) phi^4. Level at phi1 = phi0 e^(-1/2). It is nought at phi0, and with b fixed phi0 = L exp(-push(L)/b), so a share 1/ln(L/phi1) of the push moves phi1 by a factor of 2.7.
        add("on and off", f1 ** 2 / A, 1 / log(L / f1))
        # second vacuum at phi2: self-push up + (l1 - up) (ln(phi/phi2)/ln(phi1/phi2))^2, setting m2 the same for both. Solved whole.
        for f2 in [mpf(10) ** k for k in range(4, 20, 3)] + [L]:
            if f2 > L: continue
            q = lambda f, up: up + (l1 - up) * (log(f / f2) / log(f1 / f2)) ** 2
            def eqs(up):
                dq = 2 * (l1 - up) * log(f1 / f2) / log(f1 / f2) ** 2 / f1; m2 = -(2 * l1 * f1 ** 2 + dq * f1 ** 3 / 2)                                        # phi1 is a lowest point
                deep = m2 * f1 ** 2 + l1 * f1 ** 4                                                                                             # its depth
                x = f2 * (1 + 0); g = lambda f: m2 * f ** 2 + q(f, up) * f ** 4
                return m2 * f2 ** 2 + up * f2 ** 4 - deep
            up = findroot(eqs, 2 * l1 * (f1 / f2) ** 2); add("second vacuum at %s GeV" % mp.nstr(f2, 3), (f2 ** 2 - f1 ** 2) / A, up / l1)
        # three vacua, two given amounts, |H|^2 and |H|^4: a triangle with the corners off, phi1 and phi2. What trembles in |H|^4 is 3/2 of the square for four waves.
        f2 = L; add("three vacua, the third at the voxel's level", f1 ** 2 * f2 ** 2 * (f2 ** 2 - f1 ** 2) / 2 / (A * mpf(3) / 2 * A ** 2), 1 / log(L / f1))
        o["balances"] = row; out[name] = o
    put("digits", out)


if __name__ == "__main__":
    for m in (sys.argv[1:] or ["net", "lots", "digits"]): {"net": net, "lots": lots, "digits": digits}[m]()
