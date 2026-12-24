"""Lowest waves in a closed box with perfectly reflecting walls: a round body stretched or flattened along its axis.
Rayleigh-Ritz on the magnetic part with full vector polynomials on the box (natural condition: no electric part along the wall).
m = 0: a standing wave along the axis; m = 1: a wave whirling round it. Also the box's push along and across the axis, two ways."""
import json, sys, numpy as np
from numpy.polynomial import legendre as Lg
def solve(eta, m, N, par, fields=False):
    a, c = 1.0, eta; x, w = Lg.leggauss(N + 8); r = (x + 1) / 2; wr = w / 2 * r * r; mu, wm = Lg.leggauss(2 * N + 8)
    RR, MM = np.meshgrid(r, mu, indexing="ij"); W = (np.outer(wr, wm) * 2 * np.pi * a * a * c).ravel(); p = (RR * np.sqrt(1 - MM ** 2)).ravel(); z = (RR * MM).ravel()
    def col(k, i, j):       # p^k P_j(2p^2-1) P_i(z): value, d/dp, d/dz in scaled coordinates
        cj = np.eye(j + 1)[j]; ci = np.eye(i + 1)[i]; t = 2 * p * p - 1; J = Lg.legval(t, cj); dJ = Lg.legval(t, Lg.legder(cj)) * 4 * p if j else 0 * p; I = Lg.legval(z, ci); dI = Lg.legval(z, Lg.legder(ci)) if i else 0 * p
        pk = p ** k; return pk * J * I, ((k * p ** (k - 1) if k else 0 * p) * J + pk * dJ) * I / a, pk * J * dI / c
    B, C = [], []; s = np.sqrt(W); q = p * a; zero = 0 * p
    for comp, k in (("a", abs(m + 1)), ("b", abs(m - 1)), ("c", abs(m))):
        for i in range(N + 1):
            if (i % 2 == 0) != ((comp == "c") == (par == "even")): continue
            for j in range((N - k - i) // 2 + 1 if N >= k + i else 0):
                v, dp, dz = col(k, i, j)
                if comp == "a": h = (v / 2, dp / 2, dz / 2); g = h; Z = (zero, zero, zero)
                elif comp == "b": h = (v / 2, dp / 2, dz / 2); g = (-v / 2, -dp / 2, -dz / 2); Z = (zero, zero, zero)
                else: h = (zero,) * 3; g = (zero,) * 3; Z = (v, dp, dz)
                B.append(np.concatenate([s * h[0], s * g[0], s * Z[0]]))
                C.append(np.concatenate([s * (m * Z[0] / q + g[2]), s * (h[2] - Z[1]), s * (g[0] / q + g[1] + m * h[0] / q)]))
    B = np.array(B).T; C = np.array(C).T; U, S, V = np.linalg.svd(B, full_matrices=False); keep = S > 1e-11 * S[0]; T = V[keep].T / S[keep]
    u, sv, vh = np.linalg.svd(C @ T, full_matrices=False); idx = np.nonzero(sv > 1e-4)[0]; k0 = sv[idx[-1]]
    if not fields: return k0
    y = vh[idx[-1]]; H = (B @ T @ y).reshape(3, -1); E = (C @ T @ y).reshape(3, -1) / k0; h2 = (H ** 2).sum(1); e2 = (E ** 2).sum(1); tot = h2.sum() + e2.sum()
    return k0, float(1 - 2 * (h2[2] + e2[2]) / tot), float(1 - (h2[0] + h2[1] + e2[0] + e2[1]) / tot)      # share of the wave's energy that pushes along, across
def geo(eta):
    V = 4 / 3 * np.pi * eta
    if abs(eta - 1) < 1e-9: return V, 4 * np.pi
    if eta < 1: e = np.sqrt(1 - eta ** 2); return V, 2 * np.pi * (1 + eta ** 2 / e * np.arctanh(e))
    e = np.sqrt(1 - 1 / eta ** 2); return V, 2 * np.pi * (1 + eta / e * np.arcsin(e))
if __name__ == "__main__":
    m = int(sys.argv[2]); etas = [float(t) for t in sys.argv[3].split(",")]; Ns = [int(t) for t in sys.argv[4].split(",")]; out = []
    for eta in etas:
        best = min((solve(eta, m, Ns[0], q), q) for q in ("even", "odd")); q = best[1]; ks = [best[0]] + [solve(eta, m, n, q) for n in Ns[1:]]
        k, Pz, Px = solve(eta, m, Ns[-1], q, True); d = 1e-3; V, A = geo(eta); al = (solve(eta * (1 + d), m, Ns[-1], q) - solve(eta * (1 - d), m, Ns[-1], q)) / (2 * d * k)
        out.append(dict(m=m, eta=eta, par=q, k=k, ks=ks, Pz=Pz, Px=Px, Pz_shape=-al, V=V, A=A)); print("m%d ratio %.3f %s k*halfwidth %.6f (spread %.1e) push along %.5f (from shape %.5f) across %.5f  kV^1/3 %.5f  kA^1/2 %.5f" % (m, eta, q, k, max(ks) - min(ks), Pz, -al, Px, k * V ** (1 / 3), k * A ** .5), flush=True)
    json.dump(out, open(sys.argv[1], "w"))
