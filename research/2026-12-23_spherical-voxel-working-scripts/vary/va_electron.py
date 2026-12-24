"""The electron's levels on a film whose bend varies along one axis. Waves of open space laid on the film, summed a slab of points at a time; the rate
leads only from spin along the surface's direction to spin against it, so its singular values are the levels, each for one above nought and one below."""
import sys, json, itertools, numpy as np, scipy.linalg as la
from va_film import film, R
SG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex); EPS = np.zeros((3, 3, 3)); EPS[0, 1, 2] = EPS[1, 2, 0] = EPS[2, 0, 1] = 1; EPS[0, 2, 1] = EPS[2, 1, 0] = EPS[1, 0, 2] = -1
def work(c0, c1, n, per, cap):
    f = film(c0, c1, n, per); B = 2 * np.pi * np.linalg.inv(f["A"]).T; m = [int(cap / R / np.linalg.norm(b)) + 2 for b in B]; G = np.array(list(itertools.product(*[range(-i, i + 1) for i in m]))) @ B; G = G[np.linalg.norm(G, axis=1) * R < cap]; n_ = 2 * len(G); S = np.zeros((n_, n_), complex); C0, C1, C2 = S.copy(), S.copy(), S.copy(); d = np.array([1.0, 0, 0])
    for q in np.array_split(np.arange(len(f["w"])), max(1, len(f["w"]) // 1500)):
        X, N, w, H = (f[k][q] for k in "XNwH"); p = len(q); F = np.exp(1j * X @ G.T) * np.sqrt(w)[:, None]; th = np.arccos(np.clip(N[:, 2], -1, 1)) / 2; ph = np.arctan2(N[:, 1], N[:, 0]); up = np.stack([np.cos(th), np.sin(th) * np.exp(1j * ph)], 1); dn = np.stack([-np.sin(th) * np.exp(-1j * ph), np.cos(th) + 0j], 1)
        b = (up.conj()[:, None, :] * F[:, :, None]).reshape(p, -1); W = np.einsum("pa,kab,kci,pc->pib", dn.conj(), SG, EPS, N); g0 = sum(W[:, i][:, None, :] * (F * G[:, i])[:, :, None] for i in range(3)) + dn.conj()[:, None, :] * (F * H[:, None])[:, :, None]; g0 = g0.reshape(p, -1); g1 = (np.einsum("pib,i->pb", W, d)[:, None, :] * F[:, :, None]).reshape(p, -1)
        S += b.conj().T @ b; C0 += g0.conj().T @ g0; x = g0.conj().T @ g1; C1 += x + x.conj().T; C2 += g1.conj().T @ g1
    e, u = la.eigh(S); k = e > 1e-9 * e[-1]; T = u[:, k] / np.sqrt(e[k]); C0, C1, C2 = (T.conj().T @ c @ T for c in (C0, C1, C2)); lev = lambda x: (np.sqrt(np.clip(la.eigvalsh(C0 + x / R * C1 + (x / R) ** 2 * C2, subset_by_index=[0, 5]), 0, None)) * R).tolist()
    return dict(c0=c0, c1=c1, edges=n, points=len(f["w"]), waves=len(G), cap=cap, mean=float(f["w"] @ f["H"] / f["w"].sum() * R), middle=lev(0), along={str(x): lev(x) for x in (.05, .1, .2)})
if __name__ == "__main__":
    out = []
    for q in sys.argv[2:]:
        c0, c1, n, per, cap = q.split(","); o = work(float(c0), float(c1), int(n), int(per), float(cap)); out.append(o); print(q, o["points"], o["waves"], "mean %.4f" % o["mean"], "middle", np.round(o["middle"], 4), "along .1", np.round(o["along"]["0.1"][:4], 4), flush=True); json.dump(out, open(sys.argv[1], "w"), indent=1)
