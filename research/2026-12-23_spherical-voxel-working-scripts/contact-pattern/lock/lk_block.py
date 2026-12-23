"""One unit of count on the corpus's 4-cube block (512 spheres, 768 contacts, 768 ten-rings, 512 cells),
with an opposite unit as far away as the block allows. Assumption P: ring energy
(1/2)(ring sum - 2 pi m)^2 with m the whole number that makes it least. Units d = kappa = 1.
Linear solves only: least squares, and least squares with one linear constraint."""
import itertools, json, collections
import numpy as np
from corpus_loader import build_srs_dec

TWO_PI = 2 * np.pi
dec = build_srs_dec(L=4)
D2 = dec.D2.toarray()                       # contacts x rings
E, F = D2.shape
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
assert np.abs(D3.sum(axis=1)).max() == 0 and np.abs(D2 @ D3).max() == 0
dist = {0: 0}; q = collections.deque([0])
while q:
    u = q.popleft()
    for v, f in nb[u]:
        if v not in dist: dist[v] = dist[u] + 1; q.append(v)
def path(src, dst):
    prev = {src: None}; qq = collections.deque([src])
    while qq:
        u = qq.popleft()
        if u == dst: break
        for v, f in nb[u]:
            if v not in prev: prev[v] = (u, f); qq.append(v)
    p = []; u = dst
    while prev[u] is not None: p.append(prev[u]); u = prev[u][0]
    return p[::-1]
def row(p):
    m = np.zeros(F)
    for (u, f) in p: m[f] += D3[f, u]
    return m

A = D2.T                                    # rings x contacts: ring sums of the contact numbers
out = {"contacts": E, "rings": F, "cells": NC}
far = max(dist, key=lambda c: dist[c]); out["steps_to_the_opposite_unit"] = dist[far]
qv = np.zeros(NC); qv[0] = 1; qv[far] = -1
m = row(path(0, far)); assert np.abs(D3.T @ m - qv).max() == 0
U_, sv, Vt_ = np.linalg.svd(A)
keep = sv > 1e-8
out["singular_values_gap"] = [float(sv[keep].min()), float(sv[~keep].max())]
Apinv = (Vt_[keep].T / sv[keep]) @ U_[:, keep].T
P = U_[:, keep] @ U_[:, keep].T             # projector on the ring sums that contact numbers can make
out["rank_of_ring_sums"] = int(round(np.trace(P)))
out["contact_patterns_with_no_ring_sum"] = int(E - round(np.trace(P)))
out["share_of_a_ring_in_moving_patterns_min_max"] = [float(np.diag(P).min()), float(np.diag(P).max())]

def wrap(x): return x - TWO_PI * np.round(x / TWO_PI)
def V(a):                                    # the energy under P, as a function of the contact numbers alone
    return 0.5 * float((wrap(A @ a) ** 2).sum())

# --- the state of least energy with the whole numbers m ---
a0 = TWO_PI * (Apinv @ m)
r0 = A @ a0 - TWO_PI * m
E0 = 0.5 * float(r0 @ r0)
m_seen = np.round(A @ a0 / TWO_PI)
out["energy"] = E0
out["energy_from_the_energy_function_of_the_contact_numbers"] = V(a0)
out["whole_numbers_recovered"] = bool(np.abs(m_seen - m).max() == 0)
out["counts_recovered"] = bool(np.abs(D3.T @ m_seen - qv).max() == 0)
out["largest_ring_field_turns"] = float(np.abs(r0).max() / TWO_PI)
own = [f for f in range(F) if D3[f, 0] != 0]
out["own_ring_fields_turns"] = [float(-r0[f] * D3[f, 0] / TWO_PI) for f in own]
out["gradient_max"] = float(np.abs(D2 @ r0).max())

# --- small changes: second differences of the energy function, at the unit and in the empty medium ---
rng = np.random.default_rng(7); eps = 1e-3; dev = 0.0; dev_vac = 0.0
H = D2 @ D2.T
for _ in range(40):
    u = rng.normal(size=E); u /= np.linalg.norm(u)
    exact = float(u @ H @ u)
    dev = max(dev, abs((V(a0 + eps * u) + V(a0 - eps * u) - 2 * V(a0)) / eps ** 2 - exact))
    dev_vac = max(dev_vac, abs((V(eps * u) + V(-eps * u)) / eps ** 2 - exact))
