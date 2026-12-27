"""Added after the lines. As wi_free.py, for voxels with both levels, but every single port may choose its own angle, so that nothing makes a voxel's ports alike.
Is the winding still there? Arguments: cubic, plain, kelvin or foam; seed; the most rounds of the search (300 if left out; 3000 is run for one foam, to see that
the 300 were enough). Writes out/ports_<net>_<seed>.json, or out/ports_<net>_<seed>_<rounds>.json."""
import sys
import numpy as np
from scipy.optimize import minimize
name, seed = sys.argv[1], int(sys.argv[2])
most = int(sys.argv[3]) if len(sys.argv) > 3 else 300
only = int(sys.argv[4]) if len(sys.argv) > 4 else None                 # one of the five pairs of tie and level, so that long runs can go side by side
sys.argv = ['wi_free.py', 'both', name, str(seed)]
import wi_free as f
from wi_net import save

rng = np.random.default_rng(3000 + seed)
port = {}
key = lambda i, j, c: port.setdefault((int(i), int(j), *(int(round(q)) for q in c)), len(port))
IA = np.array([key(i, j, c) for i, j, _, _, c in f.links])
IB = np.array([key(j, i, -np.asarray(c)) for i, j, _, _, c in f.links])
of = np.zeros(len(port), int)
for (i, *_), n in port.items():
    of[n] = i
weight = np.zeros(len(port))                                           # the wall's strength at each port
np.add.at(weight, IA, f.U)
np.add.at(weight, IB, f.U)
rows = []
for n, (g, E0) in enumerate(((.3, 4.), (.6, 2.), (1., 1.), (1., 4.), (2., 4.))):
    if only not in (None, n):
        continue
    alike = f.Vacuum(g, E0)
    a = minimize(alike.energy, rng.uniform(0, 2 * np.pi, 2 * f.N), jac=True, method='L-BFGS-B', options={'maxiter': 500, 'ftol': 1e-13, 'gtol': 1e-7})
    v = f.Vacuum(g, E0, (IA, IB, len(port)))
    res = []
    for start in ('from random ports', 'from the state with all ports alike'):
        x0 = rng.uniform(0, 2 * np.pi, 2 * len(port)) if 'random' in start else a.x.reshape(f.N, 2)[of].ravel() + 1e-3 * rng.normal(size=2 * len(port))
        fit = minimize(v.energy, x0, jac=True, method='L-BFGS-B', options={'maxiter': most, 'maxfun': 4 * most, 'ftol': 1e-11, 'gtol': 1e-6})
        hand = np.sin(2 * fit.x.reshape(-1, 2)) * np.array([1, -1])
        by = np.array([np.average(hand[of == i], axis=0, weights=weight[of == i]) for i in range(f.N)])
        res.append({'start': start, 'rounds': int(fit.nit), 'below all ports alike, joules a voxel': float((a.fun - fit.fun) * f.STEP),
                    'hand of a port, by its strength: mean, mean size': [float(np.average(hand.mean(1), weights=weight)), float(np.average(np.abs(hand).mean(1), weights=weight))],
                    'voxels whose two levels are both wound the way of the most': int((by * np.sign(by.mean()) > 0).all(1).sum()),
                    'share of ports (by strength) wound that way': float(np.average((hand * np.sign(by.mean()) > .05).mean(1), weights=weight))})
    ha = np.sin(2 * a.x.reshape(f.N, 2)) * np.array([1, -1])
    rows.append({'tie': g, 'level': E0, 'hand with all ports alike': float(ha.mean()), 'each port for itself': res})
save(f'ports_{name}_{seed}' + (f'_{most}' if most != 300 else '') + ('' if only is None else f'_{only}'), {'net': name, 'voxels': f.N, 'ports': len(port), 'rows': rows})
