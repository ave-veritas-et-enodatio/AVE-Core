"""Light on a film by the full reckoning: electric part on the surface, magnetic part everywhere, waves of open space laid on the film.
Two lowest rates over the wave number, in units where the sheet's store, the space's magnetic constant and the voxel radius are one."""
import sys, json, itertools, numpy as np, scipy.linalg as la
from bd_film import film, A, R
def work(kind, share, n, cap, soft, kr=.1):
    f = film(kind, share, n); X, N, w, a = f["X"] / R, f["N"], f["w"] / R ** 2, A / R; V = abs(np.linalg.det(a)); B = 2 * np.pi * np.linalg.inv(a).T; q = np.array(list(itertools.product(range(-12, 13), repeat=3))) @ B; ln = np.linalg.norm(q, axis=1); G = q[ln < cap]; big = q[ln < 3.6 * soft]; assert np.linalg.norm(np.array([12, 0, 0]) @ B) > 3.6 * soft; s = np.sqrt(w); P = np.eye(3)[None] - N[:, :, None] * N[:, None, :]; o = dict(kind=kind, share=share, points=len(X), waves=len(G), summed=len(big), cap=cap, soft=soft, dirs={})
    for name, d in dict(edge=(1, 0, 0), face=(1, 1, 0), long=(1, 1, 1)).items():
        k = kr * np.array(d) / np.linalg.norm(d); ph = np.exp(1j * X @ (G + k).T) * s[:, None]; F = np.concatenate([(P[:, :, j, None] * ph[:, None, :]) for j in range(3)], 2).reshape(3 * len(X), -1); S = np.einsum("pij,pg,gj->pig", P, ph, G + k).reshape(3 * len(X), -1)
        e, u = la.eigh(S.conj().T @ S); g = S @ (u[:, e > 1e-8 * e[-1]] / np.sqrt(e[e > 1e-8 * e[-1]])); F = F - g @ (g.conj().T @ F); e, u = la.eigh(F.conj().T @ F); j = e > 1e-7 * e[-1]; J = (F @ (u[:, j] / np.sqrt(e[j]))).reshape(len(X), 3, -1); M = np.eye(J.shape[2]) / (soft * np.sqrt(np.pi)) + 0j
        for z in np.array_split(big + k, max(1, len(big) // 500)): E = np.exp(-1j * z @ X.T) * s; h = np.stack([E @ J[:, i] for i in range(3)], 1); q2 = (z ** 2).sum(1); h = (h * np.sqrt(np.exp(-q2 / soft ** 2) / q2 / V)[:, None, None]).reshape(-1, J.shape[2]); M += h.conj().T @ h
        t = np.sort(1 / np.sqrt(np.clip(la.eigvalsh(M), 1e-14, None)))[:4]; o["dirs"][name] = dict(speeds=(t[:2] / kr).tolist(), third=float(t[2] / t[:2].mean()))
    return o
if __name__ == "__main__":
    out = []
    for q in sys.argv[2:]: k, s, n, c, f = q.split(","); o = work(k, float(s), int(n), float(c), float(f)); out.append(o); print(k, s, o["points"], o["waves"], o["summed"], {a: (np.round(v["speeds"], 4).tolist(), round(v["third"], 1)) for a, v in o["dirs"].items()}, flush=True)
    json.dump(out, open(sys.argv[1], "w"), indent=1)
