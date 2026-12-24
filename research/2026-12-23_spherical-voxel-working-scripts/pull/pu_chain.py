"""The chain of hopping charges that push on each other when they meet (Lieb and Wu's exact solution): its two speeds, of charge and of spin.
Hop = 1, push = U hops, n charges a site, no magnetic pull. Fixed integral equations in one unknown on [-Q, Q], solved by Gauss points; Q found so that n comes out."""
import json, sys, numpy as np
from scipy.optimize import brentq
from scipy.special import digamma
def kern(x, u):      # (1/2pi) int dw exp(iwx)/(1 + exp(2u|w|)), in closed form through the digamma function
    y = 1j * x / (4 * u); return (digamma(1 + y) - digamma(0.5 + y)).real / (4 * np.pi * u)
def solve(U, n, N):
    u = U / 4; x, w = np.polynomial.legendre.leggauss(N)
    def dens(Q):
        k, W = Q * x, Q * w; S = np.sin(k); K = kern(S[:, None] - S[None], u); rho = np.linalg.solve(np.eye(N) - np.cos(k)[:, None] * K * W[None], np.full(N, 1 / (2 * np.pi))); return k, W, S, K, rho
    Q = brentq(lambda q: (lambda d: d[4] @ d[1])(dens(q)) - n, 0.3, 3.0, xtol=1e-12); k, W, S, K, rho = dens(Q); A = np.eye(N) - K * (np.cos(k) * W)[None]; Kq = kern(np.sin(Q) - S, u)
    f0 = np.linalg.solve(A, -2 * np.cos(k)); f1 = np.linalg.solve(A, np.ones(N)); at = lambda f, b: b + Kq @ (np.cos(k) * W * f); mu = at(f0, -2 * np.cos(Q)) / at(f1, 1.0); kap = f0 - mu * f1
    rq = 1 / (2 * np.pi) + np.cos(Q) * (Kq @ (W * rho)); q = lambda y: -2 * np.cos(y) - mu + kern(np.sin(y) - S, u) @ (np.cos(k) * W * kap); h = min(1e-4, u / 50); vc = ((3 * q(Q) - 4 * q(Q - h) + q(Q - 2 * h)) / (2 * h)) / (2 * np.pi * rq)
    e = np.exp(np.pi * (S - np.sin(min(Q, np.pi / 2))) / (2 * u)); vs = abs((e * np.cos(k) * W) @ kap / (4 * u * (e * W) @ rho)); return float(vc), float(vs), float(Q)
if __name__ == "__main__":
    out = []
    for U in (0.01, 0.03, 0.1, 0.3, 1, 2, 4, 6, 8, 10, 12, 15, 20, 100):
        a, b = solve(U, 0.5, 120 if U >= .3 else 700), solve(U, 0.5, 200 if U >= .3 else 1100); out.append(dict(U=U, charge=b[0], spin=b[1], ratio=b[0] / b[1], change=abs(a[0] / a[1] - b[0] / b[1]))); print("U %6.2f charge %.5f spin %.5f ratio %.5f  change with more points %.1e" % (U, b[0], b[1], b[0] / b[1], out[-1]["change"]), flush=True)
    json.dump(out, open(sys.argv[1], "w"))
