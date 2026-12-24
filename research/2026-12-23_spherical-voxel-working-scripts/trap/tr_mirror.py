"""ADDED AFTER the lines. A wall that lets nothing out lets nothing in. How a light-tight ball of the trap's size scatters light, beside the
measured electron (Klein and Nishina's formula). Exact series for a perfectly reflecting ball. Also the trap in SI units."""
import json, sys, numpy as np
from scipy.special import spherical_jn as jn, spherical_yn as yn
hb, c, me, e0, q = 1.054571817e-34, 299792458.0, 9.1093837e-31, 8.8541878e-12, 1.602176634e-19
W = me * c * c; lam = hb / (me * c); re = 2.8179403e-15; a = float(sys.argv[2]) * lam
def ball(x):
    l = np.arange(1, int(x + 4 * x ** (1 / 3) + 12)); j, y = jn(l, x), yn(l, x); dj, dy = j + x * jn(l, x, True), y + x * yn(l, x, True); h, dh = j + 1j * y, dj + 1j * dy
    return 2 * np.pi / x ** 2 * np.sum((2 * l + 1) * (abs(j / h) ** 2 + abs(dj / dh) ** 2))        # over radius squared
def kn(E):
    g = E * 1e3 * q / W; return 2 * np.pi * re ** 2 * ((1 + g) / g ** 2 * (2 * (1 + g) / (1 + 2 * g) - np.log(1 + 2 * g) / g) + np.log(1 + 2 * g) / (2 * g) - (1 + 3 * g) / (1 + 2 * g) ** 2)
rows = []
for E in (1, 5, 10, 17.4, 30, 59.5, 100, 200, 383, 661.7, 1000):
    x = E * 1e3 * q / (hb * c) * a; s = ball(x) * a * a; rows.append((E, x, s, kn(E), s / kn(E))); print("%7.1f keV  ka %.4f  ball %.3e m2  electron %.3e m2  ratio %.3g" % rows[-1])
V = 4 / 3 * np.pi * a ** 3; B = W / 4 / V; u = 3 * B; E = np.sqrt(u / e0); Es = me ** 2 * c ** 3 / (q * hb)
d = dict(radius=a, over_lam=a / lam, push=B, inside=u, field=E, over_schwinger=E / Es, Znuc=E * 4 * np.pi * e0 * a * a / q, wave_keV=0.75 * W / q / 1e3, rate=0.75 * W / (2 * np.pi * hb), rows=rows, check_small=ball(1e-2) / (10 * np.pi / 3 * 1e-8))
print({k: v for k, v in d.items() if k != "rows"}); json.dump(d, open(sys.argv[1], "w"))
