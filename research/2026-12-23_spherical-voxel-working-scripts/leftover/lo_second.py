"""The same strengths a second way: no integrals over time and no determinants. All states of the charges are written out and the equations of third order are solved.

Usage: lo_second.py <folder for the output>
One place for a charge on each voxel, 8 charges on a closed piece of our net with 16 voxels: 12,870 states. For the plain hop with these charges both ways are worked: the hold on a ring of six
(all twelve chains) and the join at a contact (all 216 chains). What is compared is every single chain."""
import itertools, json, os, sys, time
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import cg, eigsh
from lo_rings import at_home, net, rings
from lo_sizes import Vacuum, events, nodes, sort_out
from lo_strength import odd, once


class Counted:
    """All ways to put n charges on V voxels, one place on each. States are sets of bits; charges are set in order of their voxels, which gives the signs."""

    def __init__(self, vac):
        V, n = vac.V, vac.n
        self.vac = vac
        self.states = np.array([sum(1 << v for v in c) for c in itertools.combinations(range(V), n)])
        self.states.sort()
        self.number = {int(s): i for i, s in enumerate(self.states)}
        self.parts, self.solved = [], {}
        for a, b, k in vac.contacts:
            to, start, size = [], [], []
            between = sum(1 << v for v in range(min(a, b) + 1, max(a, b)))
            for i, s in enumerate(self.states):
                if s >> b & 1 and not s >> a & 1:                                                   # a charge goes from b to a and passes those between
                    to.append(self.number[int(s ^ 1 << a ^ 1 << b)])
                    start.append(i)
                    size.append(-1.0 * (-1) ** bin(int(s) & between).count("1"))
            m = sp.csc_matrix((size, (to, start)), shape=(len(self.states),) * 2)
            self.parts.append(m + m.T)
        H = self.whole(())
        e, x = np.linalg.eigh(H.toarray()) if H.shape[0] < 500 else eigsh(H, k=2, which="SA")
        i = np.argsort(e)
        assert abs(e[i[0]] - vac.E) < 1e-9 and e[i[1]] - e[i[0]] > 1e-6
        self.low = x[:, i[0]]

    def whole(self, flips):
        return sum((-u if i in flips else u) * m for i, (u, m) in enumerate(zip(self.vac.u, self.parts))).tocsc()

    def even(self, voxels):
        return np.prod([1 - 2 * (self.states >> v & 1) for v in voxels], axis=0) if voxels else np.ones(len(self.states))

    def after(self, flips, voxels):
        """The lowest state times the evenness of some voxels, divided by how far the rules with some contacts turned over lie above the vacuum."""
        if (flips, voxels) not in self.solved:
            if flips not in self.solved:
                H = (self.whole(flips) - self.vac.E * sp.identity(len(self.states))).tocsr()
                assert eigsh(H, k=1, which="SA", return_eigenvectors=False)[0] > 1e-3
                self.solved[flips] = H
            y, wrong = cg(self.solved[flips], self.even(voxels) * self.low, rtol=1e-13, maxiter=20000)
            assert not wrong
            self.solved[flips, voxels] = y
        return self.solved[flips, voxels]

    def chain(self, left, f2, middle, f1, right):
        return self.after(f2, left) @ (self.even(middle) * self.after(f1, right))


def quiet(V, contacts):
    """Signs of the contacts from which every single one and every two at a voxel cost energy to turn over. It need not be the lowest of all, and it need not look alike everywhere."""
    level = lambda u: Vacuum(V, contacts, [np.array([[-1.0]])] * 4, np.zeros(1), u, V // 2)
    rng = np.random.default_rng(1)
    u, some = np.ones(len(contacts)), [(i,) for i in range(len(contacts))] + [(i, j) for i in range(len(contacts)) for j in range(i) if set(contacts[i][:2]) & set(contacts[j][:2])]
    best, going = level(u).E, True
    while going:
        going = False
        for i in rng.permutation(len(some)):
            w = u.copy()
            w[list(some[i])] *= -1
            e = level(w).E
            if e < best - 1e-9:
                u, best, going = w, e, True
    return level(u)


def main(folder):
    V, contacts = net(2)
    vac = quiet(V, contacts)
    many, (t, w) = Counted(vac), nodes(ends=(0, .08, .3, .8, 1.8, 3.6, 7, 13, 24, 42, 70), each=6)
    ring = next(r for r in rings(V, contacts, 6) if at_home(V, contacts, r))
    on = [v for v, _ in ring]
    around = [next(j for j, (x, y, k) in enumerate(contacts) if {x, y} == {on[i], on[(i + 1) % 6]}) for i in range(6)]
    sets = {"ring": [[events(vac, 1, 0, contacts=[around[first + 2 * j]]) for j in range(3)] for first in (0, 1)],
            "join": [[events(vac, 1, 0, contacts=[0])] + [events(vac, 0, 1, contacts=[], voxels=[v]) for v in contacts[0][:2]]]}
    out = {"voxels": V, "states of the charges": len(many.states), "level": float(vac.E), "gap": float(vac.gap)}
    for name, groups in sets.items():
        off, size, n = 0, 0, 0
        for three in groups:
            for triple in itertools.product(*three):
                if sort_out(triple[0][2] + triple[1][2] + triple[2][2], vac) is None:
                    continue
                for e1, e2, e3 in itertools.permutations(triple):
                    _, turned = sort_out(e3[2] + e2[2] + e1[2], vac)
                    args = once(turned + e3[3]), odd(vac, e1[2] + e2[2]), once(e2[3]), odd(vac, e1[2]), once(e1[3])
                    x, y = vac.chain(*args, t, w), many.chain(*args)
                    off, size, n = max(off, abs(x - y)), max(size, abs(y)), n + 1
        out[name] = {"chains": n, "largest": float(size), "largest difference between the two ways": float(off)}
    return out


if __name__ == "__main__":
    start, folder = time.time(), sys.argv[1]
    out = main(folder)
    os.makedirs(folder, exist_ok=True)
    json.dump(out, open(os.path.join(folder, "second.json"), "w"), indent=1)
    print(json.dumps(out), "%.0f s" % (time.time() - start))
