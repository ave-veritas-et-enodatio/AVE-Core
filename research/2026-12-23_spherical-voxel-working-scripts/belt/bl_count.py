"""Q2058: how many light halves of each hand a net has that repeats, with signs, with free phases, and with rotations of two states.

Nets thrown at random: a few voxels a cell and random walls to the same and to neighboring cells, each with a strength of 0.5 to 1.5.
A light half is a wave at which the lower and the upper half of the levels meet. Each one is run down by Newton steps from every hollow
of the gap on a mesh, and its hand is read off the three speeds. Finer meshes follow until two in a row bring nothing new and left and right balance, as they must.
Usage: bl_count.py kind nets seed          kind: signs, phases, rotations
"""
import itertools
import sys

import bl_common as bl
import numpy as np

rng = np.random.default_rng(int(sys.argv[3]))
PICK = {"signs": (4, 9), "phases": (4, 9), "rotations": (3, 7)}  # voxels a cell, walls a cell


class Random:
    def __init__(self, kind):
        self.n, walls = PICK[kind]
        while True:                                              # every voxel must be reached, by walls between unlike voxels
            out = set()
            while len(out) < walls:
                i, j = rng.integers(self.n, size=2)
                s = tuple(rng.integers(-1, 2, size=3))
                if (i, *s) != (j, 0, 0, 0) and (j, i, *(-x for x in s)) not in out:
                    out.add((i, j, *s))
            a = np.array(sorted(out))
            reach = np.linalg.matrix_power(np.eye(self.n) + sum(np.eye(self.n)[[i]].T @ np.eye(self.n)[[j]] + np.eye(self.n)[[j]].T @ np.eye(self.n)[[i]] for i, j in a[:, :2]), 8)
            if (reach > 0).all() and np.linalg.matrix_rank(a[:, 2:]) == 3:
                break
        self.i, self.j, self.s = a[:, 0], a[:, 1], a[:, 2:]
        t = rng.uniform(.5, 1.5, walls)[:, None, None]
        if kind == "signs":
            self.u = t * rng.choice((-1., 1.), walls)[:, None, None]
        elif kind == "phases":
            self.u = t * np.exp(2j * np.pi * rng.random(walls))[:, None, None]
        else:
            self.u = t * bl.rotation(rng.normal(size=(walls, 4)))
        self.d = self.u.shape[1]
        self.half = self.n * self.d // 2

    def table(self, k, slope=None):
        x = np.exp(1j * k @ self.s.T)
        if slope is not None:
            x = x * 1j * self.s[:, slope]
        H = np.zeros((len(k), self.n, self.d, self.n, self.d), complex)
        for w in range(len(self.i)):
            H[:, self.j[w], :, self.i[w], :] += x[:, w, None, None] * self.u[w]
        H = H.reshape(len(k), self.n * self.d, -1)
        return H + H.conj().transpose(0, 2, 1)

    def meet(self, mesh):
        """All waves at which the two halves of the levels meet, with the hand of each."""
        k = (np.stack(np.meshgrid(*[np.arange(mesh)] * 3, indexing="ij"), -1).reshape(-1, 3) + rng.random(3)) * 2 * np.pi / mesh
        e = np.linalg.eigvalsh(self.table(k))
        g = (e[:, self.half] - e[:, self.half - 1]).reshape((mesh,) * 3)
        low = np.ones_like(g, bool)
        for a in range(3):
            low &= (g <= np.roll(g, 1, a)) & (g <= np.roll(g, -1, a))
        k = k[low.ravel()]
        for _ in range(40):
            e, v = np.linalg.eigh(self.table(k))
            v = v[:, :, self.half - 1:self.half + 1]
            h = (e[:, self.half] - e[:, self.half - 1]) / 2      # in this pair of states the table is  mean - h sigma_z
            V = np.stack([np.einsum("kab,xba->kx", v.conj().transpose(0, 2, 1) @ self.table(k, a) @ v, bl.PAULI).real / 2 for a in range(3)], 2)
            step = np.einsum("kab,kb->ka", np.linalg.pinv(V, rcond=1e-9), np.stack([0 * h, 0 * h, h], 1))
            size = np.linalg.norm(step, axis=1)[:, None]
            k = k + step * np.minimum(1, 0.3 / np.maximum(size, 1e-300))
        good = h < 1e-10
        k, hand = np.mod(k[good], 2 * np.pi), np.sign(np.linalg.det(V[good]))
        places, hands = [], []
        for x, c in zip(k, hand):
            if not any(same(x, y) for y in places):
                places.append(x), hands.append(c)
        return np.array(places).reshape(-1, 3), np.array(hands)


def same(x, y):
    return np.abs(np.angle(np.exp(1j * (x - y)))).max() < 1e-6


def count(kind):
    """Left halves on one net; whether each has a like one at the opposite wave; how many sit at their own opposite. A word if not settled."""
    net = Random(kind)
    places, hands, quiet = [], [], 0
    for mesh in (10, 13, 16, 19, 22, 25, 29, 33, 38, 44, 50, 57, 65):
        k, hand = net.meet(mesh)
        fresh = [a for a, x in enumerate(k) if not any(same(x, y) for y in places)]
        places += [k[a] for a in fresh]
        hands += [hand[a] for a in fresh]
        if len(places) > 400:                                    # the two halves of the levels meet along lines, not at points
            return "lines"
        quiet = 0 if fresh or sum(hands) != 0 else quiet + 1
        if quiet == 2:                                           # two meshes in a row bring nothing new, and left and right balance
            break
    else:
        return "open"
    back = [next((b for b, y in enumerate(places) if same(-x, y)), None) for x in places]
    alike = all(b is not None and hands[b] == hands[a] for a, b in enumerate(back))
    return sum(h > 0 for h in hands), alike, sum(b == a for a, b in enumerate(back))


if __name__ == "__main__":
    kind, nets = sys.argv[1], int(sys.argv[2])
    got = [count(kind) for _ in range(nets)]
    lines, still = got.count("lines"), got.count("open")
    got = [g for g in got if not isinstance(g, str)]
    left = np.array([g[0] for g in got])
    print("%-9s %d nets, on %d the levels meet along lines, %d not settled; light left halves %d to %d, on average %.1f; none on %d nets, an odd number on %d, just one on %d; each has a partner of the same hand at the opposite wave on %d; nets with one at a wave that is its own opposite %d" %
          (kind, nets, lines, still, left.min(), left.max(), left.mean(), (left == 0).sum(), (left % 2 == 1).sum(), (left == 1).sum(), sum(g[1] for g in got), sum(g[2] > 0 for g in got)), flush=True)
