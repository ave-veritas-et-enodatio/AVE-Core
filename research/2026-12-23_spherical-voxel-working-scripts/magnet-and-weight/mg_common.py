"""The light end of section 9PG in light's field: its foams, its four states at the balance, its magnet and its inertia.

Used by the other mg_ scripts. The table is that of "Test phase handover in foam swaps" (joint/jo_common.py): plus ends in wire 1 and 2,
missing minus ends in wire 1 and 2, one entry for each place, that is a voxel and one of its corners. Lengths are in mean distances d of
neighbors, energies in steps (every step has the strength one unless said). Light's line is held by the line's end alone, so light turns
the phase of an entry by its way from voxel to voxel, and an even potential shifts all entries alike.
A film run backwards together with the exchange of plus and minus turns the table into its opposite, place by place. So the table is
made of one block q and its conjugate, and all levels come in pairs, one above nought and one below.
"""
import json
import os
import sys
from pathlib import Path

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("AVE_SCRIPTS", HERE.parent))
sys.path[:0] = [str(ROOT / "joint")]
import jo_common as jo          # noqa: E402

te, PAULI = jo.te, jo.PAULI
TURN = 2 * np.pi
EPS = np.zeros((3, 3, 3))
for _a, _b, _c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
    EPS[_a, _b, _c], EPS[_b, _a, _c] = 1, -1


def folder():
    return Path(os.environ.get("MG_OUT", HERE / "out"))


def save(name, data):
    folder().mkdir(parents=True, exist_ok=True)
    (folder() / name).write_text(json.dumps(data, indent=1, default=lambda x: x.tolist() if isinstance(x, (np.ndarray, np.generic)) else float(x)) + "\n")


def load(name):
    return json.loads((folder() / name).read_text())


# ---------------------------------------------------------------- foams

