"""Places, steps and cuts for the end of a line with two wires on a foam.

Used by the other jo_ scripts. A place is a voxel and one of its corners: the line's end sits in the voxel, its partner's end at the
corner. Lengths are in mean distances d of neighbors, strengths in hops, phases in radians. The pointer of a place runs from the line's
end to the partner's end. On a step the end picks up half the solid angle that its pointer sweeps; in wire 2 the same with the other sign.
"""
import os
import sys
from pathlib import Path

import numpy as np
import scipy.sparse as sp

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("AVE_SCRIPTS", HERE.parent))
sys.path[:0] = [str(ROOT / "twoends"), str(ROOT / "flowing_net")]
os.environ.setdefault("TE_OUT", str(Path(os.environ.get("JO_OUT", HERE / "out"))))
import te_common as te          # noqa: E402  (the foams of section 9CN: voxels, walls, seams, corners)

save = te.save
PAULI = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
FLIP = np.array([[0, 1], [-1, 0]])                      # i sigma_y: the lean that points the other way


def spinor(x):
    """The state that points along x."""
    z = np.stack([1 + x[..., 2], x[..., 0] + 1j * x[..., 1]], -1).astype(complex)
    south = np.abs(1 + x[..., 2]) < 1e-9
    z[south] = [0, 1]
    return z / np.linalg.norm(z, axis=-1, keepdims=True)


def other(z):
    """The state that points the opposite way."""
    return z.conj() @ FLIP.T


def over(a, b):
    """<a|b>"""
    return (a.conj() * b).sum(-1)


def phase(c):
    return c / np.abs(c)


def outer(a, b):
    """|a><b|"""
    return a[..., :, None] * b.conj()[..., None, :]


class Places:
    """All places of a foam, all steps between them and all cuts."""

    def __init__(self, foam):
        self.foam = foam
        n = 4 * foam.nc
        self.voxel = foam.voxels.ravel()
        point = -foam.around.reshape(-1, 3)
        self.far = np.linalg.norm(point, axis=1)
        self.x = point / self.far[:, None]
        self.z = spinor(self.x)
        self.n = n
        c = np.arange(foam.nc)
        # the line's end crosses a wall, the partner's end stays at the corner
        fr, to, wall = [], [], []
        for k, (i, j) in enumerate(te.PAIRS):
            for a, b in ((i, j), (j, i)):
                fr.append(4 * c + a)
                to.append(4 * c + b)
                wall.append(foam.walls[:, k])
        self.wf, self.wt, self.ww = map(np.concatenate, (fr, to, wall))
        self.wd = (point[self.wf] - point[self.wt])                 # the way of the line's end
        # the partner's end runs along a seam, the line's end stays in its voxel
        ends = te.seam_ends(foam)
        slot = {}
        for f in range(4):
            for cc in c:
                slot[cc, foam.seams[cc, f]] = te.TRIPLES[f]
        A = np.empty((foam.ns, 3), int)
        B = np.empty((foam.ns, 3), int)
        for f, (p, q) in enumerate(ends):
            sp_, sq = slot[p, f], slot[q, f]
            vp, vq = foam.voxels[p, list(sp_)], foam.voxels[q, list(sq)]
            where = {v: i for v, i in zip(vq, sq)}
            assert len(where) == 3
            A[f] = [4 * p + i for i in sp_]
            B[f] = [4 * q + where[v] for v in vp]
        self.seam_places = np.stack([A, B], 1)                      # seams x two corners x three voxels
        way = point[B] - point[A]
        assert np.abs(way - way[:, :1]).max() < 1e-8                # the three voxels lie at the same places seen from both corners
        self.sf, self.st = np.r_[A.ravel(), B.ravel()], np.r_[B.ravel(), A.ravel()]
        # cuts: plus end at (w, c'), minus end at (v, c), with c to c' a seam of the wall between v and w
        rows = []
        for i in range(3):
            for j in range(3):
                if i != j:
                    for P, Q in ((A, B), (B, A)):
                        rows.append(np.stack([Q[:, j], Q[:, i], P[:, j], P[:, i]], 1))     # a = (w,c'), b = (v,c'), g = (w,c), h = (v,c)
        self.cut = np.concatenate(rows)
        a, b, g, h = self.cut.T
        self.cd = point[h] - point[g]                               # from the voxel of the minus end to that of the plus end
        key = {(4 * cc + p, 4 * cc + q): foam.walls[cc, k] for k, (p, q) in enumerate(te.PAIRS) for cc in c}
        key.update({(q, p): w for (p, q), w in key.items()})
        self.cw = np.array([key[p, q] for p, q in zip(h, g)])

    # ---- what a step does, wire 1; wire 2 has the conjugate

    def walk(self, f, t):
        return phase(over(self.z[t], self.z[f]))

    def change(self, f, t):
        """From wire 1 to wire 2: the only one that is alike in all directions."""
        return phase(over(other(self.z[t]), self.z[f]))

    def cuts(self):
        """Phases of a cut in wire 1: the partner line first, and the line first."""
        a, b, g, h = (self.z[i] for i in self.cut.T)
        one = phase(over(a, b)) * phase(over(b, other(g))) * phase(over(h, g))
        two = -phase(over(a, g)) * phase(over(g, other(b))) * phase(over(h, b))
        return one, two

    def table(self, price, walk=(1., 1.), tie=(1., 1.), cut=1., minus=-1, wires=(1, 2)):
        """The one table for plus ends and holes of minus ends, as a list of rows, columns, entries and ways.

        walk, tie: strengths of steps across walls and along seams; minus: the sign with which minus ends change wires.
        Order: plus ends in wire 1, in wire 2, then holes in wire 1, in wire 2.
        """
        n = self.n
        R, C, V, D = [], [], [], []

        def put(r, c, v, d):
            R.append(r)
            C.append(c)
            V.append(v)
            D.append(d)

        nil = np.zeros((n, 3))
        i = np.arange(n)
        for m in range(4):
            put(m * n + i, m * n + i, np.full(n, price * (1 if m < 2 else -1), complex), nil)
        for f, t, d, s, u in ((self.wf, self.wt, self.wd, walk[0], tie[0]), (self.sf, self.st, np.zeros((len(self.sf), 3)), walk[1], tie[1])):
            w = -s * self.walk(f, t)
            k = -u * self.change(f, t)
            put(t, f, w, d)                                         # plus ends walk
            put(n + t, n + f, w.conj(), d)
            put(2 * n + t, 2 * n + f, -w.conj(), d)                 # holes: minus the turned-round table
            put(3 * n + t, 3 * n + f, -w, d)
            put(n + t, f, k, d)                                     # plus ends change wires
            put(f, n + t, k.conj(), -d)
            put(2 * n + f, 3 * n + t, -minus * k, -d)               # holes the same, turned round
            put(3 * n + t, 2 * n + f, -minus * k.conj(), d)
        one, two = self.cuts()
        A = cut * (one + two) / 2
        a, h = self.cut[:, 0], self.cut[:, 3]
        put(a, 2 * n + h, A, self.cd)
        put(2 * n + h, a, A.conj(), -self.cd)
        put(n + a, 3 * n + h, A.conj(), self.cd)
        put(3 * n + h, n + a, A, -self.cd)
        R, C, V, D = map(np.concatenate, (R, C, V, D))
        if wires != (1, 2):                                         # one wire alone
            keep = np.concatenate([(w - 1) * n + i for w in wires] + [(w + 1) * n + i for w in wires])
            new = np.full(4 * n, -1)
            new[keep] = np.arange(len(keep))
            ok = (new[R] >= 0) & (new[C] >= 0)
            R, C, V, D = new[R[ok]], new[C[ok]], V[ok], D[ok]
        return Table(R, C, V, D, 2 * n * len(wires))


