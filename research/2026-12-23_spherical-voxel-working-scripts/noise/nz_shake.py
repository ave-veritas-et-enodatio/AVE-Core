"""Q868: how far light's noise shakes an electron in hydrogen, and what that does to its levels. Writes out/shake.json.

The atom's own mean rate is worked here and not taken from a book: every state that a momentum can reach from 2S and 2P, on a graded row of splines, weighted with |<m|p|n>|^2 (E_m - E_n)."""
import json, math, os
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import eigh

HERE = os.path.dirname(os.path.abspath(__file__)); AL = 1 / 137.035999; LAM = 3.8615926744e-13; MC2 = .51099895069e6; RY = 13.605693123; HZ = MC2 / 4.135667696e-15
R2S = lambda r: r * (2 - r) * np.exp(-r / 2) / math.sqrt(8); D2S = lambda r: (2 - 2 * r - r * (2 - r) / 2) * np.exp(-r / 2) / math.sqrt(8)      # r times the radial wave, and its slope
R2P = lambda r: r ** 2 * np.exp(-r / 2) / math.sqrt(24); D2P = lambda r: (2 * r - r ** 2 / 2) * np.exp(-r / 2) / math.sqrt(24)


def splines(n, small, large, k=9):
    knots = np.concatenate([[0.] * k, [0.], small * (large / small) ** (np.arange(n) / (n - 1.)), [large] * k]); pieces = np.unique(knots); x, w = np.polynomial.legendre.leggauss(k + 3); r = (pieces[:-1, None] + (x + 1) / 2 * np.diff(pieces)[:, None]).ravel(); wr = (w / 2 * np.diff(pieces)[:, None]).ravel()
    m = len(knots) - k - 1; B = np.zeros((len(r), m)); D = np.zeros_like(B)
    for i in range(m): c = np.zeros(m); c[i] = 1; s = BSpline(knots, c, k); B[:, i] = s(r); D[:, i] = s.derivative()(r)
    B, D = B[:, 1:-1], D[:, 1:-1]; size = np.sqrt((B * wr[:, None] * B).sum(0)); return r, wr, B / size, D / size      # each spline of size one, or rounding spoils the fast states


def mean_rate(state, n=150, small=1e-4, large=120.):
    """ln of the mean rate in units of Ry (Bethe's logarithm) for 2S or 2P, and the sum of the weights over its known value."""
    r, w, B, D = splines(n, small, large); f, df, l = (R2S, D2S, 0) if state == "2S" else (R2P, D2P, 1); up = down = 0.
    for L in ((1,) if l == 0 else (0, 2)):
        H = (D * w[:, None]).T @ D / 2 + (B * (w * (L * (L + 1) / (2 * r ** 2) - 1 / r))[:, None]).T @ B; N = (B * w[:, None]).T @ B; e, v = eigh(H, N)
        # slope operator between l and L on r times the radial wave: d/dr - (l+1)/r going up, d/dr + l/r going down; share of the angles max(l, L)/(2 l + 1)
        g = df(r) - (l + 1) / r * f(r) if L == l + 1 else df(r) + l / r * f(r); a = v.T @ (B.T @ (w * g)); q = a ** 2 * max(l, L) / (2 * l + 1); d = e + 1 / 8; ok = np.abs(d) > 1e-9
        up += float((q[ok] * d[ok] * np.log(2 * np.abs(d[ok]))).sum()); down += float((q[ok] * d[ok]).sum())
    # for S states the weights sum to 2/n^3 = 1/4; for the others they sum to nought and the logarithm is counted against the same 2/n^3
    return up / .25, down / .25


if __name__ == "__main__":
    s = {x: mean_rate(x) for x in ("2S", "2P")}; s2 = {x: mean_rate(x, 170, 3e-5, 140.) for x in ("2S", "2P")}; print(s, s2)
    b2s, b2p = s2["2S"][0], s2["2P"][0]; rate = math.exp(b2s) * RY; log = math.log(MC2 / rate); shake = math.sqrt(2 * AL / math.pi * log); lift = AL * shake ** 2 / 12 * AL ** 3 * HZ / 1e6; unit = AL ** 5 * HZ / (6 * math.pi) / 1e6
    lead = {"2S": unit * (math.log(1 / AL ** 2) - b2s + 19 / 30), "2P": unit * (-b2p - 1 / 8)}; blur = math.sqrt(.75)
    watch = lambda t: math.sqrt(2 * AL / math.pi * math.log(MC2 / 6.582119569e-16 * t))
    out = {"ln of the mean rate over Ry": {"2S": s, "finer": s2}, "mean rate of 2S, eV": rate, "shake, own lengths": shake, "shake, m": shake * LAM, "lift of 2S by the shake, MHz": lift, "leading sum, MHz": lead, "2S over 2P, MHz": lead["2S"] - lead["2P"], "over the measured 1057.8298": (lead["2S"] - lead["2P"]) / 1057.8298,
           "pairs alone, MHz": -unit / 5, "the magnet's excess on 2S and on 2P, MHz": [unit / 2, -unit / 8], "blur from its own turning, m": blur * LAM, "blur over shake": blur / shake, "a free electron watched for a second, own lengths": watch(1.), "hardest hits: ball of that width, q r at 200 GeV": 200e9 * shake * LAM / 1.973269804e-7}
    print(json.dumps({k: v for k, v in out.items() if not k.startswith("ln")}, indent=1)); json.dump(out, open(os.path.join(HERE, "out", "shake.json"), "w"), indent=1)