def own_image(n, seed, rounds=3):
    """Voxels without order that are their own image in a point: half of them thrown at random, the others opposite to them."""
    side = n ** (1 / 3)
    half = np.random.default_rng(seed).random((n // 2, 3)) * side
    pts = np.r_[half, np.mod(-half, side)]
    for _ in range(rounds):
        m = te.middles(te.fn.blocks(pts, side), pts)
        a, b = m[:n // 2], m[n // 2:]
        a = a - (np.mod(a + b + side / 2, side) - side / 2) / 2         # keeps each pair exactly opposite
        pts = np.r_[np.mod(a, side), np.mod(-a, side)]
    return pts, side


def first_net(m, mirrored=False):
    """Voxels at the points of the net with three ways from each, the one the branch began with. It has a left and a right form."""
    p = np.array([(1, 1, 1), (3, 7, 5), (7, 5, 3), (5, 3, 7)]) / 8
    p = np.vstack([p, p + .5])
    return te.lattice(np.mod(-p if mirrored else p, 1), m)


def screwed(m, mirrored=False, far=.1):
    """Kelvin's foam with every voxel moved along a wave that turns like a screw in all three directions, once in two cubes. (Once in
    each cube would leave two voxels to a cell, and such a foam is always its own image, in the point between the two.)"""
    assert m % 2 == 0
    pts, side = te.kelvin(m)
    pts = pts - .0123 * side
    x, y, z = np.pi * m * pts.T / side
    s = -1 if mirrored else 1
    return np.mod(pts + far * np.stack([np.sin(z) + s * np.cos(y), np.sin(x) + s * np.cos(z), np.sin(y) + s * np.cos(x)], 1) + .0123, side), side


def foam(kind, n, seed=0):
    """'uneven', its 'image' in a point, an uneven one that is its 'own' image; in good order: 'Kelvin', and with a hand 'net' and 'screw',
    each with its mirror image 'net-m' and 'screw-m'. There n is the number of cells a side, and a screw's seed is its shift in thousandths."""
    if kind == "Kelvin":
        return te.Foam(*te.kelvin(n))
    if kind.split("-")[0] in ("net", "screw"):
        return te.Foam(*(first_net(n, kind.endswith("-m")) if kind.startswith("net") else screwed(n, kind.endswith("-m"), seed / 1000)))
    pts, side = own_image(n, seed) if kind == "own" else te.evened(n, seed)
    return te.Foam(np.mod(-pts, side) if kind == "image" else pts, side)


# ---------------------------------------------------------------- the table, its block, its levels nearest nought

class End:
    """The table on a foam. 'by' multiplies the entries between kinds, one number for each pair of the four kinds."""

    def __init__(self, foam, by=None, **strengths):
        self.foam, self.pl = foam, jo.Places(foam)
        self.n = self.pl.n
        self.t = self.pl.table(0., **strengths)
        if by is not None:
            self.t.V = self.t.V * np.asarray(by)[self.t.R // self.n, self.t.C // self.n]
        self.sides = jo.Sides(self.n, strengths.get("minus", -1))
        self.sign = np.repeat([1., 1., -1., -1.], self.n)               # ends less missing ends: what the price acts on
        self.H0 = self.t.at(dense=False).tocsc()
        self.V = [self.t.at(along=a, dense=False).tocsc() for a in range(3)]
        self.W = [[sp.csc_matrix((-self.t.V * self.t.D[:, a] * self.t.D[:, b], (self.t.R, self.t.C)), shape=(self.t.n, self.t.n)) for b in range(3)] for a in range(3)]

    def H(self, price):
        return (self.H0 + price * sp.diags(self.sign)).tocsc()

    def block(self, H):
        return self.sides.q(H).tocsc()


def lowest(q, k, lu=None):
    """The k smallest numbers of q, with their states on both sides. The table's levels are plus and minus these."""
    lu = lu or spl.splu(q)
    n = q.shape[0]
    op = spl.LinearOperator((n, n), matvec=lambda x: lu.solve(lu.solve(np.asarray(x, complex).ravel(), "N"), "H"), dtype=complex)
    e, a = spl.eigsh(op, k=k, which="LM", v0=np.ones(n, complex))
    a = np.linalg.qr(a[:, np.argsort(-e)])[0]
    return np.linalg.norm(q.conj().T @ a, axis=0), a, lu


def inside(P, M):
    return P.conj().T @ (M @ P)


class Four:
    """The four states nearest nought at a price, and the few numbers that say all about them for long waves.

    On them the table is  weight (price part) + i offset (hand part) + k (c i + e)  turned by one matrix U: c are the speeds, and
    offset and e can only be there where the foam differs from its mirror image."""

    def __init__(self, end, price):
        self.end, self.price = end, price
        q = end.block(end.H(price))
        self.s, a, self.lu = lowest(q, 2)
        b = np.linalg.qr(self.lu.solve(a, "N"))[0]                      # the same two on the other side
        self.a, self.b = a, b
        self.P = np.c_[end.sides.plus @ a, end.sides.minus @ b]
        side = lambda M: a.conj().T @ (end.sides.q(M) @ b)
        self.by_price = side(sp.diags(end.sign))
        u, s, w = np.linalg.svd(self.by_price)
        self.U, self.price_slope = u @ w, float(s.mean())
        turned = lambda M: side(M) @ self.U.conj().T
        m = np.trace(turned(end.H(price))) / 2
        self.weight, self.offset = float(m.real), float(m.imag)
        K = np.array([[np.trace(turned(v) @ s) / 2 for s in PAULI] for v in end.V])
        self.c, self.e = K.imag, K.real
        self.rest = float(max(abs(np.trace(turned(v))) / 2 for v in end.V))     # has to be nought by the film run backwards
        self.offset *= np.sign(np.linalg.det(self.c))                           # counted along the hand, so that a mirror turns its sign

    def halves(self):
        """The two halves: the states with one hand and with the other, the second being the first one's image under the exchange."""
        v = [inside(self.P, x) for x in self.end.V]
        X = -1j * v[0] @ v[1] @ v[2]
        e, u = np.linalg.eigh((X + X.conj().T) / 2)
        right = self.P @ u[:, 2:]
        S = sp.kron(sp.csr_matrix(jo.swap_all(1, -1)), sp.eye(self.end.n), format="csr")
        return right, S @ right, e / abs(e).max()

    def far(self):
        """What the far states add for slow waves: to the inertia and to the magnet, on the four states."""
        end, P = self.end, self.P
        B = [v @ P for v in end.V]
        B = [b - P @ (P.conj().T @ b) for b in B]
        X = []
        for b in B:
            x = end.sides.minus @ self.lu.solve(end.sides.plus.conj().T @ b, "N") + end.sides.plus @ self.lu.solve(end.sides.minus.conj().T @ b, "H")
            X.append(x - P @ (P.conj().T @ x))
        A = -np.array([[B[i].conj().T @ X[j] for j in range(3)] for i in range(3)])
        bend = np.array([[inside(P, end.W[i][j]) for j in range(3)] for i in range(3)]) + A + A.transpose(1, 0, 2, 3)
        return bend, -.5j * np.einsum("abc,abij->cij", EPS, A)


def balance(end, start=6.3, tol=1e-9, looks=12):
    """The price at which the four states come nearest to nought, found by steps along the slope."""
    p = start
    for i in range(looks):
        f = Four(end, p)
        step = -f.weight / f.price_slope
        p += step
        if abs(step) < tol:
            break
    return Four(end, p - (2e-7 if f.s[0] < 1e-6 else 0))                # a hair off, where the table could not be solved


# ---------------------------------------------------------------- magnet and inertia of one twofold level

def second(H, V, W, E, P):
    """One over the inertia (three by three) and the magnet (for a charge of one) of a level E with the states P, from all other levels."""
    n, m = P.shape
    A = sp.bmat([[E * sp.eye(n) - H, sp.csc_matrix(P)], [sp.csc_matrix(P.conj().T), None]]).tocsc()
    lu = spl.splu(A)
    B = [v @ P for v in V]
    B = [b - P @ (P.conj().T @ b) for b in B]
    X = [lu.solve(np.r_[b, np.zeros((m, m))].astype(complex))[:n] for b in B]
    D = np.array([[B[a].conj().T @ X[b] for b in range(3)] for a in range(3)])
    S = np.array([[inside(P, W[a][b]) for b in range(3)] for a in range(3)])
    return S + D + D.transpose(1, 0, 2, 3), -.5j * np.einsum("abc,abij->cij", EPS, D)


def numbers(inv, mu):
    """The parts of a twofold level: inertia alike for both spins, and which way the magnet points for each way of the spin."""
    M = np.trace(inv, axis1=2, axis2=3).real / 2
    G = np.array([[np.trace(m @ s).real / 2 for s in PAULI] for m in mu])
    odd = float(max(np.linalg.norm(inv[a, b] - M[a, b] * np.eye(2)) for a in range(3) for b in range(3)))
    return M, G, odd


def half_g(M, G, n):
    """Half of g along n as a trap measures it: how fast the spin turns over how fast the charge circles."""
    return float(2 * np.linalg.norm(G.T @ n) / np.sqrt(n @ (np.linalg.det(M) * np.linalg.inv(M)) @ n))


def level(H, near, k=6):
    """Levels nearest a value, with states."""
    e, v = spl.eigsh(H, k=k, sigma=near, which="LM", v0=np.ones(H.shape[0]))
    i = np.argsort(e)
    return e[i], v[:, i]
