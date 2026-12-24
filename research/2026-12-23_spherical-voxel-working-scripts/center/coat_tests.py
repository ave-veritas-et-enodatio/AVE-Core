"""One superconducting coat with a break in it: the fixed lines Q69 to Q72 of the test note.
Usage: coat_tests.py <out json>
Counts of independent loops on the four-port net in a box that repeats, one small circuit at fixed rates, one rate. Nothing is stepped in time."""
import sys, json, itertools, time
import numpy as np
T0 = time.time(); R = {}; n = 6; rng = np.random.default_rng(20261224)
STEP = [(0, 0, 0), (-1, 0, 0), (0, -1, 0), (0, 0, -1)]                                                                     # an A voxel of cell R meets the B voxels of cells R + STEP
vid = lambda k, R_: ((R_[0] % n) * n + R_[1] % n) * n * 2 + (R_[2] % n) * 2 + k
cells = list(itertools.product(range(n), repeat=3)); E = {}; nb = {v: [] for v in range(2 * n ** 3)}
for c in cells:
    for s in STEP: a, b = vid(0, c), vid(1, tuple(x + y for x, y in zip(c, s))); E[(a, b)] = len(E); nb[a].append(b); nb[b].append(a)
def loops(start, length, most=None):
    out = set()
    def go(p):
        if len(p) == length:
            if start in nb[p[-1]]: out.add(tuple(p) if p[1] < p[-1] else (p[0],) + tuple(p[:0:-1]))
            return
        for q in (nb[p[-1]] if most is None else rng.permutation(nb[p[-1]])):
            q = int(q)
            if q not in p: go(p + [q])
            if most and len(out) >= most: return
    go([start]); return sorted(out)
six = set()
for v in range(2 * n ** 3):
    for l in loops(v, 6): i = l.index(min(l)); m = l[i:] + l[:i]; m = m if m[1] < m[-1] else (m[0],) + m[:0:-1]; six.add(m)
six = sorted(six)
def row(l, ix):
    r = np.zeros(len(ix))
    for a, b in zip(l, l[1:] + l[:1]): r[ix[(a, b)] if (a, b) in ix else ix[(b, a)]] += 1 if (a, b) in ix else -1
    return r
def pieces(keep):
    seen, k = set(), 0
    for v in keep:
        if v in seen: continue
        k += 1; st = [v]; seen.add(v)
        while st:
            for q in nb[st.pop()]:
                if q in keep and q not in seen: seen.add(q); st.append(q)
    return k
def extra(blocked):
    """independent closed paths that are not sums of the six-rings left whole; the three that run right round the repeating box are taken off"""
    B = set(blocked); keep = set(range(2 * n ** 3)) - B; ix = {}
    for e in E:
        if e[0] in keep and e[1] in keep: ix[e] = len(ix)
    M = np.array([row(l, ix) for l in six if not B & set(l)]); s = np.linalg.svd(M, compute_uv=False); rank = int((s > 1e-8 * s[0]).sum()); return len(ix) - len(keep) + pieces(keep) - rank - 3
R["net"] = dict(voxels=2 * n ** 3, ports=len(E), six_rings=len(six), unbroken=extra([]))
R["one_voxel"] = [extra([v]) for v in (0, 1)]; R["one_port_cut_pair"] = extra([0, nb[0][0]])
F1 = [np.array(x) for x in ((0, 2, 2), (2, 0, 2), (2, 2, 0))]                                                                 # places in quarters of the cube, so that all are whole numbers
def far(a):
    """steps from a voxel to its four neighbors, as whole-number places"""
    k = a % 2; return [((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))[i] if k == 0 else tuple(-x for x in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))[i]) for i in range(4)]
for v in nb: c = cells[v // 2]; nb[v] = [vid(1, tuple(x + y for x, y in zip(c, s))) for s in STEP] if v % 2 == 0 else [vid(0, tuple(x - y for x, y in zip(c, s))) for s in STEP]
def closed(length):
    """every closed loop of this length through voxel 0, one of each shape (loops with the same set of distances between their voxels)"""
    shapes, count = {}, 0; st = [([0], [(0, 0, 0)])]
    while st:
        p, x = st.pop()
        if len(p) == length:
            if 0 in nb[p[-1]] and sum(t * t for t in x[-1]) == 3 and p[1] < p[-1]:
                count += 1; X = np.array(x); d = ((X[:, None] - X[None]) ** 2).sum(-1); shapes.setdefault(tuple(np.sort(d[np.triu_indices(length, 1)])), p)
            continue
        for q, s in zip(nb[p[-1]], far(p[-1])):
            y = tuple(a + b for a, b in zip(x[-1], s))
            if q not in p and sum(t * t for t in y) <= 3 * (length - len(p)) ** 2: st.append((p + [q], x + [y]))
    return shapes, count
by = {}
for L in (6, 8, 10, 12):
    sh, count = closed(L); ex = [extra(p) for p in sh.values()]; by[L] = dict(loops_through_one_voxel=count, shapes=len(sh), trapped_counts={str(k): ex.count(k) for k in sorted(set(ex))}); print(L, by[L], round(time.time() - T0), flush=True)
R["closed_loops"] = by
# the outline of four six-rings round one contact, in one puckered layer: the smallest loop in a layer that leaves a way through (added after)
lay = [v for v in range(2 * n ** 3) if cells[v // 2][2] == 0]; ring = [l for l in six if set(l) <= set(lay)]; a0, b0 = 0, [q for q in nb[0] if q in lay][0]; near = set().union(*[set(l) for l in ring if a0 in l or b0 in l]); four = sorted(near - {a0, b0})
R["outline_of_four_rings"] = dict(voxels=len(four), rings=sum(a0 in l or b0 in l for l in ring), trapped=extra(four)); six_ = sorted({q for v in (a0, b0) for q in nb[v]} - {a0, b0}); print(R["outline_of_four_rings"])
# ------------------------------------------------------------------ Q71: a push of one unit round a ring of six, at lower and lower rates
Lr, Cp = 1.0, 1.0; w = [1e-1, 1e-2, 1e-3]
R["ring_of_loose_ports_current_for_unit_push"] = {str(x): float(abs(1 / (1j * x * Lr + 6 / (1j * x * Cp)))) for x in w}; R["ring_of_perfect_conductor_flux_kept"] = "any amount: the flux through a closed loop with no resistance cannot change"
# ------------------------------------------------------------------ Q72: the coat in step across every port, everywhere
HB, C, Q, EPS, D = 1.054571817e-34, 299792458.0, 1.602176634e-19, 8.8541878188e-12, 5e-28; Cd = 4 / np.sqrt(3) * EPS * D; unit = HB * C / D
rate = lambda J: np.sqrt(J * unit * Q * Q / Cd) / Q                                                                         # the rest energy of light in eV for a port strength J in units of hbar c / d
R["in_step_everywhere"] = dict(rest_energy_eV_at_full_strength=float(rate(1.0)), strength_that_meets_1e_18_eV=float((1e-18 / rate(1.0)) ** 2))
R["seconds"] = time.time() - T0; json.dump(R, open(sys.argv[1], "w"), indent=1); print(json.dumps(R))
