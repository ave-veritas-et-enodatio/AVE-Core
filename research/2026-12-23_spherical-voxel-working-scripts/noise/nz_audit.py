"""The faults that an independent check found in the step on the vacuum's noise (section 9HG), tested again. Needs out/net_keeps.json and out/magnet.json. Writes out/audit.json; half a minute.

ends      other ways for light's waves to end than a sharp edge at a wave number, and what they do to the magnet's excess
coarse    the same on the net itself, made so coarse that the electron's own length is a few hops
deep      weight, inertia and moment down to a voxel, on the net and in the smooth sum
speeds    light a little faster or slower than the electron's own top speed
line      what the electron's sea and a bent ring energy do to light's own line
shares    steady and moving part of light's field; how early the logarithm sets in; the other yardstick for the moment
Electron's own wave number 1, shares in alpha/2 pi, unless said otherwise."""
import json, math, os
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar
from nz_core import S, add, net_points, on_net, read, shell, total
from nz_closed import share
from nz_check import G, G4, ONE, WY, Y, at_rest

HERE = os.path.dirname(os.path.abspath(__file__)); AL = 1 / 137.035999; E2 = 4 * math.pi * AL; A0 = AL / 2 / math.pi; LAM = 3.8615926744e-13; GEV = .51099895e-3; MUON = 206.7682827


# ---------------------------------------------------------------- ends
def slope(k):
    """Of the share with a sharp edge at the wave number k, by hand from the closed form."""
    r = math.sqrt(1 + k * k); v = k / r; return 2 / 3 * (1 / (1 + v) ** 2 + 3 - 6 * v * v) / r ** 3


def heavy(M):
    """Light with a weight M in place of light: its share (textbook)."""
    return quad(lambda x: 2 * x * x * (1 - x) / (x * x + (1 - x) * M * M), 0, 1, epsabs=1e-13, epsrel=1e-13, limit=400)[0]


def x4(s): return (math.sqrt(s * s + 4 * s) - s) / 2


def four(Q):
    """Share of all waves whose square of wave number and rate together (time turned to a fourth direction) stays under Q^2. From the jump of heavy(M) at M^2 = -s: the slope in s is 2 x^2 (1 - x)/(s sqrt(s^2 + 4 s)), and the sum over s is this."""
    return 1 - (1 - x4(Q * Q)) ** 2


def dfour(s): x = x4(s); return 2 * x * x * (1 - x) / (s * math.sqrt(s * s + 4 * s))


def soft(w, K): return quad(lambda y: slope(math.exp(y)) * math.exp(y) * w(math.exp(y) / K), -25, 25, epsabs=1e-11, limit=800)[0]


def ends():
    o = {}; gap = max(abs(quad(lambda y: dfour(math.exp(y)) * math.exp(2 * y) / (math.exp(y) + M * M), -40, 30, epsabs=1e-14, limit=500)[0] - heavy(M)) for M in (.1, .5, 1., 3., 10.)); o["four-momentum form against heavy light, largest difference"] = gap
    ways = {"sharp, wave number": lambda K: float(share(K)), "sharp, four-momentum": four, "a heavy partner of light taken off": lambda K: 1 - heavy(K), "bell curve in four-momentum": lambda K: quad(lambda y: dfour(math.exp(y)) * math.exp(y - math.exp(y) / K ** 2), -60, 20, epsabs=1e-13, limit=500)[0]}
    ease = {"exp(-k)": lambda x: math.exp(-min(x, 700)), "exp(-k^2)": lambda x: math.exp(-min(x * x, 700)), "1/(1+k^2)": lambda x: 1 / (1 + x * x), "1/(1+k^2)^2": lambda x: 1 / (1 + x * x) ** 2}
    for n, w in ease.items(): ways["soft, wave number, " + n] = lambda K, w=w: soft(w, K)
    for n, F in ways.items():
        top = minimize_scalar(lambda y: -F(math.exp(y)), bounds=(-2, 5), method="bounded", options={"xatol": 1e-7}); o[n] = {"ends at the own wave number": F(1.), "half at": brentq(lambda K: F(K) - .5, 1e-3, 1.1), "nine tenths at": brentq(lambda K: F(K) - .9, 1e-3, math.exp(top.x)), "most": max(-top.fun, 1.), "right by chance if it ends at": brentq(lambda K: F(K) - 1, .3, math.exp(top.x)) if -top.fun > 1 + 1e-4 else None, "the muon's excess if light ends at the electron's own wave number": F(1 / MUON)}
    o["1 part in 1e9, GeV"] = {"sharp, wave number": math.sqrt(11 / 12 * 1e9) * GEV, "a heavy partner of light taken off": math.sqrt(2 / 3 * 1e9) * GEV, "sharp, four-momentum": 1e9 ** .25 * GEV, "tails times K^2, K^2, K^4": [(share(1e3) - 1) * 1e6, heavy(300.) * 9e4, (1 - four(100.)) * 1e8]}
    return o


