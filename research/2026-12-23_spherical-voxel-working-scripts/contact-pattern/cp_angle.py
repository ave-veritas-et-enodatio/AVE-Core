"""With assumption P (the number is an angle): a row of rings each holding one whole turn,
between two cells of the corpus's 4-cube block; the numbers relaxed to least energy by one
linear solve. Units d = kappa = 1. Static linear algebra only."""
import itertools, json, collections
import numpy as np
from corpus_loader import build_srs_dec

dec = build_srs_dec(L=4)
D2 = dec.D2.toarray()                       # contacts x rings
E, F = D2.shape
# cells, as in cp_struct.py
eidx = {e: i for i, e in enumerate(dec.edges)}
esets = []
for ring in dec.faces:
    n = len(ring)
    esets.append(frozenset(eidx[(min(ring[i], ring[(i + 1) % n]), max(ring[i], ring[(i + 1) % n]))] for i in range(n)))
by_edge = collections.defaultdict(list)
for f, es in enumerate(esets):
    for e in es: by_edge[e].append(f)
key2ring = {es: f for f, es in enumerate(esets)}
cells = set()
for f in range(F):
    for g in set(g for e in esets[f] for g in by_edge[e] if g > f):
        h = key2ring.get(frozenset(esets[f] ^ esets[g]))
        if h is not None: cells.add(tuple(sorted((f, g, h))))
cells = sorted(cells); NC = len(cells)
D3 = np.zeros((F, NC))
for c, (f, g, h) in enumerate(cells):
    for sg, sh in itertools.product((1, -1), repeat=2):
        if np.abs(D2[:, f] + sg * D2[:, g] + sh * D2[:, h]).max() == 0:
            D3[f, c], D3[g, c], D3[h, c] = 1, sg, sh; break
# orient the cells so that every ring is seen with opposite signs from its two cells
ring_cells = [np.nonzero(D3[f])[0] for f in range(F)]
nb = [[] for _ in range(NC)]
for f in range(F):
    u, v = ring_cells[f]; nb[u].append((v, f)); nb[v].append((u, f))
seen = {0}; queue = collections.deque([0])
while queue:
    u = queue.popleft()
    for v, f in nb[u]:
        if v not in seen:
            if D3[f, v] == D3[f, u]: D3[:, v] *= -1
            seen.add(v); queue.append(v)
out = {"cells": NC, "max_abs_row_sum_after_orienting": float(np.abs(D3.sum(axis=1)).max()),
       "max_abs_D2D3": float(np.abs(D2 @ D3).max())}

def path(src, dst, banned=()):
    prev = {src: None}; q = collections.deque([src])
    while q:
        u = q.popleft()
        if u == dst: break
        for v, f in nb[u]:
            if v not in prev and v not in banned:
                prev[v] = (u, f); q.append(v)
    p = []; u = dst
    while prev[u] is not None:
        p.append(prev[u]); u = prev[u][0]
    return p[::-1]                      # list of (cell left, ring crossed)

def row(p):
    m = np.zeros(F)
    for (u, f) in p: m[f] += D3[f, u]
    return m

Lc = D3.T @ D3
Lc_pinv = np.linalg.pinv(Lc)
dist = {0: 0}; q = collections.deque([0])
while q:
    u = q.popleft()
    for v, f in nb[u]:
        if v not in dist: dist[v] = dist[u] + 1; q.append(v)
res = []
for target_d in (1, 2, 4, 6, 8, 10):
    cands = [c for c, dd in dist.items() if dd == target_d]
    if not cands: continue
    dst = cands[0]
    p1 = path(0, dst)
    # a second row: forbid the first cell that the first row passes through (or, for neighbours, go round)
    banned = {p1[1][0]} if len(p1) > 1 else set()
    if len(p1) == 1:
        # go round: forbid nothing, but remove the direct ring by banning nothing and choosing a longer route by hand
        f_direct = p1[0][1]
        prev = {0: None}; qq = collections.deque([0])
        while qq:
            u = qq.popleft()
            for v, f in nb[u]:
                if f == f_direct: continue
                if v not in prev: prev[v] = (u, f); qq.append(v)
        p2 = []; u = dst
        while prev[u] is not None: p2.append(prev[u]); u = prev[u][0]
        p2 = p2[::-1]
    else:
        p2 = path(0, dst, banned=banned)
    rec = {"cells_apart_along_the_cell_net": target_d, "rings_in_row_1": len(p1), "rings_in_row_2": len(p2)}
    qv = np.zeros(NC); qv[0] = 1; qv[dst] = -1
    e_c = 0.5 * (2 * np.pi) ** 2 * qv @ Lc_pinv @ qv
    rec["least_energy_from_the_cell_net_alone"] = float(e_c)
    for name, p in (("row_1", p1), ("row_2", p2)):
        m = row(p)
        assert np.abs(D3.T @ m - qv).max() < 1e-12
        a, *_ = np.linalg.lstsq(D2.T, 2 * np.pi * m, rcond=None)
        r = D2.T @ a - 2 * np.pi * m
        en = 0.5 * r @ r
        psi = Lc_pinv @ (D3.T @ r)
        h = r - D3 @ psi
        rec[name] = {"energy_before_relaxing": float(0.5 * (2 * np.pi) ** 2 * (m @ m)),
                     "least_energy": float(en),
                     "part_that_is_a_uniform_sheet_of_the_periodic_block": float(0.5 * h @ h),
                     "largest_ring_field_over_2pi": float(np.abs(r).max() / (2 * np.pi)),
                     "count_check_max_dev": float(np.abs(D3.T @ r + 2 * np.pi * qv).max())}
    # are the two rows the same up to whole turns of single contacts?
    dm = row(p1) - row(p2)
    nvec, *_ = np.linalg.lstsq(D2.T, dm, rcond=None)
    rec["rows_differ_by_whole_turns_of_contacts: residual, max distance of n from whole numbers"] = [
        float(np.abs(D2.T @ nvec - dm).max()), float(np.abs(nvec - np.round(nvec)).max())]
    rec["relative_difference_of_the_two_least_energies"] = float(abs(rec["row_1"]["least_energy"] - rec["row_2"]["least_energy"]) / rec["row_1"]["least_energy"])
    res.append(rec)
out["pairs"] = res
out["self_term_G0_on_this_block"] = float(Lc_pinv[0, 0])
print(json.dumps(out))
