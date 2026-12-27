"""Added after the lines. In a foam the winding comes from the half turn at the walls, which goes the same way round at every wall because it was put in so.
Does the flicker itself ask for that? And does a new voxel whose walls turn by lot take on the common sense, and the winding with it? For the bare wave and for
voxels with both levels. Arguments: foam or kelvin; seed; 0 to 5 for the pair of tie and level. Writes out/sense_<net>_<seed>_<pair>.json."""
import sys
import numpy as np
from scipy.optimize import minimize
name, seed, pair = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
sys.argv = ['wi_free.py', 'both', name, str(seed)]
import wi_free as f
from wi_net import save

rng = np.random.default_rng(5000 + 10 * seed + pair)
N, I, J, SD, U, PH, STEP = f.N, f.I, f.J, f.SD, f.U, f.PH, f.STEP
number = {}
WALL = np.array([number.setdefault(min((int(i), int(j), *k), (int(j), int(i), *(-q for q in k))), len(number))
                 for i, j, k in ((i, j, tuple(int(round(q)) for q in (*c, *np.round(1000 * d)))) for i, j, d, _, c in f.links)])
W = len(number)
assert (np.bincount(WALL) == 2).all()
area = np.bincount(WALL, U)
ends = np.array([(I[l], J[l]) for l in (np.flatnonzero(WALL == w)[0] for w in range(W))])
# rings of three walls: the seams
to = [[] for _ in range(N)]
for l, (i, j, _, _, c) in enumerate(f.links):
    to[i].append((int(j), np.round(c), WALL[l]))
seams = np.array(sorted({tuple(sorted((a, b, c))) for i in range(N) for j, p, a in to[i] for k, q, b in to[j] for h, r, c in to[k]
                         if h == i and not (p + q + r).any() and len({a, b, c}) == 3}))


class Vacuum(f.Vacuum):
    def __init__(self, g, E0):
        super().__init__(g or 1., E0)
        if not g:                                                      # the bare wave
            self.level, self.L, self.size = np.zeros((N, 0)), 0, 2

    def state(self, x, s, slope=True, closings=PH):
        """Energy a voxel for angles x and the sense s of each wall, and its slope with s. The energy is concave in s."""
        A, B = self.ports(x[I], 1)[0], self.ports(x[J], -1)[0]
        M = A.conj().transpose(0, 2, 1) @ (1j * SD * U[:, None, None]) @ B
        n, e, d = N * self.size, 0., np.zeros(W)
        for ph in closings:
            H = np.zeros((N, self.size, N, self.size), complex)
            np.add.at(H, (I, slice(None), J), M * (ph * s[WALL])[:, None, None])
            H = H.reshape(n, n)
            H = H + H.conj().T
            H[range(n), range(n)] += np.repeat(np.concatenate([np.zeros((N, 1)), self.level], 1), 2)
            if not slope:
                e -= np.abs(np.linalg.eigvalsh(H)).sum() / 2
                continue
            w, v = np.linalg.eigh(H)
            e -= np.abs(w).sum() / 2
            R = ((v * np.sign(w)) @ v.conj().T).reshape(N, self.size, N, self.size)[J, :, I]
            np.add.at(d, WALL, -np.real(np.einsum('lab,lba->l', M * ph[:, None, None], R)))
        return (e / N / len(closings), d / N / len(closings)) if slope else e / N / len(closings)

    def forms(self, x, s, most):
        """Let every voxel choose its angles while the walls stay as they are."""
        if not self.L:
            return x
        return minimize(lambda q: self.energy(q, True, s[WALL]), x.ravel(), jac=True, method='L-BFGS-B', options={'maxiter': most, 'ftol': 1e-12, 'gtol': 1e-6}).x.reshape(N, self.L)


def single(low, energy, s, walls, most):
    """Turn single walls over as long as that lowers the energy."""
    for _ in range(most):
        moved = False
        for w in rng.permutation(walls):
            s[w] *= -1
            q = energy(s)
            if q < low - 1e-12:
                low, moved = q, True
            else:
                s[w] *= -1
        if not moved:
            break
    return low, moved


g, E0 = ((0., 0.), (.3, 4.), (.6, 2.), (1., 1.), (1., 4.), (2., 4.))[pair]
v, one = Vacuum(g, E0), np.ones(W)
x = v.forms(rng.uniform(0, 2 * np.pi, (N, v.L)), one, 400)             # voxels at rest, all half turns of the common sense
e = v.state(x, one, False)
# four ways to close the box, to compare very different states of it: one alone could favor either
FOUR = np.array([[np.exp(1j * l[4] @ (np.pi * np.array(t))) for l in f.links] for t in ((.5, .5, .5), (.5, 1.5, .8), (1.1, .3, 1.7), (.2, .9, 1.3))])
mean = v.state(x, one, False, FOUR)
way = np.sin(2 * x) * np.array([1, -1])[:v.L]
cost = []
for w in range(0, W, 4):
    s = one.copy()
    s[w] = -1
    cost.append([float(area[w] / area.mean()), float((v.state(x, s, False) - e) * N * STEP)])
