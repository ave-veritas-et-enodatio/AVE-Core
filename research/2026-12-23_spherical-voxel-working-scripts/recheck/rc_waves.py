"""The electron's wave and light on the exact four-port film, by waves of open space laid on it (no covering, no links).
electron: levels at the middle, slopes, slowing by direction, least level elsewhere. light: free waves with the electric part on the
film and the magnetic part everywhere. Levels in surface speed over voxel radius, wave numbers in one over voxel radius."""
import sys, json, itertools, numpy as np, scipy.linalg as la
from scipy.optimize import minimize
from rc_surface import film
SG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex); DIR = dict(edge=(1, 0, 0), face=(1, 1, 0), long=(1, 1, 1))
def lattice(A, cap): B = 2 * np.pi * np.linalg.inv(A).T; m = int(cap / (np.pi / np.linalg.norm(A, axis=1).max())) + 2; q = np.array(list(itertools.product(range(-m, m + 1), repeat=3))) @ B; return q[np.linalg.norm(q, axis=1) < cap], B
def axes(A):      # the cube's edges in this frame: sums of two repeats that stand square to each other
    c = [np.array(t) @ A for t in itertools.product(range(-2, 3), repeat=3)]; c = [t for t in c if abs(np.linalg.norm(t) - 4) < 1e-6]; E = [c[0]]
    for t in c[1:]:
        if all(abs(t @ e) < 1e-6 for e in E): E.append(t)
    assert len(E) == 3; return np.array(E) / 4
def electron(n, cap):
    """Spin along the surface's own direction is kept apart from spin against it; the rate only leads from one to the other, so the
    squared rate on the first kind gives every level, and each stands for one above nought and one below."""
    X, N, w, A, _ = film(n); G, B = lattice(A, cap); C = axes(A); s = np.sqrt(w); F = np.exp(1j * X @ G.T) * s[:, None]; th = np.arccos(np.clip(N[:, 2], -1, 1)) / 2; ph = np.arctan2(N[:, 1], N[:, 0]); up = np.stack([np.cos(th), np.sin(th) * np.exp(1j * ph)], 1); dn = np.stack([-np.sin(th) * np.exp(-1j * ph), np.cos(th) + 0j], 1)
    f = np.einsum("pa,pg->pga", up.conj(), F).reshape(len(X), -1); e, u = la.eigh(f.conj().T @ f); keep = e > 1e-10 * e[-1]; T = u[:, keep] / np.sqrt(e[keep]); eps = np.zeros((3, 3, 3)); eps[0, 1, 2] = eps[1, 2, 0] = eps[2, 0, 1] = 1; eps[0, 2, 1] = eps[2, 1, 0] = eps[1, 0, 2] = -1
    W = np.einsum("pa,kab,kci,pc->pib", dn.conj(), SG, eps, N); g = [np.einsum("pb,pg->pgb", W[:, i], F).reshape(len(X), -1) for i in range(3)]; g0 = sum(np.einsum("pb,pg->pgb", W[:, i], F * G[:, i]).reshape(len(X), -1) for i in range(3)) @ T; g = [x @ T for x in g]
    C0 = g0.conj().T @ g0; C1 = [(lambda m: m + m.conj().T)(g0.conj().T @ x) for x in g]; C2 = [[a.conj().T @ b for b in g] for a in g]
    def lev(k, m=6): k = np.asarray(k, float); return np.sqrt(np.clip(la.eigvalsh(C0 + sum(k[i] * C1[i] for i in range(3)) + sum(k[i] * k[j] * C2[i][j] for i in range(3) for j in range(3)), subset_by_index=[0, m - 1]), 0, None))
    out = dict(points=len(X), waves=len(G), kept=T.shape[1], middle=lev(np.zeros(3), 8).tolist(), dirs={})
    for name, d in DIR.items():
        d = np.array(d) @ C; d = d / np.linalg.norm(d); v = []
        for kr in (.05, .1, .2, .3, .4): l = lev(kr * d, 2); v.append((kr, float(l.mean() / kr), float(l[1] - l[0])))
        q = np.array([x[0] ** 2 for x in v]); f_ = np.polyfit(q[1:], [x[1] for x in v][1:], 2); out["dirs"][name] = dict(speeds=v, top=float(f_[2]), lost=float(-f_[1] / f_[2]))
    near = np.array(list(itertools.product((-1, 0, 1), repeat=3))) @ B; away = lambda k: np.linalg.norm(k - near, axis=1).min(); low = lambda k: float(lev(k, 1)[0]); m = 6; pts = [np.array(t) / m @ B for t in itertools.product(range(m), repeat=3)]; pts = [p for p in pts if away(p) > .4]; val = sorted((low(p), i) for i, p in enumerate(pts)); best = []
    for _, i in val[:2]:
        z = minimize(lambda k: low(k) + 50 * max(0, .4 - away(k)), pts[i], method="Nelder-Mead", options=dict(maxiter=60, xatol=1e-3, fatol=1e-5)); best.append((low(z.x), float(away(z.x))))
    ring = np.random.default_rng(3).normal(size=(60, 3)); ring = .4 * ring / np.linalg.norm(ring, axis=1)[:, None]; out.update(places=len(pts), least_on_places=val[0][0], after_search=best, least_on_ring=min(low(k) for k in ring)); return out
