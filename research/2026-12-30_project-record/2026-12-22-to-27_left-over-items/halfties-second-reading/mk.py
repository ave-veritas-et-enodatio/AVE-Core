"""My own check of "ties inside a voxel make the minus" (test note Q1854 to Q1862), written from its words only.
A voxel's lit ports each hold a half; the voxel stays in the lowest level of -sum w_ab |K_ab><K_ab|. A ring move changes over the three walls
of a seam, a step carries a charge over a wall and changes that wall over. A wall that lights brings its two halves tied across it."""
import itertools, sys
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh

EPS = np.array([[0, 1], [-1, 0]], float)
SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def piece(name):
    """Voxels of Kelvin's foam as points of the bcc net; walls join nearest and next nearest points."""
    c = {"4": [(0, 0, 0), (2, 0, 0), (1, 1, 1), (1, 1, -1)],
         "5": [(0, 0, 0), (2, 0, 0), (1, 1, 1), (1, 1, -1), (1, -1, 1)],
         "6": [(0, 0, 0), (2, 0, 0), (1, 1, 1), (1, 1, -1), (1, -1, -1), (1, -1, 1)]}[name]
    x = np.array(c, float)
    N = len(x)
    walls = [(i, j) for i, j in itertools.combinations(range(N), 2) if np.sum((x[i] - x[j]) ** 2) < 4.5]
    idx = {w: k for k, w in enumerate(walls)}
    seams = [(idx[(i, j)], idx[(j, k)], idx[(i, k)]) for i, j, k in itertools.combinations(range(N), 3) if (i, j) in idx and (j, k) in idx and (i, k) in idx]
    return x, walls, seams


