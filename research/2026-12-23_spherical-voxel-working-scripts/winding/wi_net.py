"""Shared pieces of the step on what winds the minus voxels (test note of 2026-12-27, question 311): three nets, voxels that meet only at their ports, and
the energy of the filled levels. Lengths in contacts, d = 1; energies in the strength u of one plain step. Nothing is stepped in time.

A voxel is a tuple (levels, trim); each inner level is (E, a, b): the wave at the port that points along o is  c + sum_i (a_i + i b_i s.o) s_i .
A wound level has a = g cos(x), b = g sin(x). A contact joins port d of one voxel to port -d of the next with  Psi+(d) i s.d Psi(-d)."""
import itertools, json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
S0 = np.eye(2, dtype=complex)
S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
HOP = 903.3                                              # joules in one hop, h-bar c over 3.5e-29 m
STEP = {'cubic': .5, 'mirror': .75, 'plain': .75}        # one plain step in hops: a bare wave runs at (z/3) steps a contact
PORTS = {'cubic': 6, 'mirror': 4, 'plain': 4}
NETS = ('cubic', 'mirror', 'plain')
ANGLES, TIES, INNER = (15, 30, 45, 60, 75), (.3, .6, 1., 2.), (1., 2., 4., 8.)


def spin(o):
    return np.einsum('...c,cab->...ab', np.asarray(o, float), S)


