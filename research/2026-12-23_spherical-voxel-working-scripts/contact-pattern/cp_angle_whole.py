"""Extra: do two rows of rings joining the same two cells differ by whole turns of single
contacts? Solve for contact numbers n with (contacts->rings) n = row_1 - row_2, then use the
two freedoms n has (zero marks on spheres; the three uniform patterns of a periodic block)
to look for a whole-number form."""
import json, collections
import numpy as np
import cp_angle as A          # reruns the block set-up (prints its own JSON first)
D2, D3, nb, dec = A.D2, A.D3, A.nb, A.dec
net = dec.net; V = dec.n_nodes; box = net.box
D1 = dec.D1.toarray()
emap = {e: i for i, e in enumerate(dec.edges)}
# spanning tree with image bookkeeping
img = {0: np.zeros(3)}; parent = {}; order = [0]; q = collections.deque([0])
def cross(u, v):
    dl = net.pos[v] - net.pos[u]
    return -np.round(dl / box)            # +1 when the step u->v wraps forward
while q:
    u = q.popleft()
    for v in net.neighbors[u]:
        if v in img: continue
        img[v] = img[u] + cross(u, v); parent[v] = u; order.append(v); q.append(v)
tree = set((min(v, p), max(v, p)) for v, p in parent.items())
res = []
for target_d in (2, 4, 6, 8, 10):
    dst = [c for c, dd in A.dist.items() if dd == target_d][0]
    p1 = A.path(0, dst); p2 = A.path(0, dst, banned={p1[1][0]})
    dm = A.row(p1) - A.row(p2)
    n, *_ = np.linalg.lstsq(D2.T, dm, rcond=None)
    resid = float(np.abs(D2.T @ n - dm).max())
    chi = {0: 0.0}
    for v in order[1:]:
        u = parent[v]; e = emap[(min(u, v), max(u, v))]
        chi[v] = chi[u] - n[e] if u < v else chi[u] + n[e]
    n2 = n + D1.T @ np.array([chi[i] for i in range(V)])
    # winding of the loop closed by each contact that is not in the tree
    W = np.zeros((len(dec.edges), 3))
    for (u, v), e in emap.items():
        if (u, v) in tree: continue
        W[e] = img[u] + cross(u, v) - img[v]
    frac = n2 - np.round(n2)
    c, *_ = np.linalg.lstsq(W, frac, rcond=None)
    n3 = n2 - W @ c
    res.append({"cells_apart": target_d, "rings_in_rows": [len(p1), len(p2)], "residual_of_the_solve": resid,
                "uniform_part_c": [float(x) for x in c],
                "max_distance_from_whole_numbers": float(np.abs(n3 - np.round(n3)).max()),
                "contacts_turned": int((np.abs(np.round(n3)) > 0).sum())})
print(json.dumps({"whole_turn_check": res}))
