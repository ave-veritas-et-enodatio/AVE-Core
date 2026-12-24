"""Bend as weight on a film whose bend varies: the surface of the plain formula sin x sin y sin z + sin x cos y cos z + cos x sin y cos z +
cos x cos y sin z = c, with directions and bend from the formula itself. Lowest rate at the middle against the surface's mean bend."""
import sys, json, itertools, numpy as np, scipy.linalg as la
from skimage.measure import marching_cubes
from scipy.optimize import brentq
PI = np.pi; A = PI * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0.]]); V = 2 * PI ** 3; Rv = .5 * (V / 2) ** (1 / 3); SG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
def F(x): s, c = np.sin(x), np.cos(x); return s[..., 0] * s[..., 1] * s[..., 2] + s[..., 0] * c[..., 1] * c[..., 2] + c[..., 0] * s[..., 1] * c[..., 2] + c[..., 0] * c[..., 1] * s[..., 2]
def deriv(x):
    s, c = np.sin(x), np.cos(x); g = np.empty_like(x); h = np.empty(x.shape + (3,))
    for i in range(3):
        j, k = (i + 1) % 3, (i + 2) % 3; g[:, i] = c[:, i] * s[:, j] * s[:, k] + c[:, i] * c[:, j] * c[:, k] - s[:, i] * s[:, j] * c[:, k] - s[:, i] * c[:, j] * s[:, k]; h[:, i, i] = -F(x)
        h[:, i, j] = h[:, j, i] = c[:, i] * c[:, j] * s[:, k] - c[:, i] * s[:, j] * c[:, k] - s[:, i] * c[:, j] * c[:, k] + s[:, i] * s[:, j] * s[:, k]
    return g, h
def film(share, n):
    u = (np.arange(120) + .5) / 120; q = np.stack(np.meshgrid(u, u, u, indexing="ij"), -1).reshape(-1, 3) @ A; f = np.sort(F(q)); c = float(f[int(round((1 - share) * len(f)))]); g = np.arange(n + 1) / n; q = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1)
    v, t, _, _ = marching_cubes(F(q @ A), c); v = v / n @ A
    for _ in range(4): gr, _h = deriv(v); v = v - ((F(v) - c) / (gr ** 2).sum(1))[:, None] * gr
    a, b, d = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]; ar = np.linalg.norm(np.cross(b - a, d - a), axis=1) / 2; ok = ar > 1e-12; m = ((a + b + d) / 3)[ok]; ar = ar[ok]
    m0 = m.copy()
    for _ in range(4): gr, _h = deriv(m); m = m - ((F(m) - c) / (gr ** 2).sum(1))[:, None] * gr
    gr, h = deriv(m); l = np.linalg.norm(gr, axis=1); N = -gr / l[:, None]; H = -(np.trace(h, axis1=1, axis2=2) - np.einsum("pi,pij,pj->p", gr, h, gr) / l ** 2) / l / 2      # outward from the side where the formula is large
    return m, N, ar, H
def level(share, n, cap):
    X, N, w, H = film(share, n); B = 2 * PI * np.linalg.inv(A).T; mm = 8; G = np.array(list(itertools.product(range(-mm, mm + 1), repeat=3))) @ B; G = G[np.linalg.norm(G, axis=1) * Rv < cap]; F_ = np.exp(1j * X @ G.T) * np.sqrt(w)[:, None]
    Nn = N[:, 0, None, None] * SG[0] + N[:, 1, None, None] * SG[1] + N[:, 2, None, None] * SG[2]
    cr = np.cross(N[:, None, :], G[None]); S = np.einsum("pgi,iab->pgab", cr, SG); I = np.eye(2)
    # the rate changes sign when a spin is turned by the surface's own direction, so it leads only between spin along that direction and spin against it
    th = np.arccos(np.clip(N[:, 2], -1, 1)) / 2; ph = np.arctan2(N[:, 1], N[:, 0]); up = np.stack([np.cos(th), np.sin(th) * np.exp(1j * ph)], 1); dn = np.stack([-np.sin(th) * np.exp(-1j * ph), np.cos(th) + 0j], 1)
    f = np.einsum("pa,pg->pga", up.conj(), F_).reshape(len(X), -1); g = np.einsum("pa,pgab,pg->pgb", dn.conj(), S + H[:, None, None, None] * I, F_, optimize=True).reshape(len(X), -1)
    e, u = la.eigh(f.conj().T @ f); k = e > 1e-9 * e[-1]; T = u[:, k] / np.sqrt(e[k]); g = g @ T; lev, y = la.eigh(g.conj().T @ g); lev = np.sqrt(np.clip(lev, 0, None)) * Rv; mean = float((w @ H) / w.sum()) * Rv
    return dict(share=share, grid=n, points=len(X), waves=len(G), area=float(w.sum() / V * Rv), mean_bend=mean, spread=[float(H.min() * Rv), float(H.max() * Rv)], rms=float(np.sqrt(w @ H ** 2 / w.sum()) * Rv), levels=lev[:4].tolist(), over_mean=float(lev[:2].mean() / mean) if share != .5 else None)
if __name__ == "__main__":
    out = [level(float(s), int(n), float(c)) for s, n, c in (x.split(",") for x in sys.argv[2:])]; json.dump(out, open(sys.argv[1], "w"), indent=1); [print({k: (np.round(v, 5).tolist() if not isinstance(v, int) and v is not None else v) for k, v in o.items()}) for o in out]
