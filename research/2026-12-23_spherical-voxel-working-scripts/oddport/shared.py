"""Fixed line Q122: the odd ports shared alike among the four directions, on the smallest cubic pattern (8 voxels). Usage: shared.py <patterns.json> <out json> <steered hop>
For each strength of the odd port: the gap between the filled and the next level over the whole repeat, and how far apart the two spin senses along the motion go."""
import sys, json, itertools, numpy as np
from scipy.optimize import minimize, minimize_scalar
from odd_net import *
pt = json.load(open(sys.argv[1])); s = float(sys.argv[3]); d0 = [d for d in pt["cubic_turns_only"] if d["voxels_in_its_repeat"] == 8][0]; tab = {tuple(a): o for a, o in zip(pt["A"], d0["odd"])}; net = Net(np.eye(3, dtype=int) * 4, lambda a: tab[tuple(int(c) % 8 for c in a)]); n = 2 * net.n; occ = n // 2; f = (np.array(list(itertools.product(range(12), repeat=3))) + .5) / 12; fr = f @ net.G; r = dict(steered=s, table=[])
corner = [np.array(c) @ net.G for c in ((0, 0, 0), (.5, .5, .5), (.5, 0, 0), (.5, .5, 0))]
def least(p, full=False):
    arr = net.arrays(p, s); g = lambda k: (lambda e: e[occ] - e[occ - 1])(np.linalg.eigvalsh(matrix(arr, k, n)[0])); w = np.linalg.eigvalsh(matrix(arr, np.concatenate([fr, corner]), n)); gg = w[:, occ] - w[:, occ - 1]; best = (1e9, None)
    for i in np.argsort(gg)[:(8 if full else 4)]: m = minimize(g, np.concatenate([fr, corner])[i], method="Nelder-Mead", options=dict(xatol=1e-7, fatol=1e-10, maxiter=500)); best = min(best, (float(m.fun), tuple(np.linalg.solve(net.G.T, m.x))), key=lambda t: t[0])
    return best + (float(w[:, occ].min() - w[:, occ - 1].max()),)
for p in np.round(np.concatenate([np.arange(1, 4, .125), np.arange(4, 10.1, .5)]), 4):
    g, at, clear = least(p); arr = net.arrays(p, s); row = dict(odd=float(p), least_gap=g, place=[round(x - np.floor(x + 1e-6), 4) for x in at], sea_top_clear_of_next=clear)
    for nm, k0 in zip(("middle", "corner"), corner[:2]):
        e = np.linalg.eigvalsh(matrix(arr, k0, n)[0]); q = 1e-3 * np.array([.36, .48, .8]); e2 = np.linalg.eigvalsh(matrix(arr, k0 + q, n)[0]); row[nm] = dict(sea_top=np.round(e[occ - 4:occ], 6).tolist(), next=np.round(e[occ:occ + 4], 6).tolist(), slopes_next=np.round((e2[occ:occ + 4] - e[occ:occ + 4]) / 1e-3, 4).tolist())
    r["table"].append(row)
json.dump(r, open(sys.argv[2], "w"), indent=0)
for t in r["table"]: print(s, t["odd"], round(t["least_gap"], 6), t["place"], round(t["sea_top_clear_of_next"], 3), "| middle", t["middle"]["sea_top"], t["middle"]["next"], "slopes", t["middle"]["slopes_next"], "| corner", t["corner"]["sea_top"][-2:], t["corner"]["next"][:2])
