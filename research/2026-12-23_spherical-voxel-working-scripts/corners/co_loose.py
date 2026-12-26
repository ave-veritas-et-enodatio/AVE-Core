"""How exact does a corner's click have to be? (question 157g, Q2419 to Q2424)

Usage: co_loose.py kept whole|four more price class angle ...    follows the lowest states from the first angle on, with so many electrons more than positrons, and says
                                                                 how much of them is kept from angle to angle and how far the next level is. With two more it also
                                                                 lets two electrons, both up, trade places round every wall of three corners (Q2419 to Q2422)
       co_loose.py many 1|2|3 angle ...                          very many kinds on a foam without order: the level over the angle, and the lowest level of the
                                                                 corners' windings against the least that is possible by hand (Q2423, Q2424)
A trade: one electron at corner 2 goes to 3, the one at 1 to 2, the one at 3 to 1, each step a crossing at full strength with its turns of the corners. Beside
it one electron alone goes round, 1 to 2 to 3 to 1, over the same seams. Both are read off the same states: the first where 1 and 2 hold one electron each,
up, and nothing else and 3 is empty, the second where 1 holds one and 2 and 3 are empty. Ends that share count both alike, ends that exclude count a minus
between them, both in full.
Unit: a pair. Step 0.75. One kind of particle and its opposite, two spins, a minus for two different ends at one corner.
"""
import itertools
import sys

import numpy as np
import scipy.sparse.linalg as spl

from co_angle import NETS, Turning, classes, even
from co_common import net as straight, save
from co_settle import FOUR, SIGMA, Net
from co_windings import Many, overlap

HOLD = .003                                             # levels of the whole piece that lie closer than this are taken as one


class Kept:
    def __init__(self, net, more, price, s, step=.75):
        self.net, self.s = net, s
        step, pair, _ = even(net, step)
        self.table = Turning(net, -1, more=more)
        self.table.ready(s, step, pair, np.full(net.n, price))
        self.size = (len(self.table.states), 1 << net.n)
        self.pick = {}

    def lowest(self, degrees, start, many=4, rounds=16):
        """The lowest levels of the whole piece and their states. start: states from before; something drawn by lot always goes with them, so nothing is left out."""
        angle, rng = np.full(self.net.n, np.radians(degrees)), np.random.default_rng([157, 7])
        op = spl.LinearOperator((self.size[0] * self.size[1],) * 2, dtype=np.complex64,
                                matvec=lambda v: self.table.times(np.ascontiguousarray(v.reshape(self.size)).astype(np.complex64), angle).ravel())
        v = (rng.normal(size=op.shape[0]) + 1j * rng.normal(size=op.shape[0])).astype(np.complex64)
        v /= np.linalg.norm(v)
        if start is not None:
            v = v + start.sum(1)
        E, V = spl.eigsh(op, k=many, which="SA", tol=1e-4, ncv=rounds, v0=v)
        o = np.argsort(E)
        return E[o], V[:, o]

    def crossing(self, i, j, angle, odd_i, odd_j):
        """One electron from corner i to corner j at full strength: what it does to the parts at i and j, and its sign. odd: the number of ends there before."""
        e = next(e for e, x in enumerate(self.net.seams) if set(x) == {i, j})
        a, b = self.net.seams[e]
        half = [np.cos(angle / 2) * np.eye(2) - 1j * way * np.sin(angle / 2) * np.tensordot(tip, SIGMA, 1)
                for tip, way in zip(self.net.tips[e], (1 - 2 * (odd_i if a == i else odd_j), 2 * (odd_j if a == i else odd_i) - 1))]
        return (1j if i == a else -1j) * self.s[e], dict(zip((a, b), half))

    def there(self, held, empty):
        """States with one electron, up, at each of the corners held and no other end there, and with nothing at the empty ones."""
        key = held, empty
        if key not in self.pick:
            t, n = self.table, self.net.n
            ok = np.ones(len(t.states), bool)
            for c in held:
                ok &= (t.at[c] == 1) & (t.states >> 2 * c & 1 == 1)
            for c in empty:
                ok &= t.at[c] == 0
            self.pick[key] = np.flatnonzero(ok)
        return self.pick[key]

    def counts(self, V, angle, steps, held, empty):
        """Mean over these states of three crossings one after the other, held as before at the end."""
        odd = {c: 1 if c in held else 0 for c in held + empty}
        psi = V[self.there(held, empty)]                # ends, parts, one column for each of the lowest states
        out, sign = psi, 1
        for i, j in steps:
            x, turns = self.crossing(i, j, angle, odd[i], odd[j])
            sign, odd[i], odd[j] = sign * x, 1 - odd[i], 1 - odd[j]
            for c, m in turns.items():
                out = np.einsum("ij,rajbk->raibk", m, out.reshape(len(psi), 1 << c, 2, -1, V.shape[2])).reshape(psi.shape)
        return sign * np.vdot(psi, out) / np.vdot(psi, psi)

    def trades(self, V, degrees):
        """For every wall of three corners, both ways round and each corner as the first: a trade of two, and one alone."""
        V, angle, rows = V.reshape(*self.size, -1), np.radians(degrees), []
        for one, two, three in itertools.permutations(range(self.net.n), 3):
            both = self.counts(V, angle, ((two, three), (one, two), (three, one)), (one, two), (three,))
            alone = self.counts(V, angle, ((one, two), (two, three), (three, one)), (one,), (two, three))
            rows.append((one, two, three, complex(both), complex(alone)))
        return rows


