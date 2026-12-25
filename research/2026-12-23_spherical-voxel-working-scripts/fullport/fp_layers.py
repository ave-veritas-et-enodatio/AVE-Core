"""The four-port net worked exactly, layer after layer, with at most one line on each contact. Usage: fp_layers.py <voxels in a layer: 1, 2 or 4> <nodes: 1 or 0> <flow, as 1,0,0,0> <weights, as 0.5,0.6>
Appends to layers_<voxels>_<nodes>_<flow>.json.

Lengths in a quarter of the cell. Layer k lies at height k, its voxels on the lattice of (2,2) and (2,-2). A voxel at r is joined to the voxels at r + s and r - s one layer up,
with s = (1,1) from even layers and (1,-1) from odd ones. A cut between two layers crosses two contacts for each voxel. Contact 2v belongs to voxel v and the sign -, 2v+1 to the sign +,
seen from the voxel above the cut. A contact is 0 (nothing), 1 to 4 (a line of that strand going up) or 5 to 8 (going down). Only cuts with the flow asked for are kept,
up to whole nodes (one line of every strand)."""
import json, os, sys, time
import numpy as np
from scipy.sparse import csr_matrix

HERE = os.path.dirname(os.path.abspath(__file__))
SIDES = {1: ((2, 2), (2, -2)), 2: ((4, 0), (0, 4)), 4: ((4, 4), (4, -4))}
UP = np.zeros((9, 4), int)
for i in range(4):
    UP[1 + i, i], UP[5 + i, i] = 1, -1


def places(n):
    """The voxels of one layer, and the way to find the voxel at a place given up to the block's sides."""
    P = np.array(SIDES[n]).T
    inside = lambda r: tuple(np.rint(np.array(r) - P @ np.floor(np.linalg.solve(P, np.array(r)) + 1e-9)).astype(int))
    spots = sorted({inside((2 * a + 2 * b, 2 * a - 2 * b)) for a in range(-4, 5) for b in range(-4, 5)})
    assert len(spots) == n
    return spots, inside


def carry(n, k, offset):
    """Where each contact above layer k stands in the order of the next cut: contact c of the next cut is contact carry[c] of this layer's upward list (2v for r - s, 2v+1 for r + s)."""
    spots, inside = places(n)
    s = np.array((1, 1) if k % 2 == 0 else (1, -1))
    above = offset + s                                       # the next layer's lattice is shifted by s
    out = []
    for r in spots:                                          # voxel v of the next layer stands at r + above
        for sign in (-1, 1):                                 # its contact down to r + above + sign*s, which is that voxel's contact up by -sign
            low = inside(np.array(r) + above + sign * s - offset)
            out.append(2 * spots.index(low) + (0 if -sign == -1 else 1))
    assert sorted(out) == list(range(2 * n))
    return out, above


