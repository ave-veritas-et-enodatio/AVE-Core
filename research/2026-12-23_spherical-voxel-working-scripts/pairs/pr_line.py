"""The electron's line with light on it, in the steady state. Units: the rest rate and the top speed are one, so lengths are in the electron's own length.
Nothing is stepped in time: each part solves the harmonic balance for the sidebands, or a chain of sections at one frequency.
Usage: pr_line.py convert | held | steady"""
import sys, json, math, itertools, numpy as np, scipy.linalg as la
SG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex); TX, TZ = np.array([[0, 1], [1, 0.]]), np.diag([1., -1.]); I2, I4 = np.eye(2), np.eye(4)
AL = [np.kron(TX, s) for s in SG]; BE = np.kron(TZ, I2)                                          # (V, I) times spin
def bands(lo, hi): return list(itertools.product(range(lo, hi + 1), repeat=2))
def solve(N, L, side, inc, OL, OR):
    """Waves on a stretch 0..L with slope i N, one wave coming in from the given side. OL and OR are the outgoing sets on the left and on the right. Returns the outgoing amounts."""
    n = len(N); k, v = la.eig(N); up = k.imag >= 0; near, far = np.where(up, 1, np.exp(-1j * k * L * ~up)), np.where(up, np.exp(1j * k * L * up), 1); A = np.zeros((2 * n, 2 * n), complex); A[:n, :n], A[n:, :n] = v * near, v * far; A[:n, n:n + OL.shape[1]] = -OL; A[n:, n + OL.shape[1]:] = -OR; r = np.zeros(2 * n, complex); r[(0 if side == "L" else n):][:n] = inc; x = np.linalg.solve(A, r); return x[n:n + OL.shape[1]], x[n + OL.shape[1]:]
def dirac(E, w1, w2, a1, a2, L, side="R", sb=bands(-1, 2), e1=0, e2=1):
    """A filled wave of rate -E meets two lights head on over a stretch L. Shares of its flow that come out, by sideband."""
    n = len(sb); S = AL[2]; N = np.zeros((4 * n, 4 * n), complex); at = {b: i for i, b in enumerate(sb)}; modes = []
    for (p, q), i in at.items():
        w = -E + p * w1 + q * w2; ka = p * w1 - q * w2; B = S @ (w * I4 - BE); N[4 * i:4 * i + 4, 4 * i:4 * i + 4] = B - ka * I4
        for d, g, e in (((1, 0), a1, e1), ((0, 1), a2, e2)):
            for s in (1, -1):
                j = at.get((p - s * d[0], q - s * d[1]))
                if j is not None: N[4 * i:4 * i + 4, 4 * j:4 * j + 4] -= g / 2 * S @ AL[e]
        k, v = la.eig(B)
        if abs(w) > 1:
            u = []                                                                              # one spin at a time, so that flows do not mix
            for s in (0, 1):
                b = B[np.ix_([s, s + 2], [s, s + 2])]; kk, vv = la.eig(b)
                for c in (0, 1): z = np.zeros(4, complex); z[[s, s + 2]] = vv[:, c]; f = (z.conj() @ S @ z).real; u.append((np.sign(f), z / math.sqrt(abs(f)), (p, q), w, True))
            modes += u
        else: modes += [(np.sign(k[c].imag), v[:, c], (p, q), w, False) for c in range(4)]
    def col(m): z = np.zeros(4 * n, complex); i = at[m[2]]; z[4 * i:4 * i + 4] = m[1]; return z
    OR, OL = [m for m in modes if m[0] > 0], [m for m in modes if m[0] < 0]; inc = next(m for m in (OL if side == "R" else OR) if m[2] == (0, 0)); l, r = solve(N, L, side, col(inc), np.array([col(m) for m in OL]).T, np.array([col(m) for m in OR]).T)
    get = lambda x, O, f: float(sum(abs(c) ** 2 for c, m in zip(x, O) if m[4] and f(m))); up = get(l, OL, lambda m: m[3] > 0) + get(r, OR, lambda m: m[3] > 0); dn = get(l, OL, lambda m: m[3] < 0) + get(r, OR, lambda m: m[3] < 0); return up, dn
def plain(E, w1, w2, a1, a2, L, side="R", sb=bands(-1, 2)):
    """The same law of rate against wave number without exclusion: a wave of one part, whose flow changes sign with its rate. The two lights have one polarization, since crossed ones do nothing here."""
    n = len(sb); at = {b: i for i, b in enumerate(sb)}; N = np.zeros((2 * n, 2 * n), complex); modes = []
    for (p, q), i in at.items():
        w = -E + p * w1 + q * w2; ka = p * w1 - q * w2; N[2 * i, 2 * i] = N[2 * i + 1, 2 * i + 1] = -ka; N[2 * i, 2 * i + 1] = 1; N[2 * i + 1, 2 * i] = w * w - 1 - (a1 * a1 + a2 * a2) / 2
        for d, g in (((1, 1), a1 * a2 / 2), ((1, -1), a1 * a2 / 2), ((2, 0), a1 * a1 / 4), ((0, 2), a2 * a2 / 4)):
            for s in (1, -1):
                j = at.get((p - s * d[0], q - s * d[1]))
                if j is not None: N[2 * i + 1, 2 * j] -= g
        k = np.sqrt(complex(w * w - 1))
        if abs(w) > 1: modes += [(np.sign(s * w), np.array([1, s * k]) / math.sqrt(k.real), (p, q), w, True) for s in (1, -1)]
        else: modes += [(s, np.array([1, s * k]), (p, q), w, False) for s in (1, -1)]
    def col(m): z = np.zeros(2 * n, complex); i = at[m[2]]; z[2 * i:2 * i + 2] = m[1]; return z
    OR, OL = [m for m in modes if m[0] > 0], [m for m in modes if m[0] < 0]; inc = next(m for m in (OL if side == "R" else OR) if m[2] == (0, 0)); l, r = solve(N, L, side, col(inc), np.array([col(m) for m in OL]).T, np.array([col(m) for m in OR]).T)
    get = lambda x, O, f: float(sum(abs(c) ** 2 for c, m in zip(x, O) if m[4] and f(m))); up = get(l, OL, lambda m: m[3] > 0) + get(r, OR, lambda m: m[3] > 0); dn = get(l, OL, lambda m: m[3] < 0) + get(r, OR, lambda m: m[3] < 0); return up, dn
