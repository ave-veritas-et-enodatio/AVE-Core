"""The whirling wave in a mirror-walled box, second method: free waves of a ball (each already exact inside) added up so that nothing electric is left
along the wall. The rate is where the best such sum leaves least on the wall for its size inside. Then the shape with the least rate at one room."""
import sys, json, numpy as np
from scipy.special import spherical_jn, lpmv
from scipy.optimize import minimize_scalar
def rows(k, r, th, L):
    x = np.cos(th); s = np.sin(th); z = k * r; out = []
    for l in range(1, L + 1):
        P = lpmv(1, l, x); Pm = lpmv(1, l - 1, x) if l > 1 else 0 * x; dP = (l * x * P - (l + 1) * Pm) / s; j = spherical_jn(l, z); g = j / z + spherical_jn(l, z, True); c = 1 / (np.abs(P).max() * np.abs(spherical_jn(l, k * 1.7)) + 1e-300)
        if l % 2: v = (l * (l + 1) * j / z * P, g * dP, g * P / s)          # electric part mostly along one line at the middle
        else: v = (0 * x, -P / s * j, -dP * j)
        out.append(np.stack(v) * c)
    return np.array(out)                                                  # waves, three parts, points
def rate(eta, L, near=None):
    t = (np.arange(4 * L) + .5) / (4 * L) * np.pi / 2; r = 1 / np.sqrt(np.sin(t) ** 2 + np.cos(t) ** 2 / eta ** 2); n = np.stack([np.sin(t) * r, np.cos(t) * r / eta ** 2]); n /= np.linalg.norm(n, axis=0); er, et = n[0] * np.sin(t) + n[1] * np.cos(t), n[0] * np.cos(t) - n[1] * np.sin(t); rng = np.random.default_rng(1); ti = np.arccos(rng.random(6 * L)); ri = rng.random(6 * L) ** (1 / 3) / np.sqrt(np.sin(ti) ** 2 + np.cos(ti) ** 2 / eta ** 2)
    def left(k):
        e = rows(k, r, t, L); b = np.concatenate([e[:, 0] * -et + e[:, 1] * er, e[:, 2]], 1).T; i = rows(k, ri, ti, L).reshape(L, -1).T; q, _ = np.linalg.qr(np.concatenate([b, i])); return np.linalg.svd(q[:len(b)], compute_uv=False)[-1]
    lo, hi = (1.5, 3.2) if near is None else (near - .08, near + .08); g = np.linspace(lo, hi, 60 if near is None else 9); v = [left(k) for k in g]; i = int(np.argmin(v)); z = minimize_scalar(left, bounds=(g[max(i - 1, 0)], g[min(i + 1, len(g) - 1)]), method="bounded", options=dict(xatol=1e-10)); return float(z.x), float(z.fun)
out = {}
for L in (8, 12, 16):
    k1, f1 = rate(1.0, L); size = lambda e, k: k * (4 / 3 * np.pi * e) ** (1 / 3); ke, _ = rate(1.39, L)
    tot = lambda e: size(e, rate(e, L, 2.7437 + (ke - 2.7437) * (e - 1) / .39)[0]); z = minimize_scalar(tot, bounds=(1.3, 1.48), method="bounded", options=dict(xatol=1e-5)); kr, fr = rate(z.x, L, ke); out[L] = dict(round=k1, left_round=f1, shape=float(z.x), k_there=kr, left_there=fr, total=float((z.fun / size(1.0, k1)) ** .75)); print(L, out[L], flush=True)
json.dump(out, open(sys.argv[1], "w"), indent=1)