def foam(which, voxels=16):
    """A foam in a box as a net of its corners. At each corner the four seams are taken at 109.47 degrees, turned to lie as near to its straight seams as they can."""
    x = straight(which, voxels)
    way = x.way / np.linalg.norm(x.way, axis=1)[:, None]
    net = Net(x.n, [tuple(int(c) for c in e) for e in x.ends], list(way))
    tips = [[None, None] for _ in net.seams]
    for c, ports in enumerate(x.ports):
        u, _, v = np.linalg.svd(np.array(FOUR).T @ np.array([side * way[e] for e, _, side in ports]))
        for (e, _, side), t in zip(ports, np.array(FOUR) @ u @ v):
            tips[e][0 if side > 0 else 1] = side * t
    net.tips = [tuple(t) for t in tips]
    return net


if __name__ == "__main__":
    what, arg = sys.argv[1], sys.argv[2:]
    if what == "kept":
        net, more, price, which = NETS[arg[0]](), int(arg[1]), float(arg[2]), int(arg[3])
        s, many = classes(net)[which]
        piece, last, rows = Kept(net, more, price, s), None, []
        for x in map(float, arg[4:]):
            E, V = piece.lowest(x, last)
            low = int(np.sum(E < E[0] + HOLD))
            assert low < len(E), "more levels alike than were asked for"
            rows.append(dict(angle=x, level=float(E[0]) / net.n, above=[float(y - E[0]) for y in E], low=low, kept=None if last is None else float(np.linalg.norm(last.conj().T @ V[:, :low]) ** 2 / min(low, last.shape[1]))))
            tell = ""
            if more == 2:
                t = piece.trades(V[:, :low], x)
                a, b = np.array([r[3] for r in t]), np.array([r[4] for r in t])
                side = (a * b.conj()).real / abs(b)
                rows[-1].update(both=[[z.real, z.imag] for z in a], alone=[[z.real, z.imag] for z in b])
                tell = f"; one alone counts {abs(b).min():.2f} to {abs(b).max():.2f}, two that trade {side.min():.2f} to {side.max():.2f} beside it"
            print(f"{arg[0]}, {more} more, price {price:g}, signs {which} ({many} alike), {x:g} degrees: {rows[-1]['level']:.4f}, {low} alike, the next {E[low] - E[0]:.3f} above" + ("" if last is None else f", kept {rows[-1]['kept']:.3f}") + tell, flush=True)
            last = V[:, :low]
            save(f"loose_kept_{'_'.join(arg)}.json", dict(piece=arg[0], more=more, price=price, signs=s, alike=many, rows=rows))
    elif what == "many":
        net = foam(arg[0])
        pulls, W = Many(net, np.full(len(net.seams), .75), np.ones(len(net.seams)), np.full(net.n, 3.)), lambda x: overlap(net, x)
        rows = []
        for x in map(float, arg[1:]):
            E, got = pulls.level(None, np.radians(x), np.ones(len(net.seams)))
            k = pulls.ends(got)[1]                      # what the ends pull with, seam by seam, and from it the levels of the corners' windings
            M, V = np.zeros((4 * net.n,) * 2), W(np.radians(x))
            for e, (a, b) in enumerate(net.seams):
                M[4 * b:4 * b + 4, 4 * a:4 * a + 4] += k[e] * np.outer(V[e][1], V[e][0])
            w = np.abs(np.linalg.eigvalsh(1j * (M - M.T)))
            g = (1 + 2 * np.cos(np.radians(x))) / 3
            rows.append(dict(angle=x, level=E, weakest_seam=float(abs(got).min()), pull=[float(abs(k).min()), float(abs(k).max())], windings=float(w.min()), least=float(abs(k).min()) * min(1 - g, 1 + 3 * g)))
            print(f"foam {arg[0]}, {net.n} corners, {x:g} degrees: {E:.4f}; every seam pulls with at least {abs(k).min():.3f}, the windings' lowest level {w.min():.4f}, by hand at least {rows[-1]['least']:.4f}", flush=True)
        save(f"loose_many_{'_'.join(arg)}.json", rows)