def convert():
    """Q302. Lights of 1.2 rest rates each; the filled wave's rate is tried over a range about the matched one and the largest share kept."""
    out = []
    for a in (.1, .2, .4, .8):
        for L in (5, 20, 80, 320) if a < .3 else (2, 5, 20, 80):
            r = {"strength": a, "length": L}
            for name, f in (("with exclusion", dirac), ("without", plain)):
                best = (0, 0, 0); mid, wide = 1.2, max(.05, 6 / L)
                for rnd in range(3):
                    es = np.linspace(mid - wide, mid + wide, 25) + 3e-7; es = es[es > 1.0005]; v = [(f(float(e), 1.2, 1.2, a, a, L) + (float(e),)) for e in es]; b = max(v); best = max(best, b); mid, wide = b[2], wide / 6
                r[name] = {"share out as an electron's wave": best[0], "share left as a filled wave": best[1], "at": best[2]}
            out.append(r); print(r, flush=True)
    return {"lights, rest rates each": 1.2, "rows": out}
def floquet(w, a, sb=bands(-3, 4)):
    """The harmonic balance at wave number nought with two equal crossed lights head on: the most of a filled wave that is ever turned over into the electron's."""
    n = len(sb); at = {b: i for i, b in enumerate(sb)}; M = np.zeros((4 * n, 4 * n), complex)
    for (p, q), i in at.items():
        M[4 * i:4 * i + 4, 4 * i:4 * i + 4] = (p - q) * w * AL[2] + BE - (p + q) * w * I4
        for d, e in (((1, 0), 0), ((0, 1), 1)):
            j = at.get((p - d[0], q - d[1]))
            if j is not None: M[4 * i:4 * i + 4, 4 * j:4 * j + 4] += a / 2 * AL[e]; M[4 * j:4 * j + 4, 4 * i:4 * i + 4] += a / 2 * AL[e]
    e, v = la.eigh(M); i0, i1 = 4 * at[(0, 0)], 4 * at[(1, 1)]; lo = v[i0 + 2]; hi = v[i1:i1 + 2]; near = np.argsort(-abs(lo))[:2]; amp = (abs(hi[:, near] * lo[near].conj())).sum(1); return float((amp ** 2).max()), float((abs(lo[near]) ** 2).sum()), e[near]
def held(a=.1):
    """Q308, and the line's shift and width from the same balance."""
    ws = 1 + a * a * np.unique(np.r_[np.linspace(-1, 2, 61), np.linspace(.3, .7, 41)]); v = [floquet(float(w), a) for w in ws]; from scipy.optimize import minimize_scalar; r = minimize_scalar(lambda w: -floquet(w, a)[0], bounds=(1, 1 + a * a), method="bounded", options=dict(xatol=1e-7)); top = float(r.x)
    gap = lambda w: np.ptp(floquet(w, a)[2]); return {"strength": a, "lights at": ws.tolist(), "most turned over": [x[0] for x in v], "held at the rest rate": floquet(1., a)[0], "best rate": top, "there": -float(r.fun), "line moved, per a squared, in rest rates": 2 * (top - 1) / a ** 2, "tie, per quarter of a squared": float(gap(top) / 2 / (a * a / 4)), "kept in the two levels": floquet(top, a)[1]}
def steady(drop=14., step=.004):
    """Q309. A chain of sections, each with its own rate against its stopband, tilted by a steady field."""
    out = []
    for f in (1., .5, .3, .2):
        n = int(round(drop / f / step)); z = drop / f / n; U = drop * ((np.arange(n) + .5) / n - .5); y = lambda w: np.array([math.sqrt((w + 1) / (w - 1)) if w > 1 else math.sqrt((-w - 1) / (1 - w)), 1.]); x = np.array([y(drop / 2)[0], 1.], complex); x = x / math.sqrt(2 * abs(x[0] * x[1]))      # leaving to the right, unit flow
        for u in U[::-1]:                                                                       # local rate w = u: filled side at the left (w < -1), electron side at the right
            p, q = u + 1, u - 1; k = np.sqrt(complex(p * q)); c, s = np.cos(k * z), (np.sin(k * z) / k if abs(k) > 1e-12 else z); x = np.array([c * x[0] - 1j * p * s * x[1], c * x[1] - 1j * q * s * x[0]])
        w = -drop / 2; r = math.sqrt((w + 1) / (w - 1)); go = (x[0] / r + x[1]) / 2; back = (x[1] - x[0] / r) / 2; inn, ref = 2 * r * abs(go) ** 2, 2 * r * abs(back) ** 2; out.append({"field over E_S": f, "passed": float(1 / inn), "expected": math.exp(-math.pi / f), "ratio": float(1 / inn / math.exp(-math.pi / f)), "passed and returned": float((1 + ref) / inn), "loss in dB": float(10 * math.log10(inn)), "sections": n})
    return {"rows": out}
if __name__ == "__main__":
    a = sys.argv[1:]; r = globals()[a[0]](*[float(x) for x in a[1:]]); json.dump(r, open("line_" + "_".join(a) + ".json", "w"), indent=1); print("_".join(a), json.dumps(r)[:1800])
