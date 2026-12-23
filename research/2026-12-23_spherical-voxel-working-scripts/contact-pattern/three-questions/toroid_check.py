"""Closed loops of flux on the srs net with its ten-rings: the loop round one contact.
Static combinatorics on the corpus's whole-number tables (build_srs_dec); nothing stepped in time.
Usage: toroid_check.py L   (block of side L)"""
import sys, json, itertools, os, collections
import numpy as np
from corpus_loader import build_srs_dec

L = int(sys.argv[1]) if len(sys.argv) > 1 else 3
dec = build_srs_dec(L=L)
V, E, F = dec.n_nodes, dec.n_edges, dec.n_faces
D2 = dec.D2.toarray()                      # contacts x rings
out = dict(L=L, spheres=V, contacts=E, rings=F)
# cells, as in cp_struct.py
eidx = {e: i for i, e in enumerate(dec.edges)}
esets = []
for ring in dec.faces:
    n = len(ring)
    esets.append(frozenset(eidx[(min(ring[i], ring[(i + 1) % n]), max(ring[i], ring[(i + 1) % n]))] for i in range(n)))
by_edge = collections.defaultdict(list)
for f, es in enumerate(esets):
    for e in es:
        by_edge[e].append(f)
key2ring = {es: f for f, es in enumerate(esets)}
cells = set()
for f in range(F):
    for g in set(g for e in esets[f] for g in by_edge[e] if g > f):
        h = key2ring.get(frozenset(esets[f] ^ esets[g]))
        if h is not None:
            cells.add(tuple(sorted((f, g, h))))
cells = sorted(cells); C = len(cells)
D3 = np.zeros((F, C))
for c, (f, g, h) in enumerate(cells):
    for sg, sh in itertools.product((1, -1), repeat=2):
        if np.abs(D2[:, f] + sg * D2[:, g] + sh * D2[:, h]).max() == 0:
            D3[f, c], D3[g, c], D3[h, c] = 1, sg, sh; break
out.update(cells=C, max_abs_D2D3=float(np.abs(D2 @ D3).max()))
cells_of_ring = [np.nonzero(D3[f])[0].tolist() for f in range(F)]
# 1. the rings through one contact: do they make one closed chain, cell to cell?
chain_ok = 0; chain_len = set(); shared_consecutive = set(); loops = set()
for e in range(E):
    rs = by_edge[e]
    nb = {f: [g for g in rs if g != f and set(cells_of_ring[f]) & set(cells_of_ring[g])] for f in rs}
    if all(len(v) == 2 for v in nb.values()):
        seen = [rs[0]]; cur = nb[rs[0]][0]
        while cur not in seen:
            seen.append(cur); nxt = [g for g in nb[cur] if g != seen[-2]]; cur = nxt[0]
        if len(seen) == len(rs):
            chain_ok += 1
            for a, b in zip(seen, seen[1:] + seen[:1]):
                shared_consecutive.add(len(esets[a] & esets[b]))
    chain_len.add(len(rs))
    loops.add(frozenset(c for f in rs for c in cells_of_ring[f]))
out["contacts_whose_rings_make_one_closed_chain"] = chain_ok
out["rings_in_the_chain_min_max"] = [min(chain_len), max(chain_len)]
out["contacts_shared_by_consecutive_rings_of_the_chain"] = sorted(shared_consecutive)
out["cells_on_the_loop_min_max"] = [min(map(len, loops)), max(map(len, loops))]
out["distinct_loops"] = len(loops)
# 2. one unit turn of one contact as a pattern of flux through rings: closed (no net flux out of any cell)
out["max_net_flux_out_of_a_cell_for_one_contact_turned"] = float(np.abs(D3.T @ D2.T).max())
out["rings_changed_by_one_contact_turned_min_max"] = [int(np.abs(D2).sum(axis=1).min()), int(np.abs(D2).sum(axis=1).max())]
out["energy_of_one_contact_turned_by_Phi_others_fixed_over_kappa_Phi2"] = float(0.5 * (D2[0] ** 2).sum())
# 3. shortest closed chain in the net of cells (cells joined through a ring)
adj = collections.defaultdict(set)
for f in range(F):
    a, b = cells_of_ring[f]; adj[a].add(b); adj[b].add(a)
def girth_from(s):
    dist = {s: 0}; par = {s: -1}; q = collections.deque([s]); best = 10 ** 9
    while q:
        u = q.popleft()
        for w in adj[u]:
            if w not in dist:
                dist[w] = dist[u] + 1; par[w] = u; q.append(w)
            elif par[u] != w:
                best = min(best, dist[u] + dist[w] + 1)
    return best
out["shortest_closed_chain_of_cells"] = min(girth_from(s) for s in range(C))
out["joins_per_cell_min_max"] = [min(len(v) for v in adj.values()), max(len(v) for v in adj.values())]
# 4. ring-to-ring overlaps: entries of rings x rings are +-(number of shared contacts); cell-mates
G = D2.T @ D2
off = G - np.diag(np.diag(G))
shared = np.zeros((F, F))
for f in range(F):
    for g in set(g for e in esets[f] for g in by_edge[e] if g != f):
        shared[f, g] = len(esets[f] & esets[g])
out["diagonal_of_rings_x_rings_min_max"] = [float(np.diag(G).min()), float(np.diag(G).max())]
out["max_abs_of_abs_overlap_minus_shared_count"] = float(np.abs(np.abs(off) - shared).max())
A5 = np.where(shared == 5, np.sign(off), 0.0)
out["max_abs_A5_minus_(2_minus_cells_table)"] = float(np.abs(A5 - (2 * np.eye(F) - D3 @ D3.T)).max())
# coupling in proportion to shared contacts: energy table D2 (1 + eps (G - 10)) D2^T = (1 - 10 eps) K + eps K^2
K = D2 @ D2.T; eps = 0.03
out["max_abs_of_shared_contact_coupling_minus_function_of_K"] = float(np.abs(D2 @ (np.eye(F) + eps * (G - 10 * np.eye(F))) @ D2.T - ((1 - 10 * eps) * K + eps * K @ K)).max())
# cell-mate coupling only rescales kappa: D2 (1 + eps A5) D2^T = (1 + 2 eps) K
out["max_abs_of_cell_mate_coupling_minus_(1+2eps)K"] = float(np.abs(D2 @ (np.eye(F) + eps * A5) @ D2.T - (1 + 2 * eps) * K).max())
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"toroid_L{L}.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
