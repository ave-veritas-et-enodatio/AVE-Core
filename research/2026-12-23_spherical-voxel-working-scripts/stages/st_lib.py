"""A row of waves side by side at every voxel, on nets with order and without, for the st_ scripts.

The nets and the hop are those of section 9UB (clear/cl_net.py). At each of N places the electron's two halves L and R hop by a contact's area, and a
tie T joins them. From place to place they are joined by two steps, a for the one hand and b for the other:

    H = [[K, W+], [W, -K]] at every place,   W = (T - M) - a (from n + 1 to n) - b (from n - 1 to n),   M an even shift ("dial")

tie(net, kind, r)     "gap": r s/2 times area over gap, "area": r/2 times area, each times (here less there), so an even wave passes both untouched
kernel(net, ...)      D = K + i (T - mu): its singular values are the levels of the two halves tied by T - mu. A row whose steps add up to
                      a + b holds a wave light as long as its tie stays under M + a + b (the "reach"), and has a light half more if D gets a level at
                      nought for a mu under that
Row(N, a, b)          the row without any net: how strongly its two ends are joined (the leak), and the two waves left over there
leak(net, ...)        the same on a net, all other waves worked in: H's inverse between the two even waves, turned round once more
jitter(net, strength) light's lowest state on the net as a phase on every contact, one draw: contacts store by area over gap, lines by length over area

Lengths are in the corners' spacing, s is the side of a cube with the mean room, levels are given in beats, hbar c/s."""
import os
import sys

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "1")
import numpy as np                                                                                            # noqa: E402
import scipy.sparse as sp                                                                                     # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
sys.path.insert(0, os.path.join(HERE, "..", "clear"))
import cl_net as cl                                                                                           # noqa: E402

HOP = 0.75 * (2 / np.sqrt(3)) / 1.232                                         # one hop of section 9DP in beats, its `tied` being 1.232
A1, B1, PLACES = 0.9 * HOP, 0.9 / 2.45 * HOP, 14                              # the even row of section 9DP at steps of one hop
R_AREA, R_GAP = HOP * 2 / np.sqrt(3), HOP                                     # its tie, by area alone and by area over gap (one and the same in good order)
REACH = A1 + B1
LIGHT, LEFT = 7.2973525643e-3, 0.0213                                         # 1/137; all known forces on the electron's left half at a voxel


def phases(net, k=None, th=None):
    p = cl.turn(net, k) * np.ones(len(net["a"]), complex)
    return p if th is None else p * np.exp(1j * th)


def spread(net, g, p):
    """g times (here less there), N x N, on amplitudes times the root of the room; p: the phase that a wave picks up from b to a"""
    a, b, N, V = net["a"], net["b"], net["N"], net["room"]
    x = g / np.sqrt(V[a] * V[b])
    return sp.csr_matrix((np.concatenate([g / V[a], g / V[b], -x * p, -x * p.conj()]),
                          (np.concatenate([a, b, a, b]), np.concatenate([a, b, b, a]))), shape=(N, N))


def tie(net, kind, r, k=None, th=None):
    g = 0.5 * r * net["area"] * (net["s"] / net["gap"] if kind == "gap" else 1.0)
    return spread(net, g, phases(net, k, th))


def hop(net, k=None, th=None):
    a, b, N, V = net["a"], net["b"], net["N"], net["room"]
    M = np.einsum("c,ci,ist->cst", -0.5j * net["area"] / np.sqrt(V[a] * V[b]) * phases(net, k, th), net["dir"], cl.SIG)
    rows, cols, vals = [], [], []
    for s in range(2):
        for t in range(2):
            rows += [2 * a + s, 2 * b + t]
            cols += [2 * b + t, 2 * a + s]
            vals += [M[:, s, t], M[:, s, t].conj()]
    return sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(2 * N, 2 * N))


def kernel(net, kind, r, k=None, th=None):
    """K and T, dense, in beats; the levels at a reach mu are the singular values of K + i (T - mu)"""
    s = net["s"]
    return hop(net, k, th).toarray() * s, np.kron(tie(net, kind, r, k, th).toarray(), np.eye(2)) * s


class Row:
    def __init__(self, N, a=A1, b=B1, dial=0.0):
        self.N, self.a, self.b, self.dial = N, a, b, dial
        J = -dial * np.eye(N) - a * np.eye(N, k=1) - b * np.eye(N, k=-1)
        u, w, vh = np.linalg.svd(J)
        self.still, self.left, self.right = w[-1], vh[-1], u[:, -1]           # leak in beats; the L wave at place 1, the R wave at place N