# ---------------------------------------------------------------- the net
def coarse():
    o = {}
    for hops in (1., 2., 2.5, 5.): m = 1 / hops; k, w = net_points(m, 40, 8); o["%g hops" % hops] = on_net(add(total(k, w, m, 0., False, "F")), m, 0.)["excess"] * E2 / A0
    return o


def deep():
    net = json.load(open(os.path.join(HERE, "out", "net_keeps.json"))); mag = json.load(open(os.path.join(HERE, "out", "magnet.json"))); m, unit = 1e-5, 3 * AL / 2 / math.pi; a = next(v for q, v in net.items() if q.startswith("m=%g way=F" % m))["added"]; o = {}
    for d in (5e-28, 3.5e-29):
        L = math.log(m * LAM / d); K = LAM / d; rest = (3 * math.asinh(K) - 1 / (1 + math.sqrt(1 + 1 / K ** 2))) * A0; q = {"rest": a["rest"] + unit * L, "inertia": a["inertia"] + unit * L, "moment": a["moment"] - unit * L}
        o["%g m" % d] = {"net": q, "net: moment and inertia together": q["moment"] + q["inertia"], "smooth sum: rest": rest, "smooth sum: inertia, moment": mag["bands"]["inertia and moment in all down to %g m, by the smooth sum" % d]}
    o["smooth sum: electron over light, less one"] = math.sqrt((1 + o["5e-28 m"]["smooth sum: rest"]) / (1 + o["5e-28 m"]["smooth sum: inertia, moment"][0])) - 1; o["the same, first order"] = AL / 6 / math.pi; return o


# ---------------------------------------------------------------- light and the electron at two speeds
def all_waves(c): return sum(quad(lambda y: read(add(shell(math.exp(y), 1., "C", 6, c)), 1.)["excess"] * E2 / A0, a, b, epsabs=1e-11, limit=200)[0] for a, b in ((-16, -2), (-2, 2), (2, 8), (8, 13)))


def vertex(p2, p1, E, k3, c, scale):
    """As in nz_check.py, with light's steady part and its moving part (rate c k) by themselves."""
    x = np.tan(Y * math.pi / 2) * scale; wx = WY * math.pi / 2 * (1 + (x / scale) ** 2) * scale / 2 / math.pi; q4 = x + 1j * E; k2 = k3 @ k3
    def S4(v): return (-1j * q4[:, None, None] * G4 - 1j * sum(G[j] * v[j] for j in range(3)) + ONE) / (q4 ** 2 + v @ v + 1)[:, None, None]
    mid = S4(np.array(p2) + k3) @ (1j * G[0]) @ S4(np.array(p1) + k3); st, mv = (np.einsum("n,nij->ij", wx / b, mid) for b in (k2, x ** 2 + c * c * k2)); out = -G4 @ st @ G4
    for i in range(3):
        for j in range(3): out = out - ((i == j) - k3[i] * k3[j] / k2) * G[i] @ mv @ G[j]
    return out


def band(k, c, h=2e-3, na=6):
    g, wg = np.polynomial.legendre.leggauss(na); spin = way = 0.; sc = math.sqrt(k * max(k, .1)); (E1, R1, _), (_, _, L2), (E3, R3, L3) = at_rest((0, 0, -h), 1.), at_rest((0, 0, h), 1.), at_rest((h, 0, 0), 1.); t1, t2 = L2 @ (1j * G[0]) @ R1, L3 @ (1j * G[0]) @ R3
    for z, w in zip(g, wg):
        for ph in (np.arange(2 * na) + .5) * math.pi / na:
            s = math.sqrt(1 - z * z); k3 = k * np.array([s * math.cos(ph), s * math.sin(ph), z]); W = w * math.pi / na * k ** 3 / (2 * math.pi) ** 3
            spin += W * ((L2 @ vertex((0, 0, h), (0, 0, -h), E1, k3, c, sc) @ R1)[0, 1] / t1[0, 1]).real; way += W * ((L3 @ vertex((h, 0, 0), (h, 0, 0), E3, k3, c, sc) @ R3).trace() / t2.trace()).real
    return (spin - way) * E2 / A0


