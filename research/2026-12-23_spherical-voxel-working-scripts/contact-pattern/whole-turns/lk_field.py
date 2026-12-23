"""One unit of count in one cell, on the unbounded net (sums over an N^3 grid of wave vectors).
Net of cells: 4 cells and 6 rings per repeating cell. Units d = kappa = 1. Static sums only.
Reads out: energy, field on the unit's own rings, where the energy sits, the tail, the share of
each ring in the moving patterns, the state half way to the next cell, and pairs."""
import sys, json, collections, itertools
import numpy as np
from cp_bloch import Cell, PRIM, PINV
C = Cell(); B = 2 * np.pi * PINV.T
TWO_PI = 2 * np.pi

# ---------- geometry from labels ----------
def ring_labels(g):
    pts = set()
    for (e, s, R) in C.rings[g]:
        a, b, T = C.edges[e]
        pts.add((a, tuple(R))); pts.add((b, tuple(int(x + y) for x, y in zip(R, T))))
    return pts
def lab_pos(lab):
    a, R = lab
    return C.bpos[a] + np.array(R) @ PRIM
ring_mid = np.array([np.mean([lab_pos(l) for l in ring_labels(g)], axis=0) for g in range(6)])
cell_ctr = []
for trip in C.cells:
    pts = set()
    for (g, S) in trip:
        for (a, R) in ring_labels(g): pts.add((a, tuple(int(x + y) for x, y in zip(R, S))))
    assert len(pts) == 14
    cell_ctr.append(np.mean([lab_pos(l) for l in pts], axis=0))
cell_ctr = np.array(cell_ctr)

# signs of the rings in each cell (so that cells close), read once from the wave-vector matrix
k0 = np.array([0.123, 0.456, 0.789]); M0 = C.d2(k0)
ENT = []                                   # (cell, ring, shift S, sign)
for c, trip in enumerate(C.cells):
    for (g, S) in trip:
        ph0 = np.exp(1j * (k0 @ (np.array(S) @ PRIM)))
        ENT.append((c, g, tuple(S), float(np.round(np.real(M0[c, g] / ph0)))))
assert all(abs(abs(s) - 1) < 1e-9 for (_, _, _, s) in ENT)
# orient the four cells alike, so that every ring is seen with opposite signs from its two cells
eps = {0: 1.0}; todo = [0]
while todo:
    c = todo.pop()
    for (cc, g, S, s) in ENT:
        if cc != c: continue
        for (c2, g2, S2, s2) in ENT:
            if g2 == g and (c2, S2) != (c, S):
                want = -eps[c] * s * s2
                if c2 in eps: assert eps[c2] == want, "cells cannot be oriented alike"
                else: eps[c2] = want; todo.append(c2)
ENT = [(c, g, S, s * eps[c]) for (c, g, S, s) in ENT]
for g in range(6):
    assert abs(sum(s for (c, gg, S, s) in ENT if gg == g)) < 1e-12

# the net of cells: which two cells hold each ring
holder = collections.defaultdict(list)     # ring g at translation 0 is held by cell (c, -S)
for (c, g, S, s) in ENT: holder[g].append((c, tuple(-x for x in S)))
assert all(len(v) == 2 for v in holder.values())
def neighbours(c, R):
    out = []
    for (cc, g, S, s) in ENT:
        if cc != c: continue
        RS = tuple(x + y for x, y in zip(R, S))
        for (c2, off) in holder[g]:
            R2 = tuple(x + y for x, y in zip(RS, off))
            if (c2, R2) != (c, tuple(R)): out.append(((c2, R2), (g, RS)))
    return out

