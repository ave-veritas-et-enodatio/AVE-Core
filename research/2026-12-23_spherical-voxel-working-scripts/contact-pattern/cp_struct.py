"""Structure of the srs net with its ten-rings: counts, cells, net of cells.
Uses the corpus's whole-number operators (build_srs_dec). Static combinatorics and
linear algebra only; no time step."""
import sys, itertools, json
import numpy as np
from corpus_loader import build_srs_dec

def unwrap(net, ring):
    """positions of a ring's spheres, walked along contacts with nearest images"""
    box = net.box
    p = [net.pos[ring[0]].copy()]
    for a, b in zip(ring[:-1], ring[1:]):
        dlt = net.pos[b] - net.pos[a]
        dlt -= box * np.round(dlt / box)
        p.append(p[-1] + dlt)
    return np.array(p)

def main(L):
    dec = build_srs_dec(L=L)
    net = dec.net
    V, E, F = dec.n_nodes, dec.n_edges, dec.n_faces
    D1 = dec.D1.toarray(); D2 = dec.D2.toarray()
    out = {"L": L, "V": V, "E": E, "F": F}
    out["max_abs_D1D2"] = float(np.abs(D1 @ D2).max())
    r1 = int(np.linalg.matrix_rank(D1)); r2 = int(np.linalg.matrix_rank(D2))
    out.update(rank_D1=r1, rank_D2=r2, b1=E - r1 - r2, b2=F - r2)
    # nearest-neighbour distance
    box = net.box
    u = 0; v = net.neighbors[0][0]
    dl = net.pos[v] - net.pos[u]; dl -= box * np.round(dl / box)
    out["contact_length"] = float(np.linalg.norm(dl))
    # K1: rings per contact; distance sets of rings
    rings_per_edge = np.abs(D2).sum(axis=1)
    out["rings_per_contact_min_max"] = [int(rings_per_edge.min()), int(rings_per_edge.max())]
    sig = []
    for ring in dec.faces:
        p = unwrap(net, list(ring))
        dd = np.sort(np.linalg.norm(p[:, None, :] - p[None, :, :], axis=2)[np.triu_indices(10, 1)])
        sig.append(dd)
    sig = np.array(sig)
    out["ring_distance_sets_max_spread"] = float(np.abs(sig - sig[0]).max())
    # closing check: the walk round each ring returns to its start
    close = 0.0
    for ring in dec.faces:
        p = unwrap(net, list(ring) + [ring[0]])
        close = max(close, float(np.linalg.norm(p[-1] - p[0])))
    out["ring_closure_max"] = close
    # K2: cells. Edge sets of rings
    eidx = {e: i for i, e in enumerate(dec.edges)}
    esets = []
    for ring in dec.faces:
        n = len(ring)
        esets.append(frozenset(eidx[(min(ring[i], ring[(i + 1) % n]), max(ring[i], ring[(i + 1) % n]))] for i in range(n)))
    by_edge = {}
    for f, es in enumerate(esets):
        for e in es:
            by_edge.setdefault(e, []).append(f)
    key2ring = {es: f for f, es in enumerate(esets)}
    shared_hist = {}
    cells = set()
    pairs_cancel = 0
    for f in range(F):
        nb = set(g for e in esets[f] for g in by_edge[e] if g > f)
        for g in nb:
            sh = len(esets[f] & esets[g])
            shared_hist[sh] = shared_hist.get(sh, 0) + 1
            sym = esets[f] ^ esets[g]
            if len(sym) == 0:
                pairs_cancel += 1
            h = key2ring.get(frozenset(sym))
            if h is not None:
                cells.add(tuple(sorted((f, g, h))))
    cells = sorted(cells)
    out["pairs_of_distinct_rings_that_cancel"] = pairs_cancel
    out["shared_contacts_between_ring_pairs_hist"] = {str(k): v for k, v in sorted(shared_hist.items())}
    out["cells_found"] = len(cells)
    # signed check and D3
    D3 = np.zeros((F, len(cells)))
    bad = 0
    for c, (f, g, h) in enumerate(cells):
        ok = False
        for sg, sh_ in itertools.product((1, -1), repeat=2):
            if np.abs(D2[:, f] + sg * D2[:, g] + sh_ * D2[:, h]).max() == 0:
                D3[f, c], D3[g, c], D3[h, c] = 1, sg, sh_; ok = True; break
        bad += (not ok)
    out["cells_failing_signed_check"] = bad
    out["max_abs_D2D3"] = float(np.abs(D2 @ D3).max())
    cells_per_ring = np.abs(D3).sum(axis=1)
    out["cells_per_ring_min_max"] = [int(cells_per_ring.min()), int(cells_per_ring.max())]
    r3 = int(np.linalg.matrix_rank(D3))
    out["rank_D3"] = r3
    out["b2_with_cells"] = F - r2 - r3          # closed sheets left over once cells are filled in
    out["b3"] = len(cells) - r3
    out["euler_V-E+F-C"] = V - E + F - len(cells)
    # spheres of a cell
    cell_nodes = []
    for (f, g, h) in cells:
        cell_nodes.append(sorted(set(dec.faces[f]) | set(dec.faces[g]) | set(dec.faces[h])))
    out["spheres_per_cell_min_max"] = [min(map(len, cell_nodes)), max(map(len, cell_nodes))]
    # K3: net of cells
    nbrs = [[] for _ in cells]
    for f in range(F):
        cs = np.nonzero(D3[f])[0]
        if len(cs) == 2:
            nbrs[cs[0]].append(cs[1]); nbrs[cs[1]].append(cs[0])
    deg = [len(set(n)) for n in nbrs]
    out["cell_net_degree_min_max"] = [min(deg), max(deg)]
    # centres of cells: unwrap the cell's spheres from its first ring
    centres = []
    for c, (f, g, h) in enumerate(cells):
        pts = {}
        ring = list(dec.faces[f]); p = unwrap(net, ring)
        for n_, q in zip(ring, p): pts[n_] = q
        for other in (g, h):
            ring = list(dec.faces[other])
            # start from a sphere already placed
            i0 = next(i for i, n_ in enumerate(ring) if n_ in pts)
            ring = ring[i0:] + ring[:i0]
            p = unwrap(net, ring); p += pts[ring[0]] - p[0]
            for n_, q in zip(ring, p):
                if n_ in pts: assert np.linalg.norm(pts[n_] - q) < 1e-9
                pts[n_] = q
        centres.append(np.mean(list(pts.values()), axis=0))
    centres = np.array(centres)
    # distance from each cell centre to the nearest sphere centre, and to neighbours
    def mi(dv):
        return dv - box * np.round(dv / box)
    dmin = [np.linalg.norm(mi(net.pos - c), axis=1).min() for c in centres]
    out["cell_centre_to_nearest_sphere_min_max"] = [float(min(dmin)), float(max(dmin))]
    dn = [np.linalg.norm(mi(centres[j] - centres[i])) for i in range(len(cells)) for j in set(nbrs[i])]
    out["cell_centre_to_neighbour_cell_min_max"] = [float(min(dn)), float(max(dn))]
    # is the set of cell centres the image of the sphere centres under a point inversion,
    # with joined cells mapping to touching spheres?
    def key(p):
        q = np.mod(p, box); q = np.where(np.abs(q - box) < 1e-6, 0.0, q)
        return tuple(np.round(q, 5))
    node_key = {key(p): i for i, p in enumerate(net.pos)}
    inv_ok = None
    for j in range(V):
        t = centres[0] + net.pos[j]            # x -> t - x maps sphere j to cell 0
        m = [node_key.get(key(t - c)) for c in centres]
        if None in m or len(set(m)) != V: continue
        adj_ok = all(set(m[k] for k in set(nbrs[i])) == set(net.neighbors[m[i]]) for i in range(len(cells)))
        if adj_ok: inv_ok = j; break
    out["cells_are_point_inversion_of_spheres_with_joins_kept"] = inv_ok is not None
    # is the set of cell centres also a pure shift of the sphere centres? (it must not be, if the hand differs)
    shift_ok = False
    for j in range(V):
        t = centres[0] - net.pos[j]
        m = [node_key.get(key(c - t)) for c in centres]
        if None in m or len(set(m)) != V: continue
        if all(set(m[k] for k in set(nbrs[i])) == set(net.neighbors[m[i]]) for i in range(len(cells))):
            shift_ok = True; break
    out["cells_are_a_pure_shift_of_spheres_with_joins_kept"] = shift_ok
    print(json.dumps(out))

if __name__ == "__main__":
    main(int(sys.argv[1]))
