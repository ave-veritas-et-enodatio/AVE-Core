"""Shared definitions for the step on four ports against three ports and the voxel's inside. Used by the other scripts of this folder.
Loads the nets and the search for meetings from hands_tests.py (its definitions only). Lengths in sphere diameters d, hop = 1."""
import sys, json, itertools, time
import numpy as np
CP, HT = sys.argv[1:3]
_keep = list(sys.argv); sys.argv = [sys.argv[0], CP, "unused"]
exec(compile(open(HT).read().split("# ------------------------------------------------------------------ build")[0], "hands_definitions", "exec"), globals())
sys.argv = _keep; nets = build_nets(); SG = [SX, SY, SZ]
def spin(n, t): return np.cos(t / 2) * I2 - 1j * np.sin(t / 2) * sum(n[i] * SG[i] for i in range(3))

def solve2(A, b):
    """one solution over two-valued numbers of A x = b, or None"""
    R, Tm, piv = gf2_reduce(np.hstack([A, b[:, None]]).astype(np.uint8)); n = A.shape[1]
    if n in piv: return None
    x = np.zeros(n, np.uint8)
    for r, c in enumerate(piv): x[c] = R[r, n]
    return x
def rank2(A): return len(gf2_reduce(A.astype(np.uint8))[2])

class Contacts:
    """a net with its contacts numbered as seen from each sphere: ports[s] = [(contact, translation of its first end, direction out)]"""
    def __init__(self, net):
        self.net = net; self.m = len(net.edges); self.ports = []
        for s in range(net.n):
            P = []
            for (b, T, v) in net.nb[s]:
                e, R, sg = net.edge_of(s, (0, 0, 0), b, T); P.append((e, R, np.array(v)))
            self.ports.append(P)
        self.passes = [(s, i, j) for s in range(net.n) for i in range(len(self.ports[s])) for j in range(i + 1, len(self.ports[s]))]
        self.pidx = {p: q for q, p in enumerate(self.passes)}
    def matrix(self, U):
        """hop from contact to contact through a sphere; U(s, i, j) = matrix for going in at port i and out at port j"""
        d = U(0, 0, 1).shape[0]; rows, cols, amps, tv = [], [], [], []
        for s in range(self.net.n):
            for i, (e1, R1, v1) in enumerate(self.ports[s]):
                for j, (e2, R2, v2) in enumerate(self.ports[s]):
                    if i == j: continue
                    u = U(s, i, j); T = (np.array(R1) - np.array(R2)) @ self.net.A        # row = out, column = in; phase exp(i k (in - out))
                    for a in range(d):
                        for b in range(d): rows.append(d * e2 + a); cols.append(d * e1 + b); amps.append(u[a, b]); tv.append(T)
        rows, cols, amps, tv = map(np.array, (rows, cols, amps, tv)); N = d * self.m
        def M(k):
            m = np.zeros((N, N), complex); np.add.at(m, (rows, cols), amps * np.exp(1j * (tv @ k))); return m
        return M

def wrap(net, offs, s, R):
    r = tuple(int(x) % 2 for x in R); return offs.index(r) * net.n + s, tuple((int(x) - y) // 2 for x, y in zip(R, r))
def cells_srs(net, rings):
    """cells of our net: three ten-rings whose contacts cancel in pairs. Returns (three (ring kind, shift), two parting spheres)"""
    key = {}
    for q, ring in enumerate(rings):
        for r0 in itertools.product(range(-4, 5), repeat=3):
            cyc = [(s, tuple(x + y for x, y in zip(R, r0))) for s, R in ring]
            key[(q, r0)] = (frozenset(cyc), frozenset(frozenset(p) for p in zip(cyc, cyc[1:] + cyc[:1])))
    out_ = {}
    base = [(q, (0, 0, 0)) for q in range(len(rings))]
    for a in base:
        Ea = key[a][1]; near = [k for k in key if k != a and len(Ea & key[k][1]) >= 1]
        for b, c in itertools.combinations(near, 2):
            if Ea ^ key[b][1] == key[c][1]:
                part = key[a][0] & key[b][0] & key[c][0]; mn = min(v[1] for v in part)
                tri = frozenset((q, tuple(x - y for x, y in zip(r, mn))) for q, r in (a, b, c))
                if tri not in out_: out_[tri] = sorted((s, tuple(x - y for x, y in zip(R, mn))) for s, R in part)
    return out_