class Piece:
    def __init__(self, name, make):
        self.x, self.walls, self.seams = piece(name)
        self.N, self.make = len(self.x), make
        self.ports = [[w for w, e in enumerate(self.walls) if v in e] for v in range(self.N)]
        self.dir = {}
        for v in range(self.N):
            for w in self.ports[v]:
                i, j = self.walls[w]
                d = self.x[j if v == i else i] - self.x[v]
                self.dir[v, w] = d / np.linalg.norm(d)
        self.turned = make == "C"
        self.Kw = [self.tie(self.dir[i, w]) for w, (i, j) in enumerate(self.walls)]
        self.V, self.G = {}, {}

    def tie(self, d):
        d = d / np.linalg.norm(d)
        return (np.einsum("k,kab->ab", d, SIG) @ EPS if self.turned else EPS) / np.sqrt(2)

    def space(self, v, lit):
        """Lowest level of voxel v with the ports in the tuple `lit` lit; axes: one per port, then the state."""
        key = (v, lit)
        if key not in self.V:
            n = len(lit)
            h = np.zeros((2 ** n, 2 ** n), complex)
            for a, b in itertools.combinations(range(n), 2):
                na, nb = self.dir[v, lit[a]], self.dir[v, lit[b]]
                K = self.tie(na - nb)
                w = 1. / np.sum((na - nb) ** 2) if self.make == "B" else 1.
                P = np.einsum("ab,cd->abcd", K, K.conj()).reshape(4, 4)
                rest = [k for k in range(n) if k not in (a, b)]
                full = np.kron(P, np.eye(2 ** (n - 2))).reshape((2,) * (2 * n))
                order = [a, b] + rest
                back = np.argsort(order)
                full = full.transpose(list(back) + [n + k for k in back]).reshape(2 ** n, 2 ** n)
                h -= w * full
            e, u = np.linalg.eigh(h)
            u = u[:, e < e[0] + 1e-9]
            if not self.turned:
                # real states
                q = np.linalg.eigh(np.real(h))
                u = q[1][:, q[0] < q[0][0] + 1e-9].astype(complex)
            self.V[key] = u.reshape((2,) * n + (u.shape[1],))
        return self.V[key]

    def gate(self, v, lit, flip):
        """conj(new) old with the changed ports open: axes new, old, one per changed wall."""
        key = (v, lit, flip)
        if key not in self.G:
            new = tuple(sorted(set(lit) ^ set(flip)))
            A, B = self.space(v, new).conj(), self.space(v, lit)
            letters = {w: chr(97 + k) for k, w in enumerate(sorted(set(lit) | set(new)))}
            sa = "".join(letters[w] for w in new) + "Y"
            sb = "".join(letters[w] for w in lit) + "Z"
            self.G[key] = np.einsum(sa + "," + sb + "->YZ" + "".join(letters[w] for w in flip), A, B)
        return self.G[key]

    def block(self, lit_all, flip):
        """Matrix of a change of the walls in `flip`; returns the voxels touched and a tensor new..., old... over them."""
        vs = sorted({v for w in flip for v in self.walls[w]})
        letters = {}
        for w in flip:
            i, j = self.walls[w]
            letters[i, w], letters[j, w] = chr(97 + len(letters)), chr(98 + len(letters))
        args, subs = [], []
        for n, v in enumerate(vs):
            f = tuple(w for w in flip if v in self.walls[w])
            lit = tuple(w for w in self.ports[v] if lit_all >> w & 1)
            args.append(self.gate(v, lit, f)), subs.append(chr(65 + n) + chr(75 + n) + "".join(letters[v, w] for w in f))
        for w in flip:
            i, j = self.walls[w]
            on = not (lit_all >> w & 1)
            args.append(self.Kw[w] if on else self.Kw[w].conj()), subs.append(letters[i, w] + letters[j, w])
        out = "".join(chr(65 + n) for n in range(len(vs))) + "".join(chr(75 + n) for n in range(len(vs)))
        return vs, np.einsum(",".join(subs) + "->" + out, *args, optimize=True)

    def configs(self, charges):
        """All sets of lit walls with an odd number at the voxels that hold a charge."""
        want = np.zeros(self.N, int); want[list(charges)] = 1
        out = []
        for m in range(1 << len(self.walls)):
            par = np.zeros(self.N, int)
            for w, (i, j) in enumerate(self.walls):
                if m >> w & 1:
                    par[i] ^= 1; par[j] ^= 1
            if (par == want).all():
                out.append(m)
        return out

    def build(self, n_charges, bare=False):
        """Sparse matrices of all moves with n charges; returns entries with a label of the move and the sign of a trade."""
        sets = [c for c in itertools.combinations(range(self.N), n_charges)]
        # parity classes: list masks by parity vector
        par = np.zeros(1 << len(self.walls), int)
        for w, (i, j) in enumerate(self.walls):
            bit = (np.arange(1 << len(self.walls)) >> w) & 1
            par ^= bit * ((1 << i) | (1 << j))
        self.off, self.dims, self.lab = {}, {}, []
        size = 0
        for c in sets:
            want = sum(1 << v for v in c)
            for m in np.flatnonzero(par == want):
                m = int(m)
                d = [1 if bare else self.space(v, tuple(w for w in self.ports[v] if m >> w & 1)).shape[-1] for v in range(self.N)]
                self.off[c, m], self.dims[c, m] = size, d
                self.lab.append((c, m, int(np.prod(d))))
                size += int(np.prod(d))
        R, C, D, L, S = [], [], [], [], []
        nw = len(self.walls)

        def put(c0, m0, c1, m1, flip, label, sign):
            if bare:
                vs, B = [], np.array(1.)
            else:
                vs, B = self.block(m0, flip)
            d0, d1 = self.dims[c0, m0], self.dims[c1, m1]
            i0 = np.arange(int(np.prod(d0))).reshape(d0); i1 = np.arange(int(np.prod(d1))).reshape(d1)
            rest = [v for v in range(self.N) if v not in vs]
            a0 = i0.transpose(vs + rest).reshape([d0[v] for v in vs] + [-1]); a1 = i1.transpose(vs + rest).reshape([d1[v] for v in vs] + [-1])
            n = a0.shape[-1]
            k = len(vs)
            nz = np.argwhere(np.abs(B) > 1e-13)
            for t in nz:
                new, old = tuple(t[:k]), tuple(t[k:])
                R.append(self.off[c1, m1] + a1[new]); C.append(self.off[c0, m0] + a0[old]); D.append(np.full(n, B[tuple(t)])); L.append(np.full(n, label)); S.append(np.full(n, sign))

        for (c, m) in list(self.off):
            for s, f in enumerate(self.seams):
                f = tuple(sorted(f)); m1 = m
                for w in f: m1 ^= 1 << w
                put(c, m, c, m1, f, s, 1)
            for w, (i, j) in enumerate(self.walls):
                for a, b in ((i, j), (j, i)):
                    if a in c and b not in c:
                        rest = [v for v in c if v != a]
                        c1 = tuple(sorted(rest + [b]))
                        sign = (-1) ** sum(min(a, b) < v < max(a, b) for v in rest)
                        put(c, m, c1, m ^ (1 << w), (w,), len(self.seams) + w, sign)
        self.size = size
        cat = lambda z: np.concatenate(z)
        self.R, self.C, self.D, self.L, self.S = cat(R), cat(C), cat(D), cat(L).astype(int), cat(S)
        if np.abs(self.D.imag).max() < 1e-12:
            self.D = self.D.real
        return self

    def levels(self, g, t, minus=False, k=6):
        """Lowest levels for ring strengths g and step strengths t; minus: charges change places with a minus."""
        s = np.concatenate([g, t])
        d = -self.D * s[self.L] * (self.S if minus else 1)
        h = sp.csr_matrix((d, (self.R, self.C)), shape=(self.size, self.size))
        assert abs(h - h.getH()).max() < 1e-9
        if self.size < 1500:
            return np.linalg.eigvalsh(h.toarray())[:k]
        return np.sort(eigsh(h, k=k, which="SA", tol=1e-9, ncv=40)[0])


if __name__ == "__main__":
    for name in sys.argv[1:] or ["4"]:
        for make in "ABC":
            p = Piece(name, make)
            q = p.build(0)
            nS, nW = len(p.seams), len(p.walls)
            e0 = q.levels(np.ones(nS), np.zeros(nW))
            b = Piece(name, make).build(0, bare=True).levels(np.ones(nS), np.zeros(nW))
            print(name, make, "walls", nW, "seams", nS, "states", q.size, "| vacuum", np.round(e0[:4], 4), "bare", np.round(b[:3], 4), "left %.4f" % (e0[0] / b[0]), flush=True)
