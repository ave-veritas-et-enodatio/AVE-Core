"""ADDED AFTER the lines. At the whirling trap's resting shape, how even is the wave's push over the wall? And how the push parts when
the wave swings along one line across the axis instead of whirling (x against y)."""
import json, sys, numpy as np
from numpy.polynomial import legendre as Lg
import tr_wall
def even(eta, m, N, par, th):
    # least-squares carry the solved wave to the wall: refit H on a ring of points just inside is avoided by evaluating the same basis at r = 1
    src = open(tr_wall.__file__).read(); body = src[src.index("def solve("):src.index("def geo(")]
    new = body.replace("def solve(eta, m, N, par, fields=False):", "def wall(eta, m, N, par, T, y, th):").replace("x, w = Lg.leggauss(N + 8); r = (x + 1) / 2; wr = w / 2 * r * r; mu, wm = Lg.leggauss(2 * N + 8)", "")
    i = new.index("    RR, MM ="); j = new.index("    def col("); new = new[:i] + "    p = np.sin(th); z = np.cos(th); W = 1 + 0 * p\n" + new[j:]
    new = new[:new.index("B = np.array(B).T;")] + "B = np.array(B).T; C = np.array(C).T; return (B @ T @ y).reshape(3, -1), (C @ T @ y).reshape(3, -1)\n"
    new = new.replace("\n    a, c = 1.0, eta; \n", "\n    a, c = 1.0, eta\n")
    s2 = body.replace("    if not fields: return k0\n", "    return k0, T, vh[idx[-1]]\n"); g = dict(np=np, Lg=Lg); exec(s2, g); k0, T, y = g["solve"](eta, m, N, par); exec(new, g); H, C = g["wall"](eta, m, N, par, T, y, th)
    E = C / k0; return k0, (H ** 2).sum(0) - (E ** 2).sum(0), (H ** 2).sum(0), (E ** 2).sum(0), H, E
mu, wm = Lg.leggauss(60); th = np.concatenate([[1e-4], np.arccos(mu[mu > 0][::-1]), [np.pi / 2]]); wt = np.concatenate([[0], wm[mu > 0][::-1], [0]]); out = {}
for name, eta, m, par in (("round standing", 1.0, 0, "odd"), ("round whirling", 1.0, 1, "even"), ("resting whirling, push", 1.3879314, 1, "even")):
    k, p, h2, e2, H, E = even(eta, m, 14, par, th); a, c = 1.0, eta; n = np.array([np.sin(th) / a, np.cos(th) / c]); n /= np.sqrt((n ** 2).sum(0))
    dA = wt * np.sqrt((c * np.sin(th)) ** 2 + (a * np.cos(th)) ** 2); mean = np.sum(p * dA) / np.sum(dA); out[name] = dict(pole=float(p[0] / mean), waist=float(p[-1] / mean), lo=float(p.min() / mean), hi=float(p.max() / mean)); print(name, out[name])
json.dump(out, open(sys.argv[1], "w"))