class Table:
    def __init__(self, R, C, V, D, n):
        self.R, self.C, self.V, self.D, self.n = R, C, V, D, n

    def at(self, k=(0., 0., 0.), along=None, dense=True):
        """The table for waves of wave number k, or its slope along one direction."""
        v = self.V * np.exp(-1j * (self.D @ np.asarray(k, float)))
        if along is not None:
            v = -1j * (self.D @ np.eye(3)[along]) * v if np.isscalar(along) else -1j * (self.D @ along) * v
        m = sp.csr_matrix((v, (self.R, self.C)), shape=(self.n, self.n))
        return m.toarray() if dense else m


def one_voxel(foam, places):
    """Kelvin's foam folded to one voxel: a place is then one of 24 pointers. Returns the 24 pointers and a map of places."""
    key = {}
    name = np.empty(places.n, int)
    for p, x in enumerate(np.round(places.x * places.far[:, None], 6) + 0.0):
        name[p] = key.setdefault(tuple(x), len(key))
    return np.array(list(key)), name


def fold(table, name, m, copies):
    """A table on a big box of equal voxels as the same table on one of them."""
    n = len(name)
    block = table.n // n
    nm = np.concatenate([name + b * m for b in range(block)])
    R, C = nm[table.R], nm[table.C]
    key = np.round(np.c_[R, C, table.D], 6)
    _, first, count = np.unique(key, axis=0, return_index=True, return_counts=True)
    # several entries of one kind from one place (none here but the price) would add up
    out = {}
    for r, c, v, d in zip(R, C, table.V, table.D):
        k = (r, c) + tuple(np.round(d, 6) + 0.0)
        out[k] = out.get(k, 0) + v / copies
    ks = np.array([k for k in out])
    return Table(ks[:, 0].astype(int), ks[:, 1].astype(int), np.array(list(out.values())), ks[:, 2:].astype(float), block * m)


def swap_all(n, minus):
    """Film and the exchange of plus and minus together: a table S with S H S = -H."""
    # film: wire 1 to 2, wire 2 to minus 1. Plus to hole in the same wire, with the sign 'minus' in wire 2.
    I = np.eye(n)
    film = np.kron(np.eye(2), np.kron(np.array([[0, -1], [1, 0]]), I))
    exch = np.kron(np.array([[0, 1], [1, 0]]), np.kron(np.diag([1, minus]), I))
    S = film @ exch
    if np.abs(S @ S + np.eye(4 * n)).max() < 1e-12:
        S = 1j * S
    assert np.abs(S @ S - np.eye(4 * n)).max() < 1e-12
    return S


class Sides:
    """The two sides of S, place by place, so that the table falls into two halves that only see each other."""

    def __init__(self, n, minus):
        s = swap_all(1, minus)
        e, v = np.linalg.eigh(s)
        self.plus = sp.kron(sp.csr_matrix(v[:, e > 0]), sp.eye(n), format="csr")
        self.minus = sp.kron(sp.csr_matrix(v[:, e < 0]), sp.eye(n), format="csr")

    def q(self, H):
        return self.plus.conj().T @ H @ self.minus


def index(table, sides, ks, volume, small=False):
    """The winding number of q over all waves: how many light electrons, counted with a sign."""
    out = 0.
    kind = np.complex64 if small else complex
    for k in ks:
        q = sides.q(table.at(k, dense=False)).toarray().astype(kind)
        inv = np.linalg.inv(q)
        A = [np.asarray(inv @ sides.q(table.at(k, along=a, dense=False)).astype(kind)) for a in range(3)]
        c = A[1] @ A[2] - A[2] @ A[1]
        out += (A[0] * c.T).sum().real
    return out * volume / len(ks) / (8 * np.pi ** 2)
