"""How strongly the left-over halves are held: third order in the grip and the drift, worked with charges that exclude on contacts with signs.

In terms of the two halves of section 9CJ (lo_medium.py) a grip and a drift are
  g P(j) P(k)   =  g/16 (1 + side terms on j) (1 + side terms on k),   a side term on a voxel at port a being  - n_a[p+1] L_p R_p  (times the evenness of its count if n_a[p] is plus)
  - h (J - 1)   =  h/2 sum over p of R_p [(L_{p-1} - L_{p+1}) + (L_{p-1} + L_{p+1}) (evenness of the count)]
where L_p is left alone by every click, and R_p = c_0 c_{p+1} with four things c_a on each voxel that count minus among each other, one for each port. The sign that a charge meets at a
contact is the product of the two c of its ends, so R_p turns over the signs of the contacts at the ports 0 and p + 1 of the voxel. A state with the signs of the contacts given is one of
charges that exclude, a plain determinant. Between two events it runs with the signs turned over. A chain of events counts if the signs come back, up to all signs at a voxel at once."""
import itertools
import numpy as np
from lo_medium import CLICK, CORNERS

ONE = np.eye(2)
HALF = [ONE.astype(complex)] + [1j * np.array(m) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]      # 1, L_0, L_1, L_2 as they multiply (L_0 L_1 = - L_2)


def nodes(ends=(0, .08, .3, .8, 1.8, 3.6, 7, 13, 24, 42), each=5):
    x, w = np.polynomial.legendre.leggauss(each)
    t = np.concatenate([(b - a) / 2 * x + (a + b) / 2 for a, b in zip(ends, ends[1:])])
    return t, np.concatenate([(b - a) / 2 * w for a, b in zip(ends, ends[1:])])


class Vacuum:
    """The lowest state of n charges that exclude on V voxels whose contacts (A, B, port) have the signs u; A voxels come first. hop[k] is the matrix of port k, rest the store."""

    def __init__(self, V, contacts, hop, rest, u, n):
        self.V, self.contacts, self.hop, self.rest, self.u, self.n, self.P = V, contacts, hop, rest, np.array(u, float), n, len(rest)
        self.at = {}
        for i, (a, b, k) in enumerate(contacts):
            self.at[a, k] = self.at[b, k] = i
        e, x = np.linalg.eigh(self.one(self.u))
        self.X, self.E, self.gap = x[:, :n], e[:n].sum(), e[n] - e[n - 1]
        self.kept, self.seen = {}, {}

    def one(self, u):
        P, H = self.P, np.zeros((self.V * self.P,) * 2, complex)
        for (a, b, k), s in zip(self.contacts, u):
            H[a * P:a * P + P, b * P:b * P + P] += s * self.hop[k]
            H[b * P:b * P + P, a * P:a * P + P] += s * self.hop[k].conj().T
        return H + np.diag(np.tile(self.rest, self.V))

    def even(self, voxels):
        """The evenness of the counts of some voxels, as signs on the places."""
        s = np.ones(self.V)
        for v in voxels:
            s[v] *= -1
        return np.repeat(s, self.P)

    def run(self, flips, voxels, times):
        """The state, multiplied by the evenness of some voxels and then run for each of the times with some contacts turned over. Orthogonal columns and the logarithm of what is split off."""
        key = (flips, voxels)
        if key not in self.kept:
            u = self.u.copy()
            u[list(flips)] *= -1
            e, U = np.linalg.eigh(self.one(u))
            Y, log, out, now = self.even(voxels)[:, None] * self.X, 0j, [], 0.0
            C = U.conj().T @ Y
            for t in times:
                while now < t - 1e-14:
                    step = min(t - now, 1.5)
                    C = np.exp(-step * e)[:, None] * C
                    C, r = np.linalg.qr(C)
                    log += np.log(np.diag(r).astype(complex)).sum()
                    now += step
                out.append((U @ C, log + self.E * t))
            self.kept[key] = out
        return self.kept[key]

    def chain(self, left, flips2, middle, flips1, right, t, w):
        """The integral over both times of <evenness of left, run with flips2, evenness of middle, run with flips1, evenness of right>."""
        key = (left, flips2, middle, flips1, right)
        if key not in self.seen:
            Y1, Y2, m = self.run(flips1, right, t), self.run(flips2, left, t), self.even(middle)[:, None]
            total = 0
            for (q1, l1), w1 in zip(Y1, w):
                A = np.stack([q2.conj().T for q2, _ in Y2]) @ (m * q1)
                s, l = np.linalg.slogdet(A)
                total += w1 * (w * s * np.exp(l + l1 + np.conj([l2 for _, l2 in Y2]))).sum()
            self.seen[key] = total
        return self.seen[key]


