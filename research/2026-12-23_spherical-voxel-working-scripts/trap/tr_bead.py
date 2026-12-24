"""Ringing rates of a round bead whose electric store is raised (index n, magnetic side untouched). Exact matching at the rim.
x = rate times radius over light's speed outside. TE: electric part runs round; TM: magnetic part runs round. Q = Re x / (-2 Im x)."""
import json, sys, numpy as np, mpmath as mp
mp.mp.dps = 40
def pq(l, z):       # closed forms: z j_l(z) = P sin z + Q cos z, z h1_l(z) = (Q - i P) exp(iz)
    P = [mp.mpc(1), 1 / z]; Q = [mp.mpc(0), mp.mpc(-1)]
    for k in range(1, l): P.append((2 * k + 1) / z * P[k] - P[k - 1]); Q.append((2 * k + 1) / z * Q[k] - Q[k - 1])
    return P[l], Q[l]
def psi(l, z): P, Q = pq(l, z); return P * mp.sin(z) + Q * mp.cos(z)
def xi(l, z): P, Q = pq(l, z); return (Q - 1j * P) * mp.exp(1j * z)
def dlog(f, l, z): return f(l - 1, z) / f(l, z) - l / z        # f'/f for z times a spherical Bessel function
def F(kind, l, n):
    if kind == "TE": return lambda x: n * dlog(psi, l, n * x) - dlog(xi, l, x)
    return lambda x: dlog(psi, l, n * x) / n - dlog(xi, l, x)
start = {("TE", 1): mp.pi, ("TM", 1): mp.mpf("4.4934"), ("TE", 2): mp.mpf("4.4934"), ("TM", 2): mp.mpf("5.7635"), ("TE", 3): mp.mpf("5.7635")}
ns = [100, 80, 60, 50, 40, 30, 25, 20, 16, 14, 12, 10, 9, 8, 7, 6, 5, 4.5, 4, 3.6, 3.3, 3, 2.8, 2.6, 2.4, 2.2, 2.1, 2]
out = {}
def newton(f, x):
    for _ in range(200):
        h = abs(x) * mp.mpf(10) ** -15; g = f(x); d = (f(x + h) - f(x - h)) / (2 * h); s = g / d
        if abs(s) > abs(x) / 50: s *= abs(x) / 50 / abs(s)
        x -= s
        if abs(s) < abs(x) * mp.mpf(10) ** -24: return x
    raise ValueError("no root")
for (kind, l), nx in start.items():
    x = None; row = []
    for n in ns:
        n = mp.mpf(n)
        try: x = newton(F(kind, l, n), (nx / n) * (1 - mp.mpc(0, 1) * mp.mpf(10) ** -5) if x is None else x * row[-1][0] / n)
        except Exception as e: print(kind, l, n, "stopped", str(e)[:50]); break
        q = x.real / (-2 * x.imag); row.append((float(n), float(x.real), float(x.imag), float(q)))
    out["%s%d" % (kind, l)] = row
    print(kind, l, [(r[0], round(r[1] * r[0], 4), float("%.4g" % r[3])) for r in row if r[0] in (100, 50, 20, 10, 5, 3, 2)])
r = {a: b for a, b in ((t[0], t) for t in out["TE1"])}
p = np.log(r[100][3] / r[50][3]) / np.log(2); A = r[100][3] / 100 ** p
Qneed = 7.763440716e20 * 6.6e28 * 3.15576e7; out["law"] = dict(p=p, A=A, Qneed=Qneed, nneed=(Qneed / A) ** (1 / p))
print(out["law"]); json.dump(out, open(sys.argv[1], "w"))
