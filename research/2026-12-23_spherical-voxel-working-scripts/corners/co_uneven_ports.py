"""When would two ports of a crooked corner rather share a channel? (question 157q, section 5 of the result note, added after)

Found by another Claude (thread "Document the key vacuum framings", 27 December, 11:45Z), with a script of its own: for a dear electron two ports that overlap by s lose, for each
of K kinds of particle, s^2 times  (4 K - 1) pull^2 pull'^2 - 2 pull step pull' step' cos(angle between the two seams).  The note had said only the first part.
Here it is tried again another way: the corner's half unit is written out as two states, all levels are exact, at two high prices, and run on to a price without end.

Usage: co_uneven_ports.py term                  one kind on two seams, and two kinds with one seam each, against the formula
       co_uneven_ports.py corners voxels        on the foams of Q2478: corners, in 100, where some two ports would rather share, for some numbers of kinds
A corner and its two seams: ends at different corners commute. An end that crosses turns the half unit by its port's V if the corner held an even number of ends, else by V back.
"""
import itertools
import sys

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh

from co_common import save
from co_uneven import foam

SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


class Corner:
    """The ends at one corner: for each kind an electron up, down and a positron up, down. Any two of them count a minus for their order."""

    def __init__(self, kinds):
        self.kinds, n = kinds, 16 ** kinds
        self.many = np.array([bin(s).count("1") for s in range(n)])
        self.charge = sum(np.array([bin(s >> 4 * k + 2 & 3).count("1") - bin(s >> 4 * k & 3).count("1") for s in range(n)]) for k in range(kinds))
        self.off = []
        for m in range(4 * kinds):
            s = np.flatnonzero(np.arange(n) >> m & 1)
            self.off.append(sp.csr_matrix(([(-1.) ** bin(x & (1 << m) - 1).count("1") for x in s], (s ^ 1 << m, s)), (n, n)))


def turned(corner, op, V):
    """An end that comes or goes, and what it does to the half unit."""
    even = sp.diags(1. - corner.many % 2)
    return sp.kron(op @ even, V) + sp.kron(op @ (sp.identity(len(corner.many)) - even), V.conj().T)


def lowest(ports, pull, step, way, price, kind=(0, 0)):
    """The lowest level of a corner with two seams. ports: four numbers each, squares add up to one. kind: which kind of particle runs on which seam."""
    mid, rim, H = Corner(max(kind) + 1), Corner(1), 0
    for e in range(2):
        V, X = ports[e][0] * np.eye(2) + 1j * np.einsum("c,cst->st", ports[e][1:], SIGMA), pull[e] * np.einsum("c,cst->st", way[e], SIGMA)
        k = 4 * kind[e]

        def both(m, r):
            m, one = turned(mid, m, V), sp.identity(16)
            return sp.kron(sp.kron(m, r if e == 0 else one), one if e == 0 else r)
        T = sum(1j * X[a, b] * (both(mid.off[k + a].T, rim.off[2 + b].T) + both(mid.off[k + 2 + b].T, rim.off[a].T)) for a, b in itertools.product((0, 1), repeat=2))
        T = T - 1j * step[e] * sum(both(mid.off[k + m].T, rim.off[m]) for m in range(4))
        H = H + T + T.conj().T

    def add(a, r):
        return (np.repeat(a, 2)[:, None, None] + r[None, :, None] + r[None, None, :]).ravel()
    keep = np.flatnonzero(add(mid.charge, rim.charge) == 0)
    H = (H + sp.diags(price * add(mid.many, rim.many).astype(float))).tocsr()[keep][:, keep]
    return eigsh(H, k=3, which="SA", return_eigenvectors=False, ncv=40, tol=1e-13).min()


def loses(kinds, pull, step, cosine):
    return (4 * kinds - 1) * (pull[0] * pull[1]) ** 2 - 2 * pull[0] * step[0] * pull[1] * step[1] * cosine


if __name__ == "__main__":
    what, rows = sys.argv[1], []
    if what == "term":
        for draw, kind in itertools.product(range(4), ((0, 0), (0, 1))):
            rng = np.random.default_rng([157, 46, draw])
            pull, step, way = rng.uniform(.5, 1.5, 2), rng.uniform(.3, 1.2, 2), rng.normal(size=(2, 3))
            if draw == 0:                                                             # strong steps, seams that lie close: the formula goes below nought
                pull, step, way = np.array([.6, .7]), np.array([1.5, 1.4]), np.array([[0, 0, 1.], [np.sqrt(.19), 0, .9]])
            way = way / np.linalg.norm(way, axis=1)[:, None]
            a, b = np.linalg.qr(rng.normal(size=(4, 2)))[0].T
            s = rng.uniform(.3, 1)
            port = np.array([a, s * a + np.sqrt(1 - s * s) * b])
            at = [x ** 3 * (lowest(port, pull, step, way, x, kind) - lowest(np.array([a, b]), pull, step, way, x, kind)) for x in (20., 40.)]
            # one kind on both seams: the whole term. One kind on each: only what an unlike end does, four times the pulls' squares
            hand = s * s * (loses(1, pull, step, way[0] @ way[1]) if kind == (0, 0) else 4 * (pull[0] * pull[1]) ** 2)
            rows.append(dict(draw=draw, kinds=len(set(kind)), overlap=s, cosine=way[0] @ way[1], levels=at, run_on=(4 * at[1] - at[0]) / 3, hand=hand))
            print({k: np.round(v, 5).tolist() if k not in ("draw", "kinds") else v for k, v in rows[-1].items()}, flush=True)
        save("uneven_ports_term.json", rows)
    elif what == "corners":
        for kind, tie in itertools.product(("evened", "fell"), ("area", "length")):
            net, (step, pull, _), _ = foam(kind, int(sys.argv[2]), 7, tie)
            legs = [[] for _ in range(net.n)]
            for e, (a, b) in enumerate(net.seams):
                n = np.array(net.way[e]) / np.linalg.norm(net.way[e])
                legs[a].append((pull[e], step[e], n)), legs[b].append((pull[e], step[e], -n))
            rare = {K: [min(loses(K, (p[0], q[0]), (p[1], q[1]), p[2] @ q[2]) / (p[0] * q[0]) ** 2 for p, q in itertools.combinations(x, 2)) for x in legs] for K in (1, 2, 3, 12, 24)}
            rows.append(dict(kind=kind, tie=tie, corners=len(rare[1]), below={K: 100 * float(np.mean(np.array(v) < 0)) for K, v in rare.items()}, least=float(min(rare[1]))))
            print(rows[-1], flush=True)
        save(f"uneven_ports_corners_{sys.argv[2]}.json", rows)
