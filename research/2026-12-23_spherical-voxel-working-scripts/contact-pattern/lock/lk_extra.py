"""Extra read-out: resting states of total count one made of a unit, an opposite unit and a second unit,
all held by the step (every ring under half a turn). Static sums on a 48^3 grid of wave vectors."""
import json, collections
import numpy as np
from lk_field import solve, neighbours, shifted, TWO_PI
N = 48
tau, G0, Pdiag = solve(N)
E1 = 0.5 * TWO_PI ** 2 * float((tau[0] ** 2).sum())
def field(cell):
    c, R = cell
    return shifted(tau[c], R)
def ball(src, nmax):
    dist = {src: 0}; q = collections.deque([src])
    while q:
        u = q.popleft()
        if dist[u] >= nmax: continue
        for v, ring in neighbours(*u):
            if v not in dist: dist[v] = dist[u] + 1; q.append(v)
    return dist
A = (0, (0, 0, 0)); tA = field(A)
found = []; tried = 0
for B, nB in ball(A, 4).items():
    if nB < 3: continue
    tAB = tA - field(B)
    if np.abs(tAB).max() >= 0.5: continue
    for Cc, nC in ball(B, 4).items():
        if nC < 3 or Cc == A: continue
        tried += 1
        tot = tAB + field(Cc)
        big = float(np.abs(tot).max())
        if big < 0.5:
            found.append((0.5 * TWO_PI ** 2 * float((tot ** 2).sum()), big, nB, nC))
found.sort()
out = {"grid": N, "energy_of_one_unit_on_this_grid": E1, "arrangements_tried": tried, "arrangements_held": len(found),
       "lowest_five": [{"energy_over_one_unit": e / E1, "largest_ring_turns": b, "steps_A_to_B": nB, "steps_B_to_C": nC} for (e, b, nB, nC) in found[:5]],
       "highest": {"energy_over_one_unit": found[-1][0] / E1},
       "distinct_energies_to_6_digits": len(set(round(e / E1, 6) for (e, b, nB, nC) in found))}
json.dump(out, open("extra.json", "w"), indent=1); print(json.dumps(out, indent=1))