cost = np.array(cost)

# every wall and every voxel by lot: all walls at once along the slope, which can only lower the energy, forms in between, then single walls
lots = []
for _ in range(2):
    s, y = rng.choice([1., -1.], W), rng.uniform(0, 2 * np.pi, (N, v.L))
    for _ in range(3):
        for _ in range(25):
            y = v.forms(y, s, 40)
            new = -np.sign(v.state(y, s)[1])
            if (new == s).all():
                break
            s = new
        low, moved = single(v.state(y, s, False), lambda q: v.state(y, q, False), s, np.arange(W), 6 if not v.L else 1)
        if not moved or not v.L:
            break
    y = v.forms(y, s, 100)
    same = float((np.prod(s[seams], 1) > 0).mean())
    lots.append({'above the common sense, joules a voxel': float((v.state(y, s, False) - e) * STEP), 'the same over four closings': float((v.state(y, s, False, FOUR) - mean) * STEP),
                 'share of seams of one sense': max(same, 1 - same), 'hand of the voxels there, mean and mean size': [float(k) for k in ((np.sin(2 * y) * np.array([1, -1])[:v.L]).mean(), np.abs(np.sin(2 * y)).mean())] if v.L else None})


def settle(i, y, s, walls, most):
    """One voxel among the rest chooses its form and the sense of these walls of its own."""
    for _ in range(most):
        if v.L:
            def alone(q):
                z = y.copy()
                z[i] = q
                a, d = v.energy(z.ravel(), True, s[WALL])
                return a * N, d.reshape(N, v.L)[i] * N
            y[i] = minimize(alone, y[i], jac=True, method='L-BFGS-B').x
        low, moved = single(v.state(y, s, False), lambda q: v.state(y, q, False), s, walls, 1)
        if not moved:
            break
    return low


def outcome(i, y, s, mine, low):
    share = float(area[mine][s[mine] > 0].sum() / area[mine].sum())
    share = max(share, 1 - share)                                      # turning all walls of a voxel over is a matter of naming
    return [share, bool((np.sin(2 * y[i]) * np.array([1, -1])[:v.L] * np.sign(way.mean()) > 0).all()) if v.L else None, float((low - e) * N * STEP)]


# one new voxel, form and walls by lot, among voxels at rest: once with all its walls there at once, once with its walls opening one after another
tries = {'all walls at once': [], 'walls opening one after another': []}
for i in rng.integers(N, size=12):
    mine = np.flatnonzero((ends == i).any(1) & (ends[:, 0] != ends[:, 1]))
    s, y = one.copy(), x.copy()
    s[mine], y[i] = rng.choice([1., -1.], len(mine)), rng.uniform(0, 2 * np.pi, v.L)
    tries['all walls at once'].append(outcome(i, y, s, mine, settle(i, y, s, mine, 8)))
    s, y = one.copy(), x.copy()
    s[mine], y[i] = 0, rng.uniform(0, 2 * np.pi, v.L)
    there = []
    for w in rng.permutation(mine):
        s[w] = rng.choice([1., -1.])
        there.append(w)
        low = settle(i, y, s, np.array(there), 2)
    tries['walls opening one after another'].append(outcome(i, y, s, mine, settle(i, y, s, mine, 8)))
row = {'net': name, 'voxels': N, 'walls': W, 'seams': len(seams), 'one step in joules': STEP, 'tie': g, 'level': E0,
       'one wall turned costs, joules: least, middle, most': [float(q) for q in (cost[:, 1].min(), np.median(cost[:, 1]), cost[:, 1].max())],
       'walls that gain by it, of, and the largest of them in mean areas': [int((cost[:, 1] < 0).sum()), len(cost), float(cost[cost[:, 1] < 0, 0].max(initial=0))],
       'every wall and voxel by lot, two starts': lots}
for k, t in tries.items():
    row['a new voxel, ' + k] = {'takes the common sense at all its walls in, the winding in, of': [sum(q[0] > .999 for q in t), sum(bool(q[1]) for q in t) if v.L else None, len(t)],
                                'share of its walls, by area, with the common sense: least, middle': [min(q[0] for q in t), float(np.median([q[0] for q in t]))],
                                'energy above its old place, joules: least, middle, most': [min(q[2] for q in t), float(np.median([q[2] for q in t])), max(q[2] for q in t)]}
save(f'sense_{name}_{seed}_{pair}', row)