def sort_out(things, vacuum):
    """A product of things c (voxel, port), each of which counts minus with every other one, in the state in which every contact has its sign: the number it stands for,
    and the voxels whose signs are turned over as a whole. None if the signs do not come back."""
    odd = {}
    for t in things:
        odd[t] = not odd.get(t, False)
    odd = {t for t, o in odd.items() if o}
    turned = {i for i in range(len(vacuum.contacts)) if ((vacuum.contacts[i][0], vacuum.contacts[i][2]) in odd) != ((vacuum.contacts[i][1], vacuum.contacts[i][2]) in odd)}
    side, ok = {0: 0}, True                                                                         # which voxels have to be turned over as a whole
    todo = [0]
    while todo:
        v = todo.pop()
        for k in range(4):
            i = vacuum.at[v, k]
            a, b, _ = vacuum.contacts[i]
            o = b if a == v else a
            s = side[v] ^ (i in turned)
            if o not in side:
                side[o] = s
                todo.append(o)
            elif side[o] != s:
                return None
    whole = [v for v in side if side[v]]
    if len(whole) > vacuum.V / 2:
        whole = [v for v in side if not side[v]]
    row = [(v, a) for v in whole for a in range(4)] + list(things)                                  # the evenness of a voxel's count is WHOLE times c_0 c_1 c_2 c_3
    number, value = {}, WHOLE ** len(whole)
    for i, (a, b, k) in enumerate(vacuum.contacts):
        number[a, k], number[b, k] = 2 * i, 2 * i + 1
    order, flips = [number[t] for t in row], 0
    for i in range(1, len(order)):                                                                  # sort, a minus for each exchange
        j = i
        while j and order[j - 1] > order[j]:
            order[j - 1], order[j] = order[j], order[j - 1]
            j, flips = j - 1, flips + 1
    value, i = value * (-1) ** flips, 0
    rest = []
    for q in order:
        if rest and rest[-1] == q:
            rest.pop()
        else:
            rest.append(q)
    assert len(rest) % 2 == 0
    for a, b in zip(rest[::2], rest[1::2]):
        assert b == a + 1 and a % 2 == 0
        value = value * -1j * vacuum.u[a // 2]                                                      # sign of a contact = i c(A) c(B)
    return value, tuple(sorted(whole))


def whole_sign():
    """The number that c_0 c_1 c_2 c_3 of a voxel stands for, next to the evenness of its count."""
    m = CLICK[0].T @ CLICK[1] @ CLICK[2].T @ CLICK[3]
    assert abs(m[0, 0]) == 1 and (m == m[0, 0] * np.eye(4, dtype=int)).all()
    return int(m[0, 0])


WHOLE = whole_sign()


def events(vacuum, g, h, contacts=None, voxels=None):
    """All terms of the grip and of the drift without their constant part: size, {voxel: matrix on its left-over half}, list of the things c, voxels whose evenness comes in."""
    out = []
    for i in range(len(vacuum.contacts)) if contacts is None else contacts:
        a, b, k = vacuum.contacts[i]
        if g:
            for p, q in itertools.product(range(3), repeat=2):
                size = g / 16 * CORNERS[k][(p + 1) % 3] * CORNERS[k][(q + 1) % 3]
                even = ([a] if CORNERS[k][p] > 0 else []) + ([b] if CORNERS[k][q] > 0 else [])
                out.append((size, {a: HALF[1 + p], b: HALF[1 + q]}, [(a, 0), (a, p + 1), (b, 0), (b, q + 1)], tuple(even)))
    if h:
        for v in range(vacuum.V) if voxels is None else voxels:
            for p in range(3):
                lo, up = HALF[1 + (p - 1) % 3], HALF[1 + (p + 1) % 3]
                out.append((h / 2, {v: lo - up}, [(v, 0), (v, p + 1)], ()))
                out.append((h / 2, {v: lo + up}, [(v, 0), (v, p + 1)], (v,)))
    return out
