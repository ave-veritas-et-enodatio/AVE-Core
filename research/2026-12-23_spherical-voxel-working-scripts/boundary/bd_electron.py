"""The electron's wave on the films: levels at the middle, how pairs keep together or part away from it, top speed by direction.
Waves of open space laid on the film; the rate leads only from spin along the surface's direction to spin against it, so its singular values are the
levels, each standing for one above nought and one below."""
import sys, json, itertools, numpy as np, scipy.linalg as la
from bd_film import film, facts, A, R
SG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex); B = 2 * np.pi * np.linalg.inv(A).T; DIR = dict(edge=(1, 0, 0), edge2=(0, 1, 0), edge3=(0, 0, 1), face=(1, 1, 0), long=(1, 1, 1))
def work(kind, share, n, cap):
    f = film(kind, share, n); X, N, w, H = f["X"], f["N"], f["w"], f["H"]; G = np.array(list(itertools.product(range(-9, 10), repeat=3))) @ B; G = G[np.linalg.norm(G, axis=1) * R < cap]; F = np.exp(1j * X @ G.T) * np.sqrt(w)[:, None]
    th = np.arccos(np.clip(N[:, 2], -1, 1)) / 2; ph = np.arctan2(N[:, 1], N[:, 0]); up = np.stack([np.cos(th), np.sin(th) * np.exp(1j * ph)], 1); dn = np.stack([-np.sin(th) * np.exp(-1j * ph), np.cos(th) + 0j], 1); m = len(X)
    b = np.einsum("pa,pg->pga", up.conj(), F).reshape(m, -1); e, u = la.eigh(b.conj().T @ b); k = e > 1e-9 * e[-1]; T = u[:, k] / np.sqrt(e[k])
    eps = np.zeros((3, 3, 3)); eps[0, 1, 2] = eps[1, 2, 0] = eps[2, 0, 1] = 1; eps[0, 2, 1] = eps[2, 1, 0] = eps[1, 0, 2] = -1; W = np.einsum("pa,kab,kci,pc->pib", dn.conj(), SG, eps, N); hh = np.einsum("pa,pa,p->p", dn.conj(), dn, H)
    g = [np.einsum("pb,pg->pgb", W[:, i], F).reshape(m, -1) @ T for i in range(3)]; g0 = sum(np.einsum("pb,pg->pgb", W[:, i], F * G[:, i]).reshape(m, -1) for i in range(3)) + np.einsum("pb,p,pg->pgb", dn.conj(), H, F).reshape(m, -1); g0 = g0 @ T
    C0 = g0.conj().T @ g0; C1 = [(lambda z: z + z.conj().T)(g0.conj().T @ x) for x in g]; C2 = [[a.conj().T @ c for c in g] for a in g]
    def lev(k, j=6): k = np.asarray(k, float); return np.sqrt(np.clip(la.eigvalsh(C0 + sum(k[i] * C1[i] for i in range(3)) + sum(k[i] * k[j_] * C2[i][j_] for i in range(3) for j_ in range(3)), subset_by_index=[0, j - 1]), 0, None)) * R
    mid = lev((0, 0, 0)); r = facts(f); o = dict(kind=kind, share=share, grid=n, waves=len(G), points=m, mean_bend=float(r["mean_bend"]), rms=r["rms"], middle=mid.tolist(), dirs={})
    for name, d in DIR.items():
        d = np.array(d) / np.linalg.norm(d); a, c, z = lev(.05 * d / R, 2), lev(.1 * d / R, 2), lev(.3 * d / R, 2); s = lambda v, k: (np.mean(v ** 2) - np.mean(mid[:2] ** 2)) / k ** 2; o["dirs"][name] = dict(top=float(np.sqrt((4 * s(a, .05) - s(c, .1)) / 3)), at3=z.tolist(), apart=float(abs(z[1] - z[0]) / z.mean()))
    return o
if __name__ == "__main__":
    out = []
    for q in sys.argv[2:]:
        k, s, n, c = q.split(","); o = work(k, float(s), int(n), float(c)); out.append(o); print(k, s, "waves", o["waves"], "mean bend %.4f rms %.3f" % (o["mean_bend"], o["rms"]), "middle", np.round(o["middle"], 5), "| top", {a: round(v["top"], 4) for a, v in o["dirs"].items()}, "| apart", {a: float("%.1e" % v["apart"]) for a, v in o["dirs"].items()}, flush=True)
    json.dump(out, open(sys.argv[1], "w"), indent=1)
