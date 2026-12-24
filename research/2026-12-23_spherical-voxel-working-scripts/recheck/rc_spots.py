"""Slow spots, second method. (a) A ball that slows light ten times: inside by the power series from the middle, outside by the outward wave, joined at the
rim. (b) The spot a wave makes for itself: a fixed-step rule of fourth order outward from the middle, at three steps."""
import sys, json, cmath, numpy as np
def inside(l, q, r=1.0):       # u'' = (l(l+1)/r^2 - q^2) u from the middle, u and u' at the rim
    a = 1 + 0j; u = a; d = (l + 1) * a
    for j in range(1, 200):
        a *= -q * q / ((2 * j + l + 1) * (2 * j + l) - l * (l + 1)); u += a; d += (2 * j + l + 1) * a
        if abs(a) * (2 * j + l + 1) < 1e-17 * abs(d) and j > abs(q): break
    return u, d
def outward(l, x):             # exp(ix) times a short sum; value and slope over value
    c = [1 + 0j]
    for m in range(1, l + 1): c.append(c[-1] * 1j * (l + m) * (l - m + 1) / (2 * m))
    s = sum(c[m] / x ** m for m in range(l + 1)); t = sum(-m * c[m] / x ** (m + 1) for m in range(l + 1)); return 1j + t / s
def gap(kind, l, n):
    def g(x): u, d = inside(l, n * x); return (d / (n * n if kind == "TM" else 1) - x * outward(l, x) * u) / (abs(u) + abs(d) / n)
    return g
def secant(g, a, b):
    ga, gb = g(a), g(b)
    for _ in range(200):
        c = b - gb * (b - a) / (gb - ga); a, ga = b, gb; b = c; gb = g(b)
        if abs(b - a) < 1e-15 * abs(b): break
    return b
out = dict(bead={})
for n in (2, 3, 5, 10, 20, 50):
    best = []
    for kind, l, x0 in (("TE", 1, np.pi), ("TM", 1, 4.4934)):
        y = x0 / 100 * (1 - 1e-5j)                                      # followed down from a hundred times, a tenth at a step
        for m in list(np.geomspace(100, n, max(2, int(np.log(100 / n) / .1)))): y = secant(gap(kind, l, m), y * .999, y) if m == 100 else secant(gap(kind, l, m), y * last / m * .999, y * last / m); last = m
        best.append((kind, l, y.real * n, y.real / (-2 * y.imag)))
    out["bead"][n] = best; print(n, [(a, b, round(c, 5), round(q, 4)) for a, b, c, q in best])
def spot(s, h, R=400.0):       # u = r f; the size is let shrink near the middle by stepping in r = sinh-like stretch y: r = y^2/(y+1)
    f0 = s ** .5; Y = R + 1; n = int(round(Y / h)); rr = lambda y: y * y / (y + 1); dr = lambda y: (y * y + 2 * y) / (y + 1) ** 2
    def acc(r, u): f = u / r if r > 0 else f0; return -(1 + f * f) * u
    def rhs(y, z): j = dr(y); return np.array([j * z[1], j * acc(rr(y), z[0])])
    z = np.array([0.0, f0]); y = 0.0; e = []; 
    for i in range(n):
        a = rhs(y, z); b = rhs(y + h / 2, z + h / 2 * a); c = rhs(y + h / 2, z + h / 2 * b); d = rhs(y + h, z + h * c); z = z + h / 6 * (a + 2 * b + 2 * c + d); y += h
        if rr(y) > R - 150: e.append(((z ** 2).sum(), dr(y)))
    e = np.array(e); return float(np.sqrt((e[:, 0] * e[:, 1]).sum() / e[:, 1].sum()) / f0)
out["spot"] = {str(s): [spot(s, h) for h in (.02, .01, .005)] for s in (1.0, 100.0)}; print(out["spot"]); json.dump(out, open(sys.argv[1], "w"), indent=1)