class Cut:
    """All states of a cut with a given flow, and what one voxel does to them."""

    def __init__(self, n, nodes, flow):
        self.n, self.m = n, 2 * n
        half = self.m // 2 if n > 1 else self.m              # the list is put together from two halves
        self.power = 9 ** np.arange(self.m, dtype=np.int64)
        codes = self.listed(self.m, flow, nodes)
        self.codes = np.sort(codes)
        self.look = np.full(9 ** self.m, -1, np.int32)
        self.look[self.codes] = np.arange(len(self.codes), dtype=np.int32)
        self.digits = np.stack([(self.codes // p % 9).astype(np.int8) for p in self.power])
        self.taken = (self.digits > 0).sum(0)
        self.nodes = nodes

    @staticmethod
    def listed(m, flow, nodes):
        """Codes of all fillings of m contacts whose flow up is the one asked for, up to whole nodes if they are allowed. Built contact by contact, dropping what can no longer come right."""
        goals = np.array([np.array(flow) + (j if nodes else 0) for j in (range(-m, m + 1) if nodes else [0])])
        code, f = np.zeros(1, np.int64), np.zeros((1, 4), np.int8)
        for c in range(m):
            code = (code[None, :] + np.arange(9, dtype=np.int64)[:, None] * 9 ** c).ravel()
            f = (f[None, :, :] + UP[:, None, :].astype(np.int8)).reshape(-1, 4)
            left = m - 1 - c
            ok = np.zeros(len(code), bool)
            for g in goals:
                ok |= np.abs(g - f).sum(1) <= left
            code, f = code[ok], f[ok]
        return code

    def voxel(self, v, weight_of_node=1.0):
        """What voxel v does: its two contacts below are replaced by two above. As a sparse table over the cut's states."""
        a, b = 2 * v, 2 * v + 1
        pair = self.digits[a].astype(int) + 9 * self.digits[b]
        rows, cols, vals = [], [], []
        for p in range(81):
            here = np.flatnonzero(pair == p)
            if not len(here):
                continue
            low = UP[p % 9] + UP[p // 9]
            for q in range(81):
                d = UP[q % 9] + UP[q // 9] - low
                node = self.nodes and (np.all(d == 1) or np.all(d == -1))
                if np.any(d) and not node:
                    continue
                new = self.look[self.codes[here] + (q % 9 - p % 9) * self.power[a] + (q // 9 - p // 9) * self.power[b]]
                assert new.min() >= 0
                rows.append(new); cols.append(here.astype(np.int32)); vals.append(np.full(len(here), weight_of_node if node else 1.0))
        size = len(self.codes)
        return csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(size, size))

    def turn(self, order):
        """Index list that puts the contacts of the upward list into the order of the next cut."""
        new = sum(self.digits[order[c]].astype(np.int64) * self.power[c] for c in range(self.m))
        back = np.empty(len(self.codes), np.int64)
        back[self.look[new]] = np.arange(len(self.codes))
        return back


def factor(cut, tables, turns, x, start=None, tol=1e-11, most=400):
    """The largest factor by which the sum over all pictures grows for each layer, and the steady state itself."""
    w = float(x) ** cut.taken
    v = np.ones(len(cut.codes)) if start is None else start
    v = v / np.linalg.norm(v)
    old = None
    for rounds in range(most):
        grown = 1.0
        for k in range(4):
            for t in tables:
                v = t @ v
            v = (v * w)[turns[k]]
            size = np.linalg.norm(v)
            grown *= size
            v /= size
        if old is not None and abs(grown / old - 1) < tol:
            break
        old = grown
    return grown ** .25, v, rounds + 1


def prepare(n, nodes, flow, weight_of_node=1.0):
    cut = Cut(n, nodes, flow)
    tables = [cut.voxel(v, weight_of_node) for v in range(n)]
    turns, offset = [], np.array((0, 0))
    for k in range(4):
        order, offset = carry(n, k, offset)
        turns.append(cut.turn(order))
    assert all(int(o) % 2 == 0 for o in offset)
    return cut, tables, turns


if __name__ == "__main__":
    n, nodes, flow = int(sys.argv[1]), sys.argv[2] == "1", tuple(int(f) for f in sys.argv[3].split(","))
    begun = time.time()
    cut, tables, turns = prepare(n, nodes, flow)
    name = os.path.join(HERE, "layers_%d_%s_%s.json" % (n, sys.argv[2], sys.argv[3].replace(",", "_")))
    done = json.load(open(name)) if os.path.exists(name) else {"voxels in a layer": n, "nodes": nodes, "flow": flow, "states of a cut": len(cut.codes), "factor": {}}
    v = None
    for x in sys.argv[4].split(","):
        lam, v, rounds = factor(cut, tables, turns, float(x), v)
        done["factor"][x] = lam
        print(n, nodes, flow, "x", x, "states", len(cut.codes), "factor %.12f" % lam, "rounds", rounds, "%.0f s" % (time.time() - begun), flush=True)
        json.dump(done, open(name, "w"), indent=1)
