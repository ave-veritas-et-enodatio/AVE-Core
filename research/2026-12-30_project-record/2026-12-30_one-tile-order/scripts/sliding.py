"""Sliding: an order that never repeats has extra freedoms besides being shifted, its parts can hop so that one set of layers
slides along another. How much does an even slide skew light's pace? Boxes with a different fraction along each axis hold a
known, even slide. Links = edges of the two-brick order, all with the same capacitor (no wall rule, nothing trimmed)."""
import sys, json, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from ico import approximant, REAL, t
def tensor(ps, seed=0):
    X, w, box, S = approximant(ps, seed=seed); n = len(X); tail, head, vec = [], [], []
    from scipy.spatial import cKDTree
    T = cKDTree(np.mod(X + 1e-9, box), boxsize=box)
    for e in REAL:
        d, j = T.query(np.mod(X + e + 1e-9, box), distance_upper_bound=1e-5); ok = np.isfinite(d); tail.append(np.nonzero(ok)[0]); head.append(j[ok]); vec.append(np.repeat(e[None], ok.sum(), 0))
    tail, head, vec = np.concatenate(tail), np.concatenate(head), np.concatenate(vec); m = len(tail); D = sp.csr_matrix((np.r_[-np.ones(m), np.ones(m)], (np.r_[np.arange(m)] * 1 if False else np.r_[np.arange(m), np.arange(m)], np.r_[tail, head])), shape=(m, n))
    G = (D.T @ D + sp.csr_matrix(([1e-9], ([0], [0])), shape=(n, n))).tocsc(); lu = sl.splu(G); q = D.T @ vec; q = q - q.mean(0); x = np.column_stack([lu.solve(q[:, i]) for i in range(3)])
    eps = (vec.T @ vec - q.T @ x) / box.prod(); return eps, n, m
def slide(p, q): return (t * q - p) / (q + p * t)
if __name__ == '__main__':
    out = []
    for ps in (((2, 1),) * 3, ((3, 2),) * 3, ((3, 2), (3, 2), (5, 3)), ((2, 1), (3, 2), (3, 2)), ((3, 2), (5, 3), (5, 3)), ((2, 1), (3, 2), (5, 3)), ((5, 3), (5, 3), (8, 5))):
        e, n, m = tensor(ps); d = np.diag(e); s = np.array([slide(*p) for p in ps]); mean = d.mean(); A = d / mean - 1; B = s - s.mean()
        # the skew may answer to the slide along the same axis and along the next one: two numbers
        M = np.concatenate([np.column_stack([B, np.roll(B, -1)])]); k = np.linalg.lstsq(M, A, rcond=None)[0] if np.abs(B).max() > 1e-9 else [np.nan, np.nan]
        r = dict(ps=str(ps), parts=n, links_per_part=round(2 * m / n, 3), slide=[round(float(x), 5) for x in s], skew=[round(float(x), 6) for x in A], off=float(np.abs(e - np.diag(d)).max() / mean), answer=[round(float(x), 4) for x in k]); out.append(r); print(r, flush=True)
    json.dump(out, open('/tmp/work/out/sliding.json', 'w'), indent=1)