def speeds():
    r = {c: all_waves(c) for c in (.98, .99, 1., 1.01, 1.02)}; near, wide = (r[1.01] - r[.99]) / .02, (r[1.02] - r[.98]) / .04; s = (4 * near - wide) / 3
    two = {str(k): [(shell_(k, 1.02) - shell_(k, .98)) / .04, (band(k, 1.02) - band(k, .98)) / .04] for k in (.1, .3, 1., 3.)}
    return {"excess with light faster by nothing": r[1.], "slope of the excess in light's speed over the electron's": s, "-7/3": -7 / 3, "slope band by band, nz_core and the separate working": two, "1 part in 1e9 asks for speeds equal to": 1e-9 / abs(s),
            "the same if light's strength is taken from atoms kicked by light": 1e-9 / abs(s + 1), "excess changed by the net's own pull left untuned, 0.94 per cent, relative": all_waves(1 / (1 - .0093675815778832)) - 1}


def shell_(k, c): return read(add(shell(k, 1., "C", 6, c)), 1.)["excess"] * E2 / A0


# ---------------------------------------------------------------- light's own line
AX = [np.kron(S[0], s) for s in S] + [np.kron(S[2], np.eye(2))]; MA = np.stack(AX)


def sea(m, r, nx=48, ny=8, part=(.4, .2, .1)):
    """What the filled sea of one electron on the cubic net answers to an even electric and an even magnetic field, over e^2, per 1/2 E^2 and 1/2 B^2 of light. Field with a small wave number along x, carried to none; what the points give at none, which should be nought, is taken off."""
    k, w = net_points(m, nx, ny); o = []
    def P(d, s): e = np.sqrt((d * d).sum(1)); return .5 * (np.eye(4) + s * np.einsum("na,aij->nij", d / e[:, None], MA)), e
    vec = lambda k: np.stack([np.sin(k[:, 0]), np.sin(k[:, 1]), np.sin(k[:, 2]), m + r * (3 - np.cos(k).sum(1))], 1)
    for f in (0., *part):
        q = f * m; el = ma = 0.
        for i in range(0, len(k), 40000):
            K, W = k[i:i + 40000], w[i:i + 40000]; h = np.array([q / 2, 0, 0]); (A, ea), (B, eb), (F, _) = P(vec(K - h), -1), P(vec(K + h), 1), P(vec(K), -1); c, s = np.cos(K[:, 1])[:, None, None], np.sin(K[:, 1])[:, None, None]
            J, T = c * AX[1] + r * s * AX[3], -s * AX[1] + r * c * AX[3]; el += (W * 2 * np.einsum("nij,nji->n", A, B).real / (ea + eb)).sum(); ma += (W * (np.einsum("nij,nji->n", F, T).real - 2 * np.einsum("nij,njk,nkl,nli->n", A, J, B, J, optimize=True).real / (ea + eb))).sum()
        o.append((el, ma))
    o = (np.array(o[1:]) - o[0]) / (np.array(part)[:, None] * m) ** 2; a, b = (4 * o[1] - o[0]) / 3, (4 * o[2] - o[1]) / 3; return ((16 * b - a) / 15).tolist()


def levels(m, r, qs=(90, 120), nz=40, nk=2):
    """The magnetic side by another way: the sea's whole energy with one flux quantum on q rings, q sites to a period, carried to no field."""
    def one(q):
        ph = 2 * math.pi / q; hop = np.roll(np.eye(q), 1, axis=1); Sx, Cx = (hop - hop.T) / 2j, (hop + hop.T) / 2; tot = 0.
        for a in range(nk):
            y = (a + .5) / nk * ph + ph * np.arange(q)
            for b in range(nz): z = (b + .5) * 2 * math.pi / nz; D = np.kron(Sx, S[0]) + np.kron(np.diag(np.sin(y)), S[1]) + np.kron(math.sin(z) * np.eye(q), S[2]) - 1j * np.kron(np.diag(m + r * (3 - np.cos(y) - math.cos(z))) - r * Cx, np.eye(2)); tot -= np.linalg.svd(D, compute_uv=False).sum() / q
        return tot / nk / nz
    g = (np.arange(96) + .5) * 2 * math.pi / 96; X, Y_, Z = np.meshgrid(g, g, g, indexing="ij"); none = -2 * np.sqrt(np.sin(X) ** 2 + np.sin(Y_) ** 2 + np.sin(Z) ** 2 + (m + r * (3 - np.cos(X) - np.cos(Y_) - np.cos(Z))) ** 2).mean()
    v = [2 * (one(q) - none) / (2 * math.pi / q) ** 2 for q in qs]; return (v[1] * qs[1] ** 2 - v[0] * qs[0] ** 2) / (qs[1] ** 2 - qs[0] ** 2)


