"""Added after the lines. Every voxel chooses its own form: each of its levels is tied to all its ports with the same strength, and the angle between an even tie
(0 degrees) and an odd one (90) is free, voxel by voxel. Which forms does the flicker settle for, from random starts, at 16 pairs of tie and level? The slope of
the energy with every angle comes from the filled levels at once. Also what one wrong wall costs at rest, and what a new voxel does.
Arguments: both or one (levels a voxel); cubic, mirror, plain, kelvin or foam; seed. Writes out/free_<sort>_<net>_<seed>.json."""
import sys
import numpy as np
from scipy.optimize import minimize
from wi_net import HOP, INNER, TIES, Net, save, spin


def build(name, seed, rng):
    """Voxels, the sign of each place if there is a way to have plus and minus in turn, links (from, to, way, strength, how often the box is crossed), closing."""
    if name == 'foam':                                                 # the four foams without order of wi_foam.py
        sys.argv = ['wi_foam.py', str(seed)]
        from wi_foam import N, TURNS, long, mean, strewn, walls
        return N, None, strewn, [(i, j, d, a / mean / 2, c) for i, j, d, a, c in walls], TURNS[:1], np.array(long)
    if name == 'kelvin':                                               # Kelvin's foam: eight six-sided walls and six squares, strength as the area
        m, u = 3, np.array([1.5 * np.sqrt(3), 1.])
        u = u * 14 / (8 * u[0] + 6 * u[1])
        r = np.array([np.array(c) + s for c in np.ndindex(m, m, m) for s in (np.zeros(3), np.full(3, .5))])
        links = []
        for i, q in enumerate(r):
            for w, ways in enumerate((np.array(np.meshgrid(*[(-.5, .5)] * 3)).reshape(3, -1).T, np.concatenate([np.eye(3), -np.eye(3)]))):
                for d in ways:
                    f = (q + d - r) / m
                    j = int(np.argmin(np.abs(f - np.round(f)).sum(1)))
                    links.append((i, j, d / np.linalg.norm(d), u[w] / 2, np.round(f[j])))
        long = np.array([1. if max(abs(l[2])) > .9 else np.sqrt(.75) for l in links])
        return len(r), None, rng.permutation(np.repeat([1, -1], len(r) // 2)), links, np.pi * np.array([[.5, .5, .5]]), long
    net = Net(name, {'cubic': (4, 4, 4), 'mirror': (2, 2, 1), 'plain': (3, 3, 3)}[name])
    back = np.linalg.inv(net.A)
    links = [(i, j, d, 1., np.round((net.r[i] + d - net.r[j]) @ back)) for i, j, d in net.contacts]
    return len(net.r), net.signs, net.signs, links, np.pi * np.array([[1, 1, 1.]]), np.ones(len(links))


sort, name, seed = sys.argv[1], sys.argv[2], int(sys.argv[3])
rng = np.random.default_rng(1000 + seed)
N, signs, places, links, turns, long = build(name, seed, rng)
I, J = np.array([l[0] for l in links]), np.array([l[1] for l in links])
SD, U = np.array([spin(l[2]) for l in links]), np.array([l[3] for l in links])
PH = np.array([[np.exp(1j * l[4] @ t) for l in links] for t in turns])
one2 = np.eye(2)
# a bare wave runs at the sum over a voxel's walls of strength times length over 3, so a step is this many joules if a hop is taken over the mean length
STEP = HOP / (2 * (U * long).sum() / N / long.mean() / 3)


class Vacuum:
    def __init__(self, g, E0, port=None):
        self.g = g
        # which set of angles each link's two ports take theirs from: one set a voxel, or (wi_ports.py) one a port
        self.ia, self.ib, self.sets = port or (I, J, N)
        # both: a level at +E0 and one at -E0 in every voxel. one: a single level, plus and minus in turn, or strewn where there is no way to have them in turn
        self.level = np.tile([E0, -E0], (N, 1)) if sort == 'both' else E0 * places[:, None].astype(float)
        self.L = self.level.shape[1]
        self.size = 2 + 2 * self.L

    def ports(self, x, s):
        """The port waves of all links' voxels and their slopes with the angles. s is +1 for the port along d, -1 for the one against it."""
        c, n, g = np.cos(x), np.sin(x), self.g
        W = np.zeros((len(x), 2, self.size), complex)
        D = np.zeros((len(x), self.L, 2, self.size), complex)
        W[:, :, :2] = one2
        for m in range(self.L):
            W[:, :, 2 + 2 * m:4 + 2 * m] = g * (c[:, m, None, None] * one2 + 1j * s * n[:, m, None, None] * SD)
            D[:, m, :, 2 + 2 * m:4 + 2 * m] = g * (-n[:, m, None, None] * one2 + 1j * s * c[:, m, None, None] * SD)
        return W, D

    def energy(self, flat, slope=True, wall=None):
        """Energy of the filled levels a voxel, and its slopes. wall: these links have a half turn of the other sense; or (wi_sense.py) a factor for every link."""
        x, Z = flat.reshape(self.sets, self.L), self.size
        A, dA = self.ports(x[self.ia], 1)
        B, dB = self.ports(x[self.ib], -1)
        grad, e = np.zeros((self.sets, self.L)), 0.
        hop = 1j * SD * U[:, None, None]
        if wall is not None:
            hop = hop * (np.where(wall, -1, 1) if wall.dtype == bool else wall)[:, None, None]
        AhB = A.conj().transpose(0, 2, 1) @ hop @ B
        for ph in PH:
            H = np.zeros((N, Z, N, Z), complex)
            np.add.at(H, (I, slice(None), J), AhB * ph[:, None, None])
            H = H.reshape(Z * N, Z * N)
            H = H + H.conj().T
            H[range(Z * N), range(Z * N)] += np.repeat(np.concatenate([np.zeros((N, 1)), self.level], 1), 2)
            if not slope:
                e -= np.abs(np.linalg.eigvalsh(H)).sum() / 2
                continue
            w, v = np.linalg.eigh(H)
            e -= np.abs(w).sum() / 2
            R = ((v * np.sign(w)) @ v.conj().T).reshape(N, Z, N, Z)[J, :, I]      # block (j, i) for each link
            X = (hop @ B * ph[:, None, None]) @ R                      # goes with the slope of the left port wave
            Y = R @ (A.conj().transpose(0, 2, 1) @ hop) * ph[:, None, None]
            for m in range(self.L):
                np.add.at(grad[:, m], self.ia, -np.real(np.einsum('lab,lab->l', dA[:, m].conj(), X)))
                np.add.at(grad[:, m], self.ib, -np.real(np.einsum('lba,lab->l', dB[:, m], Y)))
        n = len(PH) * N
        return (e / n, (grad / n).ravel()) if slope else e / n

    def rule(self, f):
        """All voxels by one rule: the angle of each level in degrees from its sign and from the kind of place, plus or minus."""
        s = np.ones(N) if signs is None else signs
        return self.energy(np.radians([[f(np.sign(e), q) for e in row] for row, q in zip(self.level, s)]).ravel(), False)


if __name__ == '__main__':
    rows = []
    for g in TIES:
        for E0 in INNER:
            v = Vacuum(g, E0)
            x0 = rng.uniform(0, 2 * np.pi, v.L * N)
            e0, d0 = v.energy(x0)
            h = 1e-5 * rng.normal(size=v.L * N)
            check = float(abs((v.energy(x0 + h, False) - v.energy(x0 - h, False)) / 2 - d0 @ h) / abs(d0 @ h))
            fit = minimize(v.energy, x0, jac=True, method='L-BFGS-B', options={'maxiter': 500, 'ftol': 1e-13, 'gtol': 1e-7})
            hand = np.sin(2 * fit.x.reshape(N, v.L)) * np.sign(v.level)     # nought is no hand, one is wound at 45 degrees; a minus level counts the other way
            free = {'plus even, minus odd': v.rule(lambda e, q: 0 if e > 0 else 90), 'plus odd, minus even': v.rule(lambda e, q: 90 if e > 0 else 0),
                    'all odd': v.rule(lambda e, q: 90), 'all even': v.rule(lambda e, q: 0)}
            if signs is not None and sort == 'both':
                free['plus even and minus odd, and the reverse next to it'] = v.rule(lambda e, q: 0 if e * q > 0 else 90)
            wrong = []
            if name in ('foam', 'kelvin'):
                for l in rng.integers(len(links), size=3):
                    same = ((I == I[l]) & (J == J[l]) & np.all(np.isclose([k[4] for k in links], links[l][4]), 1)) | \
                           ((I == J[l]) & (J == I[l]) & np.all(np.isclose([k[4] for k in links], -links[l][4]), 1))
                    wrong.append(float((v.energy(fit.x, False, same) - fit.fun) * N * STEP))
            # one new voxel, with any form, among voxels at rest: does it take their winding?
            new = []
            if name in ('foam', 'kelvin'):
                for i in rng.integers(N, size=2):
                    own = np.arange(v.L * i, v.L * i + v.L)

                    def alone(q):
                        x = fit.x.copy()
                        x[own] = q
                        e, d = v.energy(x)
                        return e * N, d[own] * N
                    for _ in range(2):
                        got = minimize(alone, rng.uniform(0, 2 * np.pi, v.L), jac=True, method='L-BFGS-B')
                        side = np.sin(2 * got.x) * np.sign(v.level[i])
                        new.append([bool((side * np.sign(hand.mean()) > 0).all()), float((got.fun - fit.fun * N) * STEP)])
            # the pull on voxels without a hand, plus even and minus odd (one level: all odd): nought on nets where a wave and its mirror image differ by naming only
            still = np.radians([[0 if e > 0 and sort == 'both' else 90 for e in row] for row in v.level]).ravel()
            pull = v.energy(still)[1] * N * STEP * np.sign(v.level).ravel()
            rows.append({'tie': g, 'level': E0, 'slope against a small step, share off': check, 'rounds': int(fit.nit),
                         'energy, steps a voxel: at the start, at rest': [float(e0), float(fit.fun)],
                         'below the best tried without a hand, joules a voxel': float((min(free.values()) - fit.fun) * STEP), 'without a hand': {k: float(c) for k, c in free.items()},
                         'hand, mean and mean size': [float(hand.mean()), float(np.abs(hand).mean())],
                         'levels wound one way, the other way, hardly (under 0.05)': [int((hand > .05).sum()), int((hand < -.05).sum()), int((np.abs(hand) <= .05).sum())],
                         'one wall of the other sense costs, joules, three tries': wrong,
                         'a new voxel among them takes their winding, and what it lacks to its old place in joules': new,
                         'pull on levels without a hand, joules a radian: mean, least, most': [float(pull.mean()), float(pull.min()), float(pull.max())],
                         'angles of the first six voxels, degrees': np.round(np.degrees(np.arctan(np.tan(fit.x.reshape(N, v.L)[:6]))), 1).tolist()})
            if (g, E0) == (1., 4.):                                       # for the picture: how far each level is wound, plus and minus as they are
                shown = {'tie, level': [g, E0], 'at the start': np.round(np.sin(2 * x0.reshape(N, v.L)), 4).tolist(), 'at rest': np.round(np.sin(2 * fit.x.reshape(N, v.L)), 4).tolist()}
    n = [r['levels wound one way, the other way, hardly (under 0.05)'] for r in rows]
    whole = N * (2 if sort == 'both' else 1)
    save(f'free_{sort}_{name}_{seed}', {
        'net': name, 'voxels': N, 'levels a voxel': 2 if sort == 'both' else 1, 'one step in joules': STEP, 'pairs of tie and level': len(rows),
        'all levels wound, minus opposite to plus, all voxels one way, in': sum(max(a, b) == whole for a, b, c in n), 'no level wound in': sum(c == whole for a, b, c in n),
        'the rest': [[r['tie'], r['level'], *k] for r, k in zip(rows, n) if max(k) != whole],
        'the hand is': sorted({'one' if a > b else 'the other' for a, b, c in n if c < whole}), 'mean size of the hand, least and most': [float(f(r['hand, mean and mean size'][1] for r in rows)) for f in (min, max)],
        'below the best tried without a hand, joules a voxel: least, most': [float(f(r['below the best tried without a hand, joules a voxel'] for r in rows)) for f in (min, max)],
        'one wall of the other sense costs, joules: least, most': [float(f(c for r in rows for c in r['one wall of the other sense costs, joules, three tries'])) for f in (min, max)]
        if rows[0]['one wall of the other sense costs, joules, three tries'] else None,
        'tries where it costs less than nought, of': [sum(c < 0 for r in rows for c in r['one wall of the other sense costs, joules, three tries']), sum(len(r['one wall of the other sense costs, joules, three tries']) for r in rows)],
        'new voxels that take the winding of the rest, of': [sum(k[0] for r in rows for k in r['a new voxel among them takes their winding, and what it lacks to its old place in joules']),
                                                             sum(len(r['a new voxel among them takes their winding, and what it lacks to its old place in joules']) for r in rows)],
        'pull on levels without a hand, joules a radian, mean of all levels: least and most size': [float(f(abs(r['pull on levels without a hand, joules a radian: mean, least, most'][0]) for r in rows)) for f in (min, max)],
        'for the picture': shown, 'rows': rows}, show=False)
    import json
    d = json.load(open(f'out/free_{sort}_{name}_{seed}.json'))
    d.pop('rows'), d.pop('for the picture')
    print(json.dumps(d))