class Net:
    """Voxels r in a cell A (rows), and every contact once as (i, j, d), d from i to j."""

    def __init__(self, name, cells=None):
        self.name, self.z = name, PORTS[name]
        if name == 'cubic':
            if cells is None:
                r, A = np.array([[0, 0, 0], [1, 0, 0.]]), np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1.]])
            else:
                r, A = np.array(list(itertools.product(*[range(n) for n in cells])), float), np.diag(cells).astype(float)
            ways = lambda p: np.concatenate([np.eye(3), -np.eye(3)])
            sign = lambda p: 1 - 2 * (int(round(p.sum())) % 2)
        elif name == 'mirror':
            base = np.array([p for p in itertools.product(range(4), repeat=3) if sorted(min(c, 4 - c) for c in p) == [0, 1, 2]], float)
            n = cells or (1, 1, 1)
            r = np.concatenate([base + 4 * np.array(c) for c in itertools.product(*[range(m) for m in n])])
            A, r = 4 * np.diag(n) / np.sqrt(2), r / np.sqrt(2)

            def ways(p):
                q = np.round(p * np.sqrt(2)).astype(int)
                near = [np.array(v) for v in itertools.product((-1, 0, 1), repeat=3) if sum(abs(c) for c in v) == 2]
                return np.array([v for v in near if sorted(min(c % 4, -c % 4) for c in q + v) == [0, 1, 2]]) / np.sqrt(2)

            def sign(p):
                q = [min(int(c) % 4, -int(c) % 4) for c in np.round(p * np.sqrt(2))]
                return int(round(np.linalg.det(np.eye(3)[q])))
        else:
            D = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
            a = np.array([D[1] - D[0], D[2] - D[0], D[3] - D[0]])
            n = cells or (1, 1, 1)
            corner = np.array([np.array(c) @ a for c in itertools.product(*[range(m) for m in n])])
            r, A = np.concatenate([corner, corner + D[0]]), a * np.array(n)[:, None]
            half = len(corner)
            ways = lambda p: D if min(np.linalg.norm(corner - p, axis=1)) < 1e-6 else -D
            sign = lambda p: 1 if min(np.linalg.norm(corner - p, axis=1)) < 1e-6 else -1
        self.r, self.A, self.signs = r, A, np.array([sign(p) for p in r])
        back = np.linalg.inv(A)
        self.contacts = []
        for i, p in enumerate(r):
            for d in ways(p):
                f = (p + d - r) @ back
                j = int(np.argmin(np.abs(f - np.round(f)).sum(1)))
                assert np.abs(f[j] - np.round(f[j])).sum() < 1e-6
                if tuple(np.round(d, 6)) > (0, 0, 0):
                    self.contacts.append((i, j, d))
        assert len(self.contacts) * 2 == self.z * len(r)

    def waves(self, n, shift=.5, half=True):
        """n^3 wave numbers of the zone, evenly spread; with half the ones that differ from others by their sign only are left out, with weights."""
        n = (n,) * 3 if np.isscalar(n) else n
        b = 2 * np.pi * np.linalg.inv(self.A).T
        f = (np.stack(np.meshgrid(*[np.arange(m) for m in n], indexing='ij'), -1).reshape(-1, 3) + shift) / np.array(n)
        return f @ b

    def table(self, voxels, inner=1.):
        """The parts of H(k) = on + sum_d e^(ik.d) M_d + h.c. for a list of voxels; inner is the strength left to the contact of an inner level with an inner level."""
        size = [2 * (1 + len(v[0])) for v in voxels]
        at = np.concatenate([[0], np.cumsum(size)])
        on = np.zeros((at[-1],) * 2, complex)
        for i, (lev, trim) in enumerate(voxels):
            on[range(at[i], at[i + 1]), range(at[i], at[i + 1])] = np.repeat([trim] + [l[0] for l in lev], 2)
        ways = {}
        for i, j, d in self.contacts:
            m = self.port(voxels[i], d).conj().T @ (1j * spin(d)) @ self.port(voxels[j], -d)
            m[2:, 2:] *= inner
            M = ways.setdefault(tuple(np.round(d, 9)), np.zeros_like(on))
            M[at[i]:at[i + 1], at[j]:at[j + 1]] += m
        return on, np.array(list(ways)), np.array(list(ways.values()))

    @staticmethod
    def port(voxel, o):
        return np.concatenate([S0] + [a * S0 + 1j * b * spin(o) for _, a, b in voxel[0]], 1)

    def levels(self, voxels, K, inner=1., block=4000):
        on, d, M = self.table(voxels, inner)
        out = []
        for K0 in np.array_split(K, max(1, len(K) * len(on) ** 2 // (block * 64) + 1)):
            H = np.tensordot(np.exp(1j * K0 @ d.T), M, 1)
            out.append(np.linalg.eigvalsh(on + H + H.conj().transpose(0, 2, 1)))
        return np.concatenate(out)

    def flicker(self, voxels, K, inner=1.):
        """Energy of the filled levels a voxel, in steps: minus half the sum of all levels' sizes, so that plus and minus count alike."""
        return -np.abs(self.levels(voxels, K, inner)).sum() / 2 / len(K) / len(self.r)


def one(sign, x, g, E0, z, trim=True):
    """A voxel with one inner level at sign E0, wound by x (radians). The trim keeps the wave at nought weightless if the neighbors have the other sign."""
    return [(sign * E0, g * np.cos(x), g * np.sin(x))], -sign * (z * g * np.sin(x)) ** 2 / E0 * bool(trim)


def both(xp, xm, g, E0):
    """A voxel with one inner level at +E0, wound by xp, and one at -E0, wound by xm."""
    return [(E0, g * np.cos(xp), g * np.sin(xp)), (-E0, g * np.cos(xm), g * np.sin(xm))], 0.


def split(ep, op, em, om, g, E0):
    """A voxel with both levels, split by hand into an even and an odd part each."""
    return [(E0, g * ep, g * op), (-E0, g * em, g * om)], 0.


def order(net, kind, x, g, E0):
    """The voxels of one cell. one: a level each, plus and minus in turn. both: two levels each."""
    z, s = net.z, net.signs
    if kind == 'one opposite':
        return [one(p, p * x, g, E0, z) for p in s]
    if kind == 'one alike':
        return [one(p, x, g, E0, z) for p in s]
    if kind == 'both, plus and minus against each other':
        return [both(x, -x, g, E0) for p in s]
    if kind == 'both, one way as a whole, neighbors opposite':
        return [both(p * x, p * x, g, E0) for p in s]
    if kind == 'both, one way as a whole, neighbors alike':
        return [both(x, x, g, E0) for p in s]
    if kind == 'no hand, even and odd in turn':
        c, d = np.sqrt(2) * np.cos(x), np.sqrt(2) * np.sin(x)
        return [split(c, 0, 0, d, g, E0) if p > 0 else split(0, d, c, 0, g, E0) for p in s]
    raise ValueError(kind)


def save(name, data, show=True):
    os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    with open(os.path.join(HERE, 'out', name + '.json'), 'w') as f:
        json.dump(data, f, indent=1, default=float)
    if show:
        print(json.dumps(data, indent=1, default=float))
