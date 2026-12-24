"""The four-port soap film in closed form (Weierstrass's integral for Schwarz's D surface). One triangle of the ball of directions is
integrated and the rest is made by the film's own mirrors and half-turns. Shares no code with the film folder.
Gives points, directions, area weights and the repeat; all lengths in voxel radii."""
import numpy as np, itertools
WB = (7 - 4 * np.sqrt(3)) ** 0.25; ROOTS = [r * 1j ** k for r in (WB, 1 / WB) for k in range(4)]; WE = np.tan(np.pi / 8) * np.exp(1j * np.pi / 4)
def R(w): p = 1.0 + 0 * w; [p := p / np.sqrt(1 - w / z) for z in ROOTS]; return p
def arc():
    A, B, C = WB, WE, None        # circle through the two corners and the far partner of the first: the great circle
    C = -1 / np.conj(A); M = np.array([[2 * (B - A).real, 2 * (B - A).imag], [2 * (C - A).real, 2 * (C - A).imag]]); c = np.linalg.solve(M, [abs(B) ** 2 - abs(A) ** 2, abs(C) ** 2 - abs(A) ** 2]); c = c[0] + 1j * c[1]; r = abs(A - c); a0 = np.angle(A - c); da = np.angle((B - c) / (A - c)); return c, r, a0, da
CC, RR, A0, DA = arc()
def omega(t, u): al = CC + RR * np.exp(1j * (A0 + t * DA)); w = WB + t * (u * WE - WB) + u * (al - WB - t * (WE - WB)); dt = u * WE - WB + u * (1j * DA * (al - CC) - (WE - WB)); du = t * WE + al - WB - t * (WE - WB); return w, dt, du
def patch(n):
    x, g = np.polynomial.legendre.leggauss(n); x, g = (x + 1) / 2, g / 2; y, h = np.polynomial.legendre.leggauss(24); y, h = (y + 1) / 2, h / 2; T, Uu = np.meshgrid(x, x, indexing="ij"); G = np.outer(g, g); T, Uu, G = T.ravel(), Uu.ravel(), G.ravel()
    w, dt, du = omega(T ** 2, Uu); jac = abs((np.conj(dt) * du).imag) * 2 * T; dA = G * jac * (abs(R(w)) * (1 + abs(w) ** 2)) ** 2
    def place(T, Uu): s = T[:, None] * y[None]; v, d, _ = omega(s ** 2, Uu[:, None]); f = R(v) * d * 2 * s * T[:, None] * h[None]; return np.stack([((1 - v ** 2) * f).sum(1).real, (1j * (1 + v ** 2) * f).sum(1).real, (2 * v * f).sum(1).real], 1)
    X = place(T, Uu); N = np.stack([2 * w.real, 2 * w.imag, abs(w) ** 2 - 1], 1) / (1 + abs(w) ** 2)[:, None]; e = lambda t, u: place(np.array([t]), np.array([u]))[0] if t > 0 else np.zeros(3); return X, N, dA, e
def film(n):
    X, N, dA, e = patch(n); b, o, m = e(0., 0.), e(1., 0.), e(1., 1.); ops = []
    for P in ([e(t, 0.) for t in (.0, .3, .6, 1.)], [e(1., u) for u in (0., .3, .6, 1.)], [e(t, 1.) for t in (0., .3, .6, 1.)]):
        P = np.array(P); c = P - P.mean(0); s, v = np.linalg.svd(c)[1:]
        if s[1] < 1e-10: d = v[0]; O = 2 * np.outer(d, d) - np.eye(3); ops.append((O, P[0] - O @ P[0], -1))         # straight edge: half-turn, sides trade
        else: assert s[2] < 1e-10, s; d = v[2]; O = np.eye(3) - 2 * np.outer(d, d); ops.append((O, P[0] - O @ P[0], 1))           # flat edge: mirror
    seen = [(np.eye(3), np.zeros(3), 1)]; front = list(seen)          # all products near the start; pure shifts among them give the repeat
    keyf = lambda O, t: tuple(np.round(np.r_[O.ravel(), t], 5) + 0.); keys = {keyf(*seen[0][:2])}
    for _ in range(14):
        new = []
        for O, t, s in front:
            for Q, q, z in ops:
                a = (Q @ O, Q @ t + q, s * z); k = keyf(*a[:2])
                if k not in keys and np.linalg.norm(a[1]) < 14: keys.add(k); new.append(a)
        seen += new; front = new
        if len(seen) > 20000: break
    sh = [t for O, t, s in seen if s == 1 and np.allclose(O, np.eye(3)) and np.linalg.norm(t) > 1e-6]; sh.sort(key=np.linalg.norm); B = []
    for t in sh:
        if np.linalg.matrix_rank(np.array(B + [t]), tol=1e-6) > len(B): B.append(t)
        if len(B) == 3: break
    A = np.array(B); inv = np.linalg.inv(A); c = X.mean(0); have, keep = [], []
    for O, t, s in seen:
        p = (O @ c + t) @ inv; p = p - np.floor(p + 1e-9)
        if all(np.abs((p - q) - np.round(p - q)).max() > 1e-6 for q in have): have.append(p); keep.append((O, t, s))
    P = np.concatenate([X @ O.T + t for O, t, s in keep]); M = np.concatenate([s * N @ O.T for O, t, s in keep]); w = np.tile(dA, len(keep)); V = abs(np.linalg.det(A)); r = .5 * (V / 2) ** (1 / 3); return P / r, M, w / r ** 2, A / r, len(keep)
if __name__ == "__main__":
    for n in (6, 8, 10):
        P, M, w, A, k = film(n); V = abs(np.linalg.det(A)); print(n, "pieces", k, "points", len(P), "area times radius over space", w.sum() / V, "mean direction", abs(w @ M).max(), "square of a direction", np.round((M * w[:, None]).T @ M / w.sum(), 8).tolist(), "repeat", np.round(np.linalg.norm(A, axis=1), 5), np.round(A @ A.T / (A[0] @ A[0]), 4).tolist())