def solve(N):
    """returns tau[c0] = oriented field (in turns) of one unit in cell (c0, 0), array (N,N,N,6); and G(0)"""
    idx = np.arange(N) / N
    n1, n2, n3 = np.meshgrid(idx, idx, idx, indexing="ij")
    k = np.stack([n1, n2, n3], axis=-1).reshape(-1, 3) @ B
    M = len(k)
    phase = {S: np.exp(1j * (k @ (np.array(S) @ PRIM))) for S in set(S for (_, _, S, _) in ENT)}
    Lc = np.zeros((M, 4, 4), complex)
    for (c, g, S, s) in ENT:
        for (c2, g2, S2, s2) in ENT:
            if g2 == g: Lc[:, c, c2] += s * s2 * phase[S] * np.conj(phase[S2])
    Lc[0] = np.eye(4)
    Gk = np.linalg.inv(Lc); Gk[0] = 0.0
    del Lc
    tau = []; G0 = []
    for c0 in range(4):
        tk = np.zeros((M, 6), complex)
        for (c, g, S, s) in ENT:
            tk[:, g] += s * np.conj(phase[S]) * Gk[:, c, c0]
        tau.append(np.fft.ifftn(tk.reshape(N, N, N, 6), axes=(0, 1, 2)).real)
        G0.append(float(Gk[:, c0, c0].real.mean()))
    # share of each ring in the moving patterns: diagonal of (1 - cells^T G cells), averaged over wave vectors
    Pdiag = np.ones(6)
    for (c, g, S, s) in ENT:
        for (c2, g2, S2, s2) in ENT:
            if g2 == g:
                Pdiag[g] -= float((s * s2 * np.conj(phase[S]) * phase[S2] * Gk[:, c, c2]).real.sum() / M)
    return tau, G0, Pdiag

def shifted(arr, R):
    return np.roll(arr, shift=tuple(R), axis=(0, 1, 2))

def report(N, full):
    tau, G0, Pdiag = solve(N)
    tA = tau[0]
    o = {"N": N, "G0_four_cells": G0, "energy_on_this_grid": float(0.5 * TWO_PI ** 2 * (tA ** 2).sum()),
         "share_of_each_ring_in_moving_patterns": [float(x) for x in Pdiag]}
    own = [(g, S) for (c, g, S, s) in ENT if c == 0]
    o["own_ring_fields_in_turns"] = [float(tA[S[0] % N, S[1] % N, S[2] % N, g]) for (g, S) in own]
    o["largest_ring_field_in_turns"] = float(np.abs(tA).max())
    srt = np.sort(np.abs(tA).ravel())[::-1]
    o["ten_largest_ring_fields_in_turns"] = [float(x) for x in srt[:10]]
    if not full: return o, tA, tau
    # ---- half way to a neighbouring cell ----
    hops = []
    for ((c2, R2), (g, RS)) in neighbours(0, (0, 0, 0)):
        tB = shifted(tau[c2], R2)
        f = (RS[0] % N, RS[1] % N, RS[2] % N, g)
        delta = -np.sign(tA[f])
        sad = -0.5 * (tA + tB); sad[f] += 0.5 * delta          # field in turns at the half-way state
        e_sad = 0.5 * TWO_PI ** 2 * (sad ** 2).sum()
        others = np.abs(sad).copy(); others[f] = 0.0
        hops.append({"neighbour": [c2, list(R2)], "ring": [g, list(RS)], "field_of_A_on_ring_turns": float(tA[f]), "field_of_B_on_ring_turns": float(tB[f]),
                     "shared_ring_field_half_way_turns": float(sad[f]), "largest_other_ring_half_way_turns": float(others.max()),
                     "energy_half_way": float(e_sad), "step": float(e_sad - o["energy_on_this_grid"]),
                     "step_over_pi2_over_6": float((e_sad - o["energy_on_this_grid"]) / (np.pi ** 2 / 6)),
                     "distance_between_cell_centres": float(np.linalg.norm(cell_ctr[c2] + np.array(R2) @ PRIM - cell_ctr[0]))})
    o["hops"] = hops
    # ---- energy by steps of the net of cells ----
    dist = {(0, (0, 0, 0)): 0}; q = collections.deque([(0, (0, 0, 0))]); ring_step = {}
    while q:
        u = q.popleft()
        if dist[u] >= 6: continue
        for v, ring in neighbours(*u):
            ring_step[ring] = min(ring_step.get(ring, 99), dist[u] + 1)
            if v not in dist: dist[v] = dist[u] + 1; q.append(v)
    shell = collections.defaultdict(float); cnt = collections.defaultdict(int)
    for (g, RS), st in ring_step.items():
        if st > 4: continue
        shell[st] += 0.5 * TWO_PI ** 2 * tA[RS[0] % N, RS[1] % N, RS[2] % N, g] ** 2; cnt[st] += 1
    o["rings_by_step"] = {str(s): cnt[s] for s in sorted(cnt)}
    o["energy_by_step"] = {str(s): float(shell[s]) for s in sorted(shell)}
    o["cells_by_step"] = {str(d): sum(1 for v in dist.values() if v == d) for d in range(7)}
    # ---- pairs: a unit at the origin cell and an opposite unit n steps away ----
    pairs = collections.defaultdict(list)
    for (c2, R2), n in dist.items():
        if n == 0 or n > 6: continue
        tB = shifted(tau[c2], R2)
        tot = tA - tB
        sep = float(np.linalg.norm(cell_ctr[c2] + np.array(R2) @ PRIM - cell_ctr[0]))
        pairs[(n, round(sep, 4))].append((float(np.abs(tot).max()), float(0.5 * TWO_PI ** 2 * (tot ** 2).sum())))
    o["pairs"] = [{"steps": n, "distance": sep, "placements": len(v), "largest_ring_field_turns_min": min(x[0] for x in v),
                   "largest_ring_field_turns_max": max(x[0] for x in v), "energy_min": min(x[1] for x in v), "energy_max": max(x[1] for x in v)}
                  for (n, sep), v in sorted(pairs.items())]
    # ---- two units of the same sign in neighbouring cells, and two in one cell ----
    (c2, R2), _ = neighbours(0, (0, 0, 0))[0]
    o["same_sign_neighbours_largest_ring_turns"] = float(np.abs(tA + shifted(tau[c2], R2)).max())
    o["two_in_one_cell_largest_ring_turns"] = float(np.abs(2 * tA).max())
    return o, tA, tau

