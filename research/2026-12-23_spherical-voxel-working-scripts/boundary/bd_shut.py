"""How easily light's magnetic part threads space when one side is shut to it: a steady even pull across the repeat, flux only on the open side.
Cells of a fine grid, faces weighted by the open part of the face; the share of the flux an open space would carry."""
import sys, json, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from bd_film import value, terms, cut
def carry(kind, share, side, n):
    t = terms(kind); c = cut(t, share); L = 2 * np.pi; h = L / n; u = np.arange(n) * h; sg = 1 if side == "gaps" else -1; sub = (np.arange(6) + .5) / 6 - .5
    G = lambda x, y, z: sg * (c - value(t, np.stack(np.broadcast_arrays(x, y, z), -1)))                       # above nought on the open side
    def face(ax):
        o = np.zeros((n, n, n)); X = np.meshgrid(u, u, u, indexing="ij")
        for a in sub:
            for b in sub: Y = [X[i].copy() for i in range(3)]; Y[ax] += h / 2; i, j = [q for q in range(3) if q != ax]; Y[i] += a * h; Y[j] += b * h; o += G(*Y) > 0
        return o / 36
    W = [face(a) for a in range(3)]; N = n ** 3; id_ = np.arange(N).reshape(n, n, n); I, J, K = [], [], []; f = np.zeros(N)
    for a in range(3): p, q = id_.ravel(), np.roll(id_, -1, a).ravel(); k = W[a].ravel(); I += [p, q, p, q]; J += [p, q, q, p]; K += [k, k, -k, -k]
    M = sp.csr_matrix((np.concatenate(K), (np.concatenate(I), np.concatenate(J))), shape=(N, N)); out = []
    live = np.asarray(M.diagonal()) > 1e-12; M = M[live][:, live]; pre = sp.diags(1 / M.diagonal())
    k = W[0]; f = (k - np.roll(k, 1, 0)).ravel()[live]; x, info = sl.cg(M, f, rtol=1e-7, maxiter=4000, M=pre); y = np.zeros(N); y[live] = x; y = y.reshape(n, n, n); d = 1 + (np.roll(y, -1, 0) - y); open_ = float((G(*np.meshgrid(u, u, u, indexing="ij")) > 0).mean()); return dict(kind=kind, share=share, open=side, grid=n, open_share=open_, carried=float((k * d).mean()), done=int(info))
if __name__ == "__main__":
    out = []
    for q in sys.argv[2:]: k, s, side, n = q.split(","); o = carry(k, float(s), side, int(n)); out.append(o); print(o, "bound %.4f" % (2 * o["open_share"] / (3 - o["open_share"])), flush=True)
    json.dump(out, open(sys.argv[1], "w"), indent=1)