def line():
    o = {}                                                                                              # the sea of a net that keeps the halves apart has eight corners, that of the other net one
    for r, n in ((0., "halves kept apart"), (1., "links turn the halves")): o[n] = {"light's speed shifted by one electron's sea, per cent, at 10, 100 and 1,000 hops": [100 * E2 * (b - e) / 2 for e, b in (sea(m, r) for m in (.1, .01, .001))], "magnetic side at 2 hops: small field, whole levels": [sea(.5, r)[1], levels(.5, r)]}
    # rings whose energy bends like a cosine: 1 - (mean square twist)/2 of their stiffness is left. Waves' mean rate over sqrt(U J), two of them to a cell, 3 rings on the cubic net and 4 on the four-port one
    q = (np.arange(160) + .5) * 2 * math.pi / 160; s = 4 * np.sin(q / 2) ** 2; cub = np.sqrt(s[:, None, None] + s[None, :, None] + s[None, None, :]).mean()
    d = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / math.sqrt(3); A = np.array([d[0] - d[3], d[1] - d[3], d[2] - d[3]]); B = 2 * math.pi * np.linalg.inv(A).T; f = (np.arange(80) + .5) / 80; k = np.stack(np.meshgrid(f, f, f, indexing="ij"), -1).reshape(-1, 3) @ B; dia = np.sqrt(16 - np.abs(np.exp(1j * k @ d.T).sum(1)) ** 2).mean()
    for n, rate, rings in (("cubic", cub, 3), ("four-port", dia, 4)): t = rate / rings * 4 * math.pi * AL; o["rings, " + n] = {"mean rate": float(rate), "mean square twist": float(t), "half a turn is so many times the root of that": math.pi / math.sqrt(t), "light slowed if the ring bends like a cosine, per cent": 100 * float(t) / 4}
    return o


# ---------------------------------------------------------------- shares, hops, yardstick
def shares():
    s = shell(1e4, 1., "C"); o = {q: {n: read(d, 1.)[q] / sum(read(e, 1.)[q] for e in s.values()) for n, d in s.items()} for q in ("rest", "inertia")}; f = lambda n: sum(quad(lambda y: read(shell(math.exp(y), 1., "C")[n], 1.)["excess"] * E2 / A0, a, b, epsabs=1e-11, limit=200)[0] for a, b in ((-16, -2), (-2, 2), (2, 8), (8, 13)))
    o["excess"] = {"steady": f("steady"), "moving": f("moving")}
    net = json.load(open(os.path.join(HERE, "out", "net_keeps.json"))); R = lambda m: next(v for q, v in net.items() if q.startswith("m=%g way=C" % m))["the same over m"]; o["weight added per factor e over 3 alpha/2 pi, between hops"] = {"%g and %g" % (1 / a, 1 / b): (R(b) - R(a)) / math.log(a / b) / (3 * AL / 2 / math.pi) for a, b in ((.2, .1), (.1, .05), (.05, .025), (.02, .01))}
    b = [(k, read(add(shell(k, 1., "F")), 1.)) for k in np.exp(np.linspace(math.log(1e-3), math.log(1e3), 61))]; o["moment in magnetons of the electron with its field: smallest band, largest band"] = [min((v["moment"] + v["rest"]) * E2 / A0 for _, v in b), max((v["moment"] + v["rest"]) * E2 / A0 for _, v in b)]
    o["the same, all waves"] = quad(lambda y: (lambda v: v["moment"] + v["rest"])(read(add(shell(math.exp(y), 1., "F")), 1.)) * E2 / A0, -14, 9, epsabs=1e-9, limit=400)[0]; return o


if __name__ == "__main__":
    out = {}
    for f in (ends, coarse, deep, speeds, line, shares): out[f.__name__] = f(); print(f.__name__, json.dumps(out[f.__name__], indent=1), flush=True)
    json.dump(out, open(os.path.join(HERE, "out", "audit.json"), "w"), indent=1)
