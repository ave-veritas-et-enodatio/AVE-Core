"""Wave-vector form of the one-number-per-contact medium on the srs net.
Independent builder: repeating cell of 4 spheres, 6 contacts, 6 ten-rings, 4 cells.
Positions and joins are read from the corpus's net (L = 3 block); everything else is rebuilt.
Static linear algebra only."""
import itertools, json
import numpy as np
from corpus_loader import build_srs_net

A_CUBE = 2.0 * np.sqrt(2.0)          # cube side in units of the sphere diameter d
PRIM = 0.5 * A_CUBE * np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]], float)   # body-centred translations
PINV = np.linalg.inv(PRIM)

def lattice_coords(v):
    """integer coordinates of a translation in the body-centred basis, or None"""
    c = v @ PINV
    r = np.round(c)
    return tuple(int(x) for x in r) if np.abs(c - r).max() < 1e-6 else None

class Cell:
    def __init__(self):
        net = build_srs_net(L=3)
        box = net.box
        pos = net.pos
        # basis: 4 spheres, no two related by a body-centred translation
        basis = []
        for i in range(net.n_nodes):
            if all(lattice_coords(pos[i] - pos[j]) is None for j in basis):
                if all(lattice_coords(pos[i] - pos[j] - box * np.round((pos[i] - pos[j]) / box)) is None for j in basis):
                    basis.append(i)
            if len(basis) == 4: break
        self.bpos = pos[basis].copy()
        # joins of each basis sphere: (beta, T)
        self.nb = []
        for a, i in enumerate(basis):
            lst = []
            for p, j in enumerate(net.neighbors[i]):
                dl = pos[j] - pos[i]; dl -= box * np.round(dl / box)
                tgt = self.bpos[a] + dl
                found = None
                for b in range(4):
                    T = lattice_coords(tgt - self.bpos[b])
                    if T is not None: found = (b, T); break
                assert found is not None
                lst.append(found)
            self.nb.append(lst)
        # canonical contacts: (a, b, T) once each
        self.edges = []
        self.eidx = {}
        for a in range(4):
            for (b, T) in self.nb[a]:
                rev = (b, a, tuple(-t for t in T))
                if rev in self.eidx: continue
                if (a, b, T) not in self.eidx:
                    self.eidx[(a, b, T)] = len(self.edges); self.edges.append((a, b, T))
        assert len(self.edges) == 6
        self.evec = np.array([self.bpos[b] + np.array(T) @ PRIM - self.bpos[a] for (a, b, T) in self.edges])
        self.emid = np.array([self.bpos[a] + 0.5 * v for (a, b, T), v in zip(self.edges, self.evec)])
        self._rings()
        self._cells()

    def step(self, a, Ta, b, Tb):
        """directed step (a,Ta)->(b,Tb): (contact index, sign, translation R of the contact)"""
        T = tuple(y - x for x, y in zip(Ta, Tb))
        if (a, b, T) in self.eidx:
            return self.eidx[(a, b, T)], +1, Ta
        return self.eidx[(b, a, tuple(-t for t in T))], -1, Tb

    def _rings(self):
        found = {}
        def dfs(path):
            a, Ta = path[-1]
            if len(path) == 10:
                for (b, T) in self.nb[a]:
                    if (b, tuple(x + y for x, y in zip(Ta, T))) == path[0]:
                        steps = []
                        cyc = path + [path[0]]
                        for (p, q) in zip(cyc[:-1], cyc[1:]):
                            steps.append(self.step(p[0], p[1], q[0], q[1]))
                        key_edges = sorted((e, R) for (e, s, R) in steps)
                        # canonical up to translation: shift so the smallest translation is zero
                        R0 = min(R for (e, R) in key_edges)
                        key = tuple(sorted((e, tuple(x - y for x, y in zip(R, R0))) for (e, R) in key_edges))
                        if key not in found:
                            found[key] = [(e, s, tuple(x - y for x, y in zip(R, R0))) for (e, s, R) in steps]
                return
            for (b, T) in self.nb[a]:
                nxt = (b, tuple(x + y for x, y in zip(Ta, T)))
                if nxt in path: continue
                path.append(nxt); dfs(path); path.pop()
        for a in range(4):
            dfs([(a, (0, 0, 0))])
        self.rings = list(found.values())
        self.ring_keys = list(found.keys())

    def _cells(self):
        """cells: three rings whose contacts cancel; found in absolute labels"""
        # absolute ring instances near the origin
        shifts = list(itertools.product(range(-3, 4), repeat=3))
        inst = {}
        for f, key in enumerate(self.ring_keys):
            for S in shifts:
                es = frozenset((e, tuple(x + y for x, y in zip(R, S))) for (e, R) in key)
                inst[es] = (f, S)
        cells = {}
        base = [frozenset(key) for key in self.ring_keys]
        by_edge = {}
        for es, lab in inst.items():
            for x in es: by_edge.setdefault(x, []).append(es)
        for f, es in enumerate(base):
            for other in set(o for x in es for o in by_edge[x]):
                if other == es: continue
                sym = es ^ other
                if sym in inst and len(sym) == 10:
                    trip = [(f, (0, 0, 0)), inst[other], inst[sym]]
                    S0 = min(S for (_, S) in trip)
                    key = tuple(sorted((g, tuple(x - y for x, y in zip(S, S0))) for (g, S) in trip))
                    cells[key] = True
        self.cells = list(cells.keys())

    # ---- matrices at wave vector k (Cartesian, units 1/d) ----
    def ph(self, k, T):
        return np.exp(1j * (k @ (np.array(T) @ PRIM)))

    def d0(self, k):
        M = np.zeros((6, 4), complex)
        for e, (a, b, T) in enumerate(self.edges):
            M[e, b] += self.ph(k, T); M[e, a] -= 1.0
        return M

    def d1(self, k):
        M = np.zeros((len(self.rings), 6), complex)
        for f, steps in enumerate(self.rings):
            for (e, s, R) in steps:
                M[f, e] += s * self.ph(k, R)
        return M

    def d2(self, k):
        """cells x rings; signs fixed so that d2 d1 = 0"""
        M = np.zeros((len(self.cells), len(self.rings)), complex)
        d1 = self.d1(k)
        for c, trip in enumerate(self.cells):
            rows = [d1[g] * self.ph(k, S) for (g, S) in trip]
            ok = False
            for s1, s2 in itertools.product((1, -1), repeat=2):
                if np.abs(rows[0] + s1 * rows[1] + s2 * rows[2]).max() < 1e-9:
                    sg = (1, s1, s2); ok = True; break
            assert ok, "cell does not close"
            for (g, S), s in zip(trip, sg):
                M[c, g] += s * self.ph(k, S)
        return M

if __name__ == "__main__":
    C = Cell()
    out = {"contacts": len(C.edges), "rings": len(C.rings), "cells": len(C.cells)}
    rng = np.random.default_rng(1)
    w1 = w2 = 0.0
    for _ in range(200):
        k = rng.uniform(-3, 3, 3)
        w1 = max(w1, np.abs(C.d1(k) @ C.d0(k)).max()); w2 = max(w2, np.abs(C.d2(k) @ C.d1(k)).max())
    out["max_abs_rings_of_zero_mark_shift"] = float(w1); out["max_abs_cells_of_ring_sums"] = float(w2)
    out["contact_lengths"] = [float(np.linalg.norm(v)) for v in C.evec]
    print(json.dumps(out))