if __name__ == "__main__":
    grids = [int(x) for x in sys.argv[1:]]
    res = {}
    big = max(grids)
    E = {}
    for N in grids:
        o, tA, tau = report(N, full=(N == big))
        res["grid_%d" % N] = o; E[N] = o["energy_on_this_grid"]
    N1, N2 = min(grids), big
    res["energy_extrapolated_%d_%d" % (N1, N2)] = float((N2 * E[N2] - N1 * E[N1]) / (N2 - N1))
    for N in grids:
        if N not in (N1, N2): res["energy_extrapolated_%d_%d" % (N, N2)] = float((N2 * E[N2] - N * E[N]) / (N2 - N))
    Einf = res["energy_extrapolated_%d_%d" % (N1, N2)]
    res["energy_two_grids_relative_difference"] = float(abs(E[N2] - E[N1]) / E[N2])
    res["G0_extrapolated"] = float(Einf / (0.5 * TWO_PI ** 2))
    res["energy_in_alpha_hbar_c_over_d"] = float(Einf / (4 * np.sqrt(2) * np.pi))
    o = res["grid_%d" % big]
    res["share_by_step"] = {s: v / Einf for s, v in o["energy_by_step"].items()}
    res["step_over_energy"] = [h["step"] / Einf for h in o["hops"]]
    # ---- tail: total less the part on rings whose middles lie within R of the unit's cell ----
    N = big
    ii = np.arange(N); ii = np.where(ii >= N // 2, ii - N, ii)
    m1, m2, m3 = np.meshgrid(ii, ii, ii, indexing="ij")
    Rcart = np.stack([m1, m2, m3], axis=-1) @ PRIM
    dd = np.stack([np.linalg.norm(Rcart + ring_mid[g] - cell_ctr[0], axis=-1) for g in range(6)], axis=-1)
    e_ring = 0.5 * TWO_PI ** 2 * tA ** 2
    tails = []
    for Rcut in (4, 6, 8, 10, 12, 14, 16, 20, 24):
        out_e = Einf - float(e_ring[dd < Rcut].sum())
        tails.append({"R": Rcut, "energy_outside": out_e, "R_times_energy_outside_over_2sqrt2pi": float(Rcut * out_e / (2 * np.sqrt(2) * np.pi))})
    res["tail"] = tails
    res["distance_from_cell_centre_to_its_own_ring_middles"] = [float(dd[S[0] % N, S[1] % N, S[2] % N, g]) for (c, g, S, s) in ENT if c == 0]
    json.dump(res, open("field.json", "w"), indent=1)
    print("done")
