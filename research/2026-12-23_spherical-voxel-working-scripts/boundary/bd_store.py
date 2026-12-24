"""Light's average store on a film: a steady even field, settled along the surface so that its energy is least (straight-sided triangles). Three numbers,
one for each main direction, in units of the sheet's store times surface over space; and the two speeds that follow for each direction."""
import sys, json, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from skimage.measure import marching_cubes
from bd_film import value, slope, terms, cut, A, V, R
def store(kind, share, n):
    t = terms(kind); c = cut(t, share); g = np.arange(n + 1) / n; q = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1); v, tr, _, _ = marching_cubes(value(t, q @ A), c); key = np.floor((v / n + 3.7e-6) % 1 * 1e5).astype(int); _, first, idx = np.unique(key, axis=0, return_index=True, return_inverse=True); idx = idx.ravel(); v = v / n @ A
    for _ in range(5): s = slope(t, v); v = v - ((value(t, v) - c) / (s ** 2).sum(1))[:, None] * s
    a, b, d = v[tr[:, 0]], v[tr[:, 1]], v[tr[:, 2]]; nv = np.cross(b - a, d - a); ar = np.linalg.norm(nv, axis=1) / 2; ok = ar > 1e-9; tr, a, b, d, nv, ar = tr[ok], a[ok], b[ok], d[ok], nv[ok], ar[ok]; u = nv / (2 * ar)[:, None]
    gr = np.stack([np.cross(u, d - b), np.cross(u, a - d), np.cross(u, b - a)], 1) / (2 * ar)[:, None, None]; T = idx[tr]; m = idx.max() + 1; I = np.repeat(T, 3, axis=1).ravel(); J = np.tile(T, (1, 3)).ravel(); K = (np.einsum("tai,tbi->tab", gr, gr) * ar[:, None, None]).ravel(); L = sp.csr_matrix((K, (I, J)), shape=(m, m)); F = np.zeros((m, 3)); np.add.at(F, T.ravel(), (gr * ar[:, None, None]).reshape(-1, 3))
    comp = sp.csgraph.connected_components(L)[0]; lu = sl.splu((L + 1e-9 * L.diagonal().mean() * sp.eye(m)).tocsc()); P = np.stack([lu.solve(-F[:, i]) for i in range(3)], 1); E = np.eye(3)[None] - u[:, :, None] * u[:, None, :] + np.einsum("tai,taj->tij", gr, P[T]); M = np.einsum("t,tik,tij->kj", ar, E, E) / V * R
    edges = len(np.unique(np.sort(np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]), axis=1), axis=0)); area = ar.sum() / V * R
    return dict(kind=kind, share=share, grid=n, corners=int(m), euler=int(m - edges + len(T)), pieces=int(comp), area=float(area), store=M.tolist(), main=np.linalg.eigvalsh(M).tolist(), even=2 / 3 * float(area))
def speeds(M, d):         # both speeds, in light's own units with the sheet's store and the space's magnetic constant at one
    d = np.array(d, float) / np.linalg.norm(d); p = np.eye(3) - np.outer(d, d); Mi = np.linalg.inv(np.array(M)); e = np.linalg.eigvalsh(p @ Mi @ p); return np.sqrt(e[1:]).tolist()
if __name__ == "__main__":
    out = []
    for q in sys.argv[2:]:
        k, s, n = q.split(","); o = store(k, float(s), int(n)); o["speeds"] = {a: speeds(o["store"], d) for a, d in dict(edge=(1, 0, 0), edge2=(0, 1, 0), edge3=(0, 0, 1), face=(1, 1, 0), long=(1, 1, 1)).items()} if o["main"][0] > 1e-3 else None; out.append(o); print(k, s, n, "euler", o["euler"], "pieces", o["pieces"], "area %.4f" % o["area"], "main", np.round(o["main"], 5), "even %.4f" % o["even"], "speeds", {a: np.round(v, 4).tolist() for a, v in (o["speeds"] or {}).items()}, flush=True)
    json.dump(out, open(sys.argv[1], "w"), indent=1)