out["second_difference_vs_empty_medium_matrix_max_dev_at_unit"] = dev
out["second_difference_vs_empty_medium_matrix_max_dev_in_empty_medium"] = dev_vac
w = np.linalg.eigvalsh(H)
out["matrix_of_second_derivatives_least_eigenvalue"] = float(w.min())
out["matrix_of_second_derivatives_zero_eigenvalues"] = int((np.abs(w) < 1e-9).sum())
out["shifts_of_zero_marks"] = 512 - 1

# --- a single ring gaining or losing a whole turn, the numbers then left to settle ---
Q = np.eye(F) - P
base = float(m @ Q @ m)
dE = np.zeros((F, 2))
for j, dlt in enumerate((1.0, -1.0)):
    dE[:, j] = 0.5 * TWO_PI ** 2 * (np.diag(Q) + 2 * dlt * (Q @ m))
order = np.argsort(dE.min(axis=1))
out["whole_turn_changes_lowest_six"] = [{"ring": int(f), "is_own_ring": bool(f in own), "energy_change": float(dE[f].min()),
                                         "ring_field_turns": float(abs(r0[f]) / TWO_PI)} for f in order[:6]]
out["whole_turn_changes_lowest_not_own_ring_nor_of_the_far_unit"] = float(min(dE[f].min() for f in range(F) if D3[f, 0] == 0 and D3[f, far] == 0))
# direct check of that formula for the six lowest
chk = 0.0
for f in order[:6]:
    dlt = 1.0 if dE[f, 0] < dE[f, 1] else -1.0
    m2 = m.copy(); m2[f] += dlt
    r2 = A @ (TWO_PI * (Apinv @ m2)) - TWO_PI * m2
    chk = max(chk, abs(0.5 * float(r2 @ r2) - E0 - dE[f].min()))
out["whole_turn_formula_vs_direct_solve_max_dev"] = chk

# --- stepping to a neighbouring cell: least energy with the shared ring's field held at s ---
steps = []
for f in own:
    s0 = r0[f]; sgn = np.sign(s0)
    Kmat = np.zeros((E + 1, E + 1)); Kmat[:E, :E] = H; Kmat[:E, E] = D2[:, f]; Kmat[E, :E] = D2[:, f]
    rec = {"ring": int(f), "field_at_rest_turns": float(abs(s0) / TWO_PI), "stiffness_1_over_share": float(1 / P[f, f]), "table": []}
    for frac in (0.0, 0.25, 0.5, 0.75, 1.0):
        s = s0 + frac * (sgn * np.pi - s0)
        rhs = np.concatenate([D2 @ (TWO_PI * m), [s + TWO_PI * m[f]]])
        sol, *_ = np.linalg.lstsq(Kmat, rhs, rcond=None)
        a = sol[:E]; r = A @ a - TWO_PI * m
        others = np.abs(r).copy(); others[f] = 0
        rec["table"].append({"ring_field_turns": float(abs(r[f]) / TWO_PI), "energy_above_rest": float(0.5 * r @ r - E0),
                             "half_stiffness_times_square": float(0.5 * (s - s0) ** 2 / P[f, f]),
                             "largest_other_ring_turns": float(others.max() / TWO_PI),
                             "energy_function_minus_fixed_whole_numbers": float(V(a) - 0.5 * r @ r)})
    v, = [c for c in ring_cells[f] if c != 0]
    q2 = np.zeros(NC); q2[v] = 1; q2[far] = -1
    m2 = m.copy(); m2[f] -= D3[f, 0]                    # the unit now counted in the neighbouring cell
    assert np.abs(D3.T @ m2 - q2).max() == 0
    r2 = A @ (TWO_PI * (Apinv @ m2)) - TWO_PI * m2
    rec["energy_in_neighbouring_cell_minus_rest"] = float(0.5 * r2 @ r2 - E0)
    rec["step_height"] = rec["table"][-1]["energy_above_rest"]
    rec["step_height_over_pi2_over_6"] = rec["step_height"] / (np.pi ** 2 / 6)
    rec["step_height_over_energy_of_the_pair_state"] = rec["step_height"] / E0
    steps.append(rec)
out["steps"] = steps
json.dump(out, open("block.json", "w"), indent=1)
print(json.dumps(out, indent=1))