class Fold:
    """The half-size matrix that is left once the row is folded at its middle, taken apart once for many right-hand sides.

    With n' = N + 1 - n the waves L(n) +- i R(n') split H into two parts that H only hands to one another:
        Q(n, m) = K [n = m] + i (T - M) [n + m = N + 1] - i a [n + m = N + 2] - i b [n + m = N].
    Q's singular values are the row's levels above nought. Places n and n' make a block; the blocks are worked off from the middle outward.
    X = T - M. solve(P): Q x = P, solve(P, True): Q+ x = P, with P: N x 2Nv x columns."""

    def __init__(self, K, X, row):
        N, a, b, n = row.N, row.a, row.b, len(K)
        self.N, self.n, half = N, n, N // 2
        self.B = np.block([[K, 1j * X], [1j * X, K]])
        self.mid = self.B.copy()
        self.mid[np.arange(n), np.arange(n)] -= 1j * b
        self.mid[np.arange(n, 2 * n), np.arange(n, 2 * n)] -= 1j * a
        self.out = lambda V: np.concatenate([-1j * b * V[n:], -1j * a * V[:n]])       # what block j gets from block j + 1, further in
        self.into = lambda V: np.concatenate([-1j * a * V[n:], -1j * b * V[:n]])      # what block j + 1 gets from block j
        self.outH = lambda V: np.concatenate([1j * a * V[n:], 1j * b * V[:n]])
        self.intoH = lambda V: np.concatenate([1j * b * V[n:], 1j * a * V[:n]])
        self.inv = [None] * half
        for j in reversed(range(half)):
            D = self.mid
            if j < half - 1:
                G = self.inv[j + 1]
                D = self.B - self.out(np.hstack([-1j * b * G[:, n:], -1j * a * G[:, :n]]))                # G times `into`
            self.inv[j] = np.linalg.inv(D)

    def solve(self, P, other=False):
        N, half = self.N, self.N // 2
        inv = [G.conj().T for G in self.inv] if other else self.inv
        out, into = (self.intoH, self.outH) if other else (self.out, self.into)
        y = [np.concatenate([P[j], P[N - 1 - j]]) for j in range(half)]
        for j in reversed(range(half - 1)):
            y[j] = y[j] - out(inv[j + 1] @ y[j + 1])
        full, x = np.zeros((N,) + P.shape[1:], complex), None
        for j in range(half):
            x = inv[j] @ (y[j] if j == 0 else y[j] - into(x))
            full[j], full[N - 1 - j] = x[:self.n], x[self.n:]
        return full

    def times(self, x):
        """Q x"""
        N, half = self.N, self.N // 2
        z = [np.concatenate([x[j], x[N - 1 - j]]) for j in range(half)]
        full = np.zeros(x.shape, complex)
        for j in range(half):
            r = (self.mid if j == half - 1 else self.B) @ z[j]
            r = r + (self.out(z[j + 1]) if j < half - 1 else 0) + (self.into(z[j - 1]) if j else 0)
            full[j], full[N - 1 - j] = r[:self.n], r[self.n:]
        return full


def fold(K, X, row, P):
    """Q x = P, and how well it is solved"""
    Q = Fold(K, X, row)
    x = Q.solve(P)
    return x, float(np.abs(Q.times(x) - P).max())


def leak(net, kind, r, row, k=None, th=None, whole=False, parts=None):
    """how strongly the two waves left over at the ends are joined, in beats (geometric mean over the spin), all other waves worked in"""
    K, T = parts if parts is not None else kernel(net, kind, r, k, th)
    X = T - row.dial * np.eye(len(T))
    E = np.kron(cl.even(net)[:, None], np.eye(2))                             # 2Nv x 2
    P = row.left[:, None, None] * E[None] + 0j
    x, off = fold(K, X, row, P)
    q = np.linalg.inv(np.einsum("mai,maj->ij", P.conj(), x))                  # the two waves' own hop, and i times their leak
    w = np.abs(np.linalg.eigvalsh((q - q.conj().T) / 2j))
    out = float(np.sqrt(w[0] * w[1]))
    return (out, q, off) if whole else out


def dB(x):
    return -20 * np.log10(x)


def light_modes(net):
    """light's rates on the net and its waves on the contacts, times one over the root of each contact's store"""
    raw = net["raw"]
    if net["kind"] == "foam":
        C, spring, R = raw["dual_area"] / raw["len"], raw["dual_len"] / raw["area"], raw["ring"].T
    else:
        C, spring, R = raw["area"] / raw["dual_len"], raw["len"] / raw["dual_area"], raw["ring"]
    X = (sp.diags(np.sqrt(spring)) @ R @ sp.diags(1 / np.sqrt(C))).toarray()
    _, w, vh = np.linalg.svd(X, full_matrices=False)
    on = w > 1e-7 * w.max()
    return w[on], vh[on].T / np.sqrt(C)[:, None]


def jitter(modes, strength, rng):
    w, U = modes
    return np.sqrt(4 * np.pi * strength) * U @ (rng.standard_normal(len(w)) / np.sqrt(2 * w))


# ------------------------------------------------------------------ nets in good order, wave by wave
FOUR = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)


def four(k, r):
    """K and T on the four-port net in good order, k in units of 1/s, r by area alone; the way to the neighbor is s root(3)/2"""
    d = np.sqrt(3) / 2
    f = np.exp(1j * d * (FOUR @ k))
    a = 1.5 / d
    x = -0.5j * a * np.einsum("a,ai,ist->st", f, FOUR, cl.SIG)
    K = np.block([[np.zeros((2, 2)), x], [x.conj().T, np.zeros((2, 2))]])
    t = 0.5 * r * a
    return K, np.kron(np.array([[4 * t, -t * f.sum()], [-t * f.sum().conj(), 4 * t]]), np.eye(2))


def six(k, r):
    return np.einsum("i,ist->st", np.sin(k), cl.SIG), r * (1 - np.cos(k)).sum() * np.eye(2)
