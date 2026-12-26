"""An exchange that turns the whirl, at one corner of a foam: are spin up and spin down still two states alike?

By a change of names every such exchange sends one kind of end, P in wire 1, to one kind of end in wire 2. Up in wire 1 and down in wire 2 are then
the same end seen from two sides, and only the lines that its gyrators lay can tell them apart: from the seat voxel in wire 1 round a seam to the seat
voxel in wire 2, the one way round or the other. A film run backwards trades the two ways.
Here the lines of one corner are counted whole: four voxels, two wires, twelve links from (i, 1) to (j, 2), and a ring of six links for each seam,
once for both wires since three swaps make one. Energy in hops: 4 pi push n^2 / store for n lines on a link; a seam's coil moves one line round its ring
with half of hold / (4 pi push). Stores and holds are those of real corners, from Kelvin's foam and from foams without order."""
import itertools
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

import sw_common as sw

te = sw.te
LINKS = [(i, j) for i in range(4) for j in range(4) if i != j]
AT = {l: a for a, l in enumerate(LINKS)}


def path(nodes):
    """Lines on the twelve links for a walk over (voxel, wire)."""
    e = np.zeros(12, int)
    for (a, u), (b, v) in zip(nodes[:-1], nodes[1:]):
        assert a != b and u != v
        e[AT[(a, b) if u == 1 else (b, a)]] += 1 if u == 1 else -1
    return e


def ring(i, j, k):
    return path([(i, 1), (j, 2), (k, 1), (i, 2), (j, 1), (k, 2), (i, 1)])


RINGS = np.array([ring(*t) for t in te.TRIPLES])
FILM = np.array([[1 if (a, b) == (d, c) else 0 for c, d in LINKS] for a, b in LINKS])   # the film trades the wires on every link


def levels(start, store, hold, push, count=4, room=200.):
    """The lowest levels of the lines that go over into `start` by moves round the seams, in hops."""
    cost = 4 * np.pi * push / store
    size = lambda e: float(cost @ (e * e))
    have, todo, low = {tuple(start): 0}, [start], size(start)
    move = hold / (4 * np.pi * push) / 2
    limit = low + max(room * cost.min(), 14 * move.sum())
    rows, cols, vals = [], [], []
    while todo:
        e = todo.pop()
        a = have[tuple(e)]
        for r, m in zip(RINGS, move):
            f = e + r
            for g in (f, e - r):
                if size(g) < limit and tuple(g) not in have:
                    have[tuple(g)] = len(have)
                    todo.append(g)
            b = have.get(tuple(f))
            if b is not None:
                rows += [a, b]
                cols += [b, a]
                vals += [-m, -m]
    keys = np.array(list(have))
    H = sp.coo_matrix((vals, (rows, cols)), shape=(len(keys),) * 2).tocsr() + sp.diags((keys ** 2) @ cost)
    w = np.linalg.eigvalsh(H.toarray()) if len(keys) < 400 else np.sort(spla.eigsh(H, k=count, which="SA", tol=1e-11)[0])
    return w[:count], len(keys)


def corners():
    """Stores of the twelve links and holds of the four seams, for all corners of three foams."""
    for name, foam in [("Kelvin", te.Foam(*te.kelvin(3)))] + [("without order %d" % s, te.Foam(*te.evened(64, s))) for s in (0, 1)]:
        store = np.stack([foam.store[foam.walls[:, [te.PAIRS.index((min(l), max(l))) for l in LINKS][a]]] for a in range(12)], 1)
        yield name, store, foam.coil[foam.seams]


def main():
    assert np.linalg.matrix_rank(RINGS) == 3
    one, two = path([(0, 1), (1, 2), (2, 1), (0, 2)]), path([(0, 1), (2, 2), (1, 1), (0, 2)])
    which = te.TRIPLES.index((0, 1, 2))
    assert (one - two == RINGS[which]).all() and (FILM @ one == two).all()          # the film trades the two ways, and the seam's coil joins them
    assert all((np.abs(FILM @ r) == np.abs(r)).all() for r in RINGS)
    wires_apart = lambda e: [e[AT[a, b]] + e[AT[b, a]] for a, b in te.PAIRS]
    assert not any(any(wires_apart(r)) for r in RINGS) and wires_apart(one) == wires_apart(two)
    print("lines of the two ways", one, two)
    out = {}
    for name, store, hold in corners():
        good = (store.min(1) > .02)                                                 # a wall next to nothing holds no line
        store, hold = store[good], hold[good]
        pick = [0] if name == "Kelvin" else np.random.default_rng(3).choice(len(store), 40, replace=False)
        print(name, "corners", len(pick), "store of a wall %.2f to %.2f, hold of a seam %.2f to %.2f" % (store[pick].min(), store[pick].max(), hold[pick].min(), hold[pick].max()))
        for push in (.035, .14, .3, .5, .8, 1.5):
            apart, misses, used = [], 0., 0
            for c in pick:
                w, n = levels(one, store[c], hold[c], push)
                apart.append(w[1] - w[0])
                used = max(used, n)
                misses = max(misses, abs(levels(two, store[c], hold[c], push)[0][0] - w[0]))
            row = {"hops": [min(apart), float(np.median(apart)), max(apart)], "J at 3.5e-29 m": [float(v) * sw.HOP for v in (min(apart), np.median(apart), max(apart))],
                   "started the other way round, miss": misses, "line patterns": used}
            out["%s, push %.3f" % (name, push)] = row
            print("    push %.3f: the lowest state is single, the next lies %.4f to %.4f hops up (middle %.4f, %.0f J); the other way round gives the same, miss %.0e; patterns %d"
                  % (push, *[row["hops"][i] for i in (0, 2, 1)], row["J at 3.5e-29 m"][1], misses, used), flush=True)
    sw.save("corner.json", out)


if __name__ == "__main__":
    main()