def light(n, cap, soft):
    X, N, w, A, _ = film(n); V = abs(np.linalg.det(A)); G, B = lattice(A, cap); C = axes(A); area = w.sum(); s = np.sqrt(w); P = np.eye(3)[None] - N[:, :, None] * N[:, None, :]; big, _ = lattice(A, 3.6 * soft); out = dict(points=len(X), waves=len(G), summed=len(big), dirs={}); form = np.sqrt(1.5 * V / area)
    for name, d in DIR.items():
        d = np.array(d) @ C; d = d / np.linalg.norm(d); rows = []
        for kr in ((.1, .2, .3, .4) if soft < 9.5 else (.1, .4)):
            k = kr * d; ph = np.exp(1j * X @ (G + k).T) * s[:, None]; F = np.concatenate([(P[:, :, j, None] * ph[:, None, :]) for j in range(3)], 2).reshape(3 * len(X), -1); S = np.einsum("pij,pg,gj->pig", P, ph, G + k).reshape(3 * len(X), -1)
            e, u = la.eigh(S.conj().T @ S); g = S @ (u[:, e > 1e-8 * e[-1]] / np.sqrt(e[e > 1e-8 * e[-1]])); F = F - g @ (g.conj().T @ F); e, u = la.eigh(F.conj().T @ F); j = e > 1e-7 * e[-1]; J = F @ (u[:, j] / np.sqrt(e[j])); J = J.reshape(len(X), 3, -1); M = np.eye(J.shape[2]) / (soft * np.sqrt(np.pi)) + 0j
            for z in np.array_split(big + k, max(1, len(big) // 500)): f = np.exp(-1j * z @ X.T) * s; h = np.einsum("gp,pia->gia", f, J, optimize=True); q2 = (z ** 2).sum(1); h = (h * np.sqrt(np.exp(-q2 / soft ** 2) / q2 / V)[:, None, None]).reshape(-1, J.shape[2]); M += h.conj().T @ h
            t = np.sort(1 / np.sqrt(np.clip(la.eigvalsh(M), 1e-14, None)))[:4]; rows.append((kr, (t[:2] / kr / form).tolist(), float(t[2] / t[:2].mean()), J.shape[2]))
        out["dirs"][name] = rows
    out["formula"] = float(form); return out
if __name__ == "__main__":
    r = electron(int(sys.argv[2]), float(sys.argv[3])) if sys.argv[1] == "electron" else light(int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])); json.dump(r, open("_".join(sys.argv[1:]) + ".json", "w"), indent=1); print(json.dumps(r))
