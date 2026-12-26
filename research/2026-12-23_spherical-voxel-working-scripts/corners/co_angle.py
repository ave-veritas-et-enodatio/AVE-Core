"""By what angle does the vacuum want a crossing to turn the corner's part? (question 157, Q1893 to Q1898)

Usage: co_angle.py slope draws                              four corners, uneven seams: slope and bend at a third of a turn (Q1893)
       co_angle.py curve four|whole step price own class angle ... [other]      the vacuum's level over the angle, in degrees (Q1894 to Q1896);
                                                            other: a positron steps with the other sign (after the lines)
       co_angle.py clean four|whole price r ...             a crossing that can also turn the corner the wrong way round, with r of the strength, in step
                                                            with the right way: is home after two full turns still the lowest? (after the lines)
       co_angle.py kinds N                                  Kelvin's foam, N kinds: how firmly a third of a turn is held (Q1897)
       co_angle.py wall kinds price ...                     one wall with three corners, one kind or two: the bend at a third of a turn (Q1898)
The part at a corner is a half unit. Every crossing of a seam turns it by one and the same angle about that seam, forward if the corner had an even
number of ends before, else back. An angle of nought leaves it alone, a third of a turn is the rule of section 9CW. Footprints as in co_settle.py.
Question 158 (Q1899, Q1986, Q1987), a corner has room for one end only:
       co_angle.py room net step price set mirror angle ...  the level over the angle; set: which set of footprint signs; mirror: see co_settle.py
       co_angle.py drawn draw                               the same on Kelvin's voxel with uneven seams (Q1986)
       co_angle.py apart whole|kelvin                       at a third of a turn, against ends that exclude, worked without parts (Q1899)
own: what two sorts at one and the same corner do. -1: they trade with a minus, Pauli's rule for one place. +1: with a plus, as things that share.
Either way never two of one sort at one corner. 0: a corner has room for one end only, so that no rule is needed for two.
Unit: a pair. Energies for one corner. One kind of particle and its opposite, two spins, unless said otherwise.
"""
import ctypes
import itertools
import pathlib
import subprocess
import sys
import tempfile

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg

from co_common import save
from co_settle import SIGMA, Net, even, exclude, kelvin, whole

# Adds one seam to H psi: first the ends move, then the parts at the seam's two corners are turned (m: one 4 by 4 table for each of the four parities).
KERNEL = """
void seam(int rows, int parts, const int *start, const int *place, const real *val, const unsigned char *which, const real *m,
          int bit_a, int bit_b, const real *psi, real *out) {
    real t[2 * 1024];                                 // ten corners at the most
    for (int r = 0; r < rows; r++) {
        if (start[r] == start[r + 1]) continue;
        for (int p = 0; p < 2 * parts; p++) t[p] = 0;
        for (int k = start[r]; k < start[r + 1]; k++) {
            const real vr = val[2 * k], vi = val[2 * k + 1], *x = psi + 2L * parts * place[k];
            for (int p = 0; p < parts; p++) { t[2 * p] += vr * x[2 * p] - vi * x[2 * p + 1]; t[2 * p + 1] += vr * x[2 * p + 1] + vi * x[2 * p]; }
        }
        const real *w = m + 32 * which[r];
        real *o = out + 2L * parts * r;
        for (int p = 0; p < parts; p++) {
            const int i = 2 * (p >> bit_a & 1) + (p >> bit_b & 1), base = p & ~(1 << bit_a | 1 << bit_b);
            real a = 0, b = 0;
            for (int j = 0; j < 4; j++) {
                const int q = base | (j >> 1) << bit_a | (j & 1) << bit_b;
                const real wr = w[8 * i + 2 * j], wi = w[8 * i + 2 * j + 1];
                a += wr * t[2 * q] - wi * t[2 * q + 1]; b += wr * t[2 * q + 1] + wi * t[2 * q];
            }
            o[2 * p] += a; o[2 * p + 1] += b;
        }
    }
}
"""


def kernel(kind):
    """The same in C, some ten times faster. Needs a C compiler; without one the plain way below is taken."""
    try:
        where = pathlib.Path(tempfile.mkdtemp())
        (where / "seam.c").write_text(f"typedef {'float' if kind == np.complex64 else 'double'} real;" + KERNEL)
        subprocess.run(["cc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", "-o", where / "seam.so", where / "seam.c"], check=True, capture_output=True)
        return ctypes.CDLL(str(where / "seam.so")).seam
    except (OSError, subprocess.CalledProcessError):
        return None


def four():
    """The smallest whole foam without one of its corners: four corners, three seams at each."""
    w = whole()
    keep = [e for e, x in enumerate(w.seams) if max(x) < 4]
    return Net(4, [w.seams[e] for e in keep], [w.way[e] for e in keep])


def wall():
    """One wall of it: three corners, two seams at each."""
    w = whole()
    keep = [e for e, x in enumerate(w.seams) if max(x) < 3]
    return Net(3, [w.seams[e] for e in keep], [w.way[e] for e in keep])


def ports(n=8):
    """The net of four ports in the most compact box with n corners, closed on itself. Lengths in quarters of its cube."""
    box = np.array({4: ((0, 2, 2), (4, 2, 2), (4, 4, 0)), 6: ((0, 2, 2), (4, 2, 2), (6, 6, 0)), 8: ((4, 0, 0), (0, 4, 0), (0, 0, 4)), 10: ((2, 4, 2), (6, 4, 2), (10, 10, 0))}[n])
    ways = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)])

    def home(p):
        x = np.linalg.solve(box.T, p)
        return tuple(int(round(y)) for y in (x - np.floor(x + 1e-9)) @ box)
    A = sorted({home(np.dot(m, ((0, 2, 2), (2, 0, 2), (2, 2, 0)))) for m in itertools.product(range(n), repeat=3)})
    assert len(A) == n // 2

    def seam(p, k):                                     # from corner p of the first kind along way k
        return 4 * A.index(home(p)) + k
    seams = [(i, n // 2 + A.index(home(p + d - ways[0]))) for i, p in enumerate(A) for d in ways]           # a corner of the second kind goes by the one it has ways[0] to
    rings = {}
    for p, (i, j, k) in itertools.product(A, itertools.permutations(range(4), 3)):
        ring = [(seam(p, i), 1), (seam(p + ways[i] - ways[j], j), -1), (seam(p + ways[i] - ways[j], k), 1), (seam(p + ways[k] - ways[j], i), -1), (seam(p + ways[k] - ways[j], j), 1), (seam(p, k), -1)]
        rings.setdefault(tuple(sorted(e for e, _ in ring)), ring)
    assert n != 8 or (len(rings) == 16 and all(len(set(r)) == 6 for r in rings))
    return Net(n, seams, [tuple(d) for _ in A for d in ways], rings.values() if n == 8 else ())


NETS = dict(four=four, whole=whole, wall=wall, kelvin=kelvin, ports=ports, **{f"ports{n}": lambda n=n: ports(n) for n in (4, 6, 10)})


def classes(net):
    """Sets of footprint signs that no turn of the piece, no change of all signs and no sign at a corner can tell apart: one of each, with its number."""
    n, where = net.n, {x: e for e, x in enumerate(net.seams)}

    def name(s):                                        # signs at corners used up so that all seams from corner 0 are +
        way = np.zeros((n, n), int)
        for (a, b), x in zip(net.seams, s):
            way[a, b], way[b, a] = x, -x
        way = way * np.r_[1, way[0, 1:]][:, None] * np.r_[1, way[0, 1:]][None]
        return tuple(int(way[x]) for x in net.seams)

    def odd(g):
        return sum(g[i] > g[j] for i, j in itertools.combinations(range(n), 2)) % 2
    out, seen = [], set()
    for s in net.choices():
        if name(s) in seen:
            continue
        orbit = set()
        for g in itertools.permutations(range(n)):
            if odd(g):
                continue
            t = [0] * len(s)
            for (a, b), x in zip(net.seams, s):
                t[where[tuple(sorted((g[a], g[b])))]] = x if g[a] < g[b] else -x
            orbit |= {name(t), name([-x for x in t])}
        seen |= orbit
        out.append((name(s), len(orbit)))
    return out


class Turning:
    """One row for each state of the ends, one column for each state of the parts (that of corner 0 first)."""
    wrong, count = 0., 0                                # co_angle.py clean: with which strength a crossing also turns its corners the wrong way round, and
                                                        # whether a corner counts a third of a cycle for each third of a turn (1, -1) or none (0)

    def __init__(self, net, own, kind=np.complex64, kinds=1, more=0):       # more: so many electrons more than positrons
        self.net, self.kind, n = net, kind, net.n
        sorts = [(4 * n * q + f, k) for q in range(kinds) for f in (0, 2 * n) for k in (0, 1)]                 # electron up, down, positron up, down
        if own == 0:                                    # corner by corner: empty, or one end of one sort
            state = np.zeros(1, np.int64)
            for c in range(n):
                state = (state[:, None] + np.array([0] + [1 << f + 2 * c + k for f, k in sorts])).ravel()
            state.sort()
        else:
            state = np.arange(1 << 4 * n * kinds, dtype=np.int64)
        for q in range(kinds):
            count = [sum((state >> 4 * n * q + k & 1).astype(np.int8) for k in range(f, f + 2 * n)) for f in (0, 2 * n)]
            state = state[count[0] - count[1] == more]
        self.states = st = state

        def where(x):
            """Places of these states in the list, -1 for one that is not in it."""
            i = np.searchsorted(st, x)
            return np.where(st[np.minimum(i, len(st) - 1)] == x, i, -1).astype(np.int32)
        self.at = np.array([sum((st >> f + 2 * c + k & 1).astype(np.int8) for f, k in sorts) for c in range(n)])
        self.even = 1 - 2 * (self.at % 2)

        def move(gone, new, amp):
            """Ends go, then ends come. With own = -1 each counts a minus for every earlier sort that stands at its corner at that moment."""
            ok = np.ones(len(st), bool)
            for k in gone:
                ok &= st >> k & 1 == 1
            for k in new:
                ok &= st >> k & 1 == 0
            col = np.flatnonzero(ok)
            now, sign = st[col].copy(), np.ones(len(col))
            for k, todo in [(k, -1) for k in gone] + [(k, 1) for k in reversed(new)]:
                if own < 0:
                    f, c, up = k // (2 * n) * 2 * n, k % (2 * n) // 2, k % 2            # its sort and its corner
                    for g, j in sorts[:sorts.index((f, up))]:
                        sign *= 1 - 2 * (now >> g + 2 * c + j & 1)
                now += todo * (1 << k)
            row = where(now)
            free = row >= 0
            return row[free], col[free], amp * sign[free]

        self.moves = []
        for e, (a, b) in enumerate(net.seams):
            steps, others, pairs = [], [], []
            for f, k in sorts:
                (others if f // (2 * n) % 2 else steps).extend([move((f + 2 * a + k,), (f + 2 * b + k,), 1j), move((f + 2 * b + k,), (f + 2 * a + k,), -1j)])
            for q, (i, j) in itertools.product(range(0, 4 * n * kinds, 4 * n), ((a, b), (b, a))):               # an electron at i and a positron at j, or both gone
                for k, l in itertools.product((0, 1), repeat=2):
                    if abs(net.turn[e][k, l]) > 1e-12:
                        r, c, v = move((), (q + 2 * i + k, q + 2 * n + 2 * j + l), 1j * net.turn[e][k, l])
                        pairs += [(r, c, v), (c, r, v.conj())]
            self.moves.append([sp.csr_matrix((np.concatenate([x[2] for x in m]).astype(kind), (np.concatenate([x[0] for x in m]), np.concatenate([x[1] for x in m]))),
                                             shape=(len(st),) * 2) for m in (steps, others, pairs)])

        self.fast = kernel(kind)

    def ready(self, s, step, pair, price, second=0., mirror=1):
        """second: what the second end at one corner costs beside its price, the third twice that. mirror -1: a positron steps with the other sign."""
        self.over = [(-step[e] * s[e] * (m[0] + mirror * m[1]) + pair[e] * s[e] * m[2]).astype(self.kind) for e, m in enumerate(self.moves)]
        self.still = (np.asarray(price)[:, None] * self.at + second * self.at * (self.at - 1) / 2).sum(0).astype(self.kind)[:, None]

    def turned(self, psi, c, two):
        """The part at corner c changed by the first of two tables where the corner is even, by the second where it is odd."""
        table = np.asarray(two, self.kind)[self.at[c] % 2]
        return np.einsum("rij,rajb->raib", table, psi.reshape(len(psi), 1 << c, 2, -1)).reshape(psi.shape)

    def times(self, psi, angle):
        """angle: one for each corner, or two for each seam, one at either end."""
        out, w = self.still * psi, np.exp(2j * np.pi / 3 * self.count)
        for e, (a, b) in enumerate(self.net.seams):
            one = [[np.cos(x / 2) * np.eye(2) - 1j * way * np.sin(x / 2) * np.tensordot(tip, SIGMA, 1) for way in ways]
                   for tip, ways, x in zip(self.net.tips[e], ((1, -1), (-1, 1)), angle[e] if np.ndim(angle) == 2 else (angle[a], angle[b]))]
            if self.wrong or self.count:
                one = [[w * x + self.wrong * w.conjugate() * y, w.conjugate() * y + self.wrong * w * x] for x, y in one]
            if not self.fast:
                out += self.over[e] @ self.turned(self.turned(psi, a, one[0]), b, one[1])
                continue
            m = np.array([np.kron(one[0][i], one[1][j]) for i in (0, 1) for j in (0, 1)]).astype(self.kind)          # corner a and corner b, each even or odd before
            H, n = self.over[e], self.net.n
            which = (2 * (1 - self.at[a] % 2) + (1 - self.at[b] % 2)).astype(np.uint8)                              # known from what they are after
            self.fast(*map(ctypes.c_int, psi.shape), *(x.ctypes.data_as(ctypes.c_void_p) for x in (H.indptr, H.indices, H.data, which, m)),
                      ctypes.c_int(n - 1 - a), ctypes.c_int(n - 1 - b), psi.ctypes.data_as(ctypes.c_void_p), out.ctypes.data_as(ctypes.c_void_p))
        return out

    def level(self, degrees, most=600, close=None):
        """The lowest level for one corner, by Lanczos' way with three vectors: always from above, and until it moves by less than close in twelve rounds.
        degrees: one angle for all corners, or one for each."""
        angle, close = np.broadcast_to(np.radians(degrees), self.net.n), close or (1e-6 if self.kind == np.complex64 else 1e-11)
        rng = np.random.default_rng(157)
        v = (rng.normal(size=(len(self.states), 1 << self.net.n)) + 1j * rng.normal(size=(len(self.states), 1 << self.net.n))).astype(self.kind)
        v /= np.linalg.norm(v)
        old, a, b, seen = np.zeros_like(v), [], [], []
        for k in range(most):
            u = self.times(v, angle)
            a.append(float(np.vdot(v, u).real))
            u -= self.kind(a[-1]) * v
            if b:
                u -= self.kind(b[-1]) * old
            b.append(float(np.linalg.norm(u)))
            if k > 15 and k % 4 == 0:
                seen.append(float(np.linalg.eigvalsh(np.diag(a) + np.diag(b[:-1], 1) + np.diag(b[:-1], -1))[0]) / self.net.n)
                if len(seen) > 3 and seen[-4] - seen[-1] < close:
                    self.rounds = k + 1
                    return seen[-1]
            old, v = v, u / self.kind(b[-1])
        raise RuntimeError("no level found")


def apart(net, s, step, pair, price):
    """Worked without parts: ends that exclude each other wherever they stand, never two at one corner, ring signs from s. All states with no charge."""
    n, states = net.n, {}
    for at in itertools.product(range(5), repeat=n):    # 0 empty, 1 and 2 an electron, 3 and 4 a positron
        if sum(x in (1, 2) for x in at) == sum(x > 2 for x in at):
            states[at] = len(states)
    r, c, v = [], [], []

    def go(at, moves):
        """Dirac's rule: every end that goes or comes counts a minus for each end that stands before it, corner by corner."""
        at, sign = list(at), 1
        for i, x in moves:
            sign *= (-1) ** sum(y > 0 for y in at[:i])
            at[i] = x
        return tuple(at), sign
    for at, col in states.items():
        r.append(col), c.append(col), v.append(sum(price[i] for i in range(n) if at[i]))
        for e, (a, b) in enumerate(net.seams):
            for i, j, first in ((a, b, 1), (b, a, -1)):
                if at[i] and not at[j]:
                    new, sign = go(at, ((i, 0), (j, at[i])))
                    r.append(states[new]), c.append(col), v.append(-step[e] * s[e] * sign)
                if not at[i] and not at[j]:
                    for k, l in itertools.product((0, 1), repeat=2):                # an electron at i and a positron at j
                        amp = first * s[e] * pair[e] * net.turn[e][k, l]
                        if amp:
                            new, sign = go(at, ((j, 3 + l), (i, 1 + k)))
                            r += [states[new], col]
                            c += [col, states[new]]
                            v += [amp * sign, np.conj(amp) * sign]
    H = sp.csr_matrix((v, (r, c)), shape=(len(states),) * 2)
    assert abs(H - H.getH()).max() < 1e-12
    return float(sp.linalg.eigsh(H, k=1, which="SA", tol=1e-9)[0][0]) / n


# ---------------------------------------------------------------- many kinds, by adding up what a small change of the angle can win

def foam(L):
    """Kelvin's foam in a box of L cubes a side, closed with a minus each way so that no wave stands still."""
    from co_settle import STEPS, corner
    places = [p for p in itertools.product(range(4 * L), repeat=3) if corner(p)]
    at, seams, way, sign = {p: k for k, p in enumerate(places)}, [], [], []
    for i, p in enumerate(places):
        for d in STEPS:
            q = np.array(p) + d
            if tuple(d) > (0, 0, 0) and corner(q):
                seams.append((i, at[tuple(int(x) for x in q % (4 * L))]))
                way.append(d)
                sign.append(1 if all(0 <= x < 4 * L for x in q) else (-1) ** sum(not 0 <= x < 4 * L for x in q))
    return len(places), seams, way, sign


def held(kinds, L, t=.75):
    """How firmly a third of a turn is held, for one corner, in pairs per radian squared: the loss of steps and pairs, less the most that mixing can win."""
    n, seams, way, sign = foam(L)
    ports = [[e for e, x in enumerate(seams) if c in x] for c in range(n)]
    assert all(len(p) == 4 for p in ports)

    def one(e):
        """Steps and pairs over one seam, as a table for electrons and the places that positrons leave."""
        a, b = seams[e]
        n1 = np.array(way[e]) / np.linalg.norm(way[e])
        m, turn = np.zeros((8, 8), complex), np.tensordot(n1, SIGMA, 1) @ np.array([[0, 1], [-1, 0]])
        m[0:2, 2:4] = m[2:4, 0:2] = -t * np.eye(2)
        m[4:6, 6:8] = m[6:8, 4:6] = t * np.eye(2)
        m[0:2, 6:8], m[2:4, 4:6] = turn, -turn
        m[6:8, 0:2], m[4:6, 2:4] = turn.conj().T, -turn.conj().T
        return sign[e] * m, np.r_[2 * a, 2 * a + 1, 2 * b, 2 * b + 1, 2 * n + 2 * a, 2 * n + 2 * a + 1, 2 * n + 2 * b, 2 * n + 2 * b + 1]
    H = np.diag(np.r_[np.full(2 * n, 4. * t), np.full(2 * n, -4. * t)]).astype(complex)
    for e in range(len(seams)):
        m, k = one(e)
        H[np.ix_(k, k)] += m
    w, v = np.linalg.eigh(H)
    sea, rest = v[:, w < 0], v[:, w > 0]
    cross = sum(np.trace(sea[k].conj().T @ m @ sea[k]).real for m, k in map(one, range(len(seams)))) / n
    rows = []
    for e, f in itertools.combinations(ports[0], 2):
        (m1, k1), (m2, k2) = one(e), one(f)
        B = sea.conj().T[:, k1] @ m1 @ rest[k1] - sea.conj().T[:, k2] @ m2 @ rest[k2]
        F = H.copy()
        F[np.ix_(k1, k1)] -= 2 * m1
        F[np.ix_(k2, k2)] -= 2 * m2
        x = np.linalg.eigvalsh(F)
        mean = np.trace(sea[k1].conj().T @ m1 @ sea[k1]).real - np.trace(sea[k2].conj().T @ m2 @ sea[k2]).real
        rows.append(dict(spread=float(np.sum(np.abs(B) ** 2)), mean=float(mean), costs=float(x[x < 0].sum() - w[w < 0].sum())))
    loss = -cross / 2
    win = float(np.mean([r["spread"] / r["costs"] for r in rows]))
    return dict(kinds=kinds, L=L, step=t, energy=float((w[w < 0].sum() + 2 * n * 4 * t) / n), crossing=float(cross), loss=loss, win=win, firm=kinds * loss - win, rows=rows)


if __name__ == "__main__":
    what, arg = sys.argv[1], sys.argv[2:]
    name = f"angle_{'_'.join(sys.argv[1:])}.json"
    if what == "slope":
        net, rows = four(), []
        table = Turning(net, -1, np.complex128)
        for d in range(int(arg[0])):
            rng = np.random.default_rng([157, d])
            step, pair = .75 * rng.uniform(.7, 1.3, 6), rng.uniform(.7, 1.3, 6)
            price = np.array([sum(step[e] for e, x in enumerate(net.seams) if c in x) for c in range(4)])
            for s, _ in classes(net):
                table.ready(s, step, pair, price)
                E = {x: table.level(x) for x in (118, 119, 120, 121, 122)}
                free = min(exclude(net, u, step, pair, price)[0] for u in net.choices())
                deg = np.pi / 180
                rows.append(dict(draw=d, signs=s, level=E[120], exclude=float(free), slope=(E[121] - E[119]) / (2 * deg), wide=(E[122] - E[118]) / (4 * deg), bend=(E[121] + E[119] - 2 * E[120]) / deg ** 2))
                print(rows[-1], flush=True)
        save(name, rows)
    elif what == "curve":
        net = whole() if arg[0] == "whole" else four()
        t, price, own, which = float(arg[1]), float(arg[2]), int(arg[3]), int(arg[4])
        step, pair, light = even(net, t)
        s, many = classes(net)[which]
        table, mirror = Turning(net, own), -1 if arg[-1] == "other" else 1
        table.ready(s, step, pair, np.full(net.n, price), mirror=mirror)
        free = min(exclude(net, u, step, pair, np.full(net.n, price))[0] for u in net.choices())
        rows = []
        for x in (float(a) for a in arg[5:] if a != "other"):
            rows.append((x, table.level(x)))
            print(f"{arg[0]}, step {t:g}, price {price:g} (light at {light[0]:g}), two at one corner {own:+d}, positrons {mirror:+d}, signs {which} ({many} alike): {x:g} degrees {rows[-1][1]:.4f}; ends that exclude {free:.4f}", flush=True)
        save(name, dict(piece=arg[0], step=t, price=price, own=own, mirror=mirror, signs=s, exclude=float(free), rows=rows))
    elif what == "clean":
        net, price, rows = whole() if arg[0] == "whole" else four(), float(arg[1]), []
        table, (step, pair, _) = Turning(net, -1), even(net, .75)
        for table.wrong in map(float, arg[2:]):
            for home, degrees, table.count in ((1, 0., 0), (2, 120., 0), (2, 120., 1), (2, 120., -1)):
                if table.wrong or table.count == 0:             # with a clean click all three ways of counting are one
                    for k, (s, _) in enumerate(classes(net)):
                        table.ready(s, step, pair, np.full(net.n, price))
                        rows.append(dict(wrong=table.wrong, home=home, count=table.count, signs=k, level=table.level(degrees)))
            best = {(home, c): min(x["level"] for x in rows if (x["wrong"], x["home"], x["count"]) == (table.wrong, home, c)) for home, c in {(x["home"], x["count"]) for x in rows if x["wrong"] == table.wrong}}
            print(f"{arg[0]}, price {price:g}, the wrong way round with {table.wrong:g}: home after one full turn {best[1, 0]:.4f}, after two {({c: round(E, 4) for (home, c), E in sorted(best.items()) if home == 2})}", flush=True)
        save(name, rows)
    elif what in ("room", "drawn"):
        if what == "room":
            net, which, mirror = NETS[arg[0]](), int(arg[3]), int(arg[4])
            (step, pair, _), price, angles = even(net, float(arg[1])), np.full(net.n, float(arg[2])), list(map(float, arg[5:]))
        else:
            net, which, mirror, angles = kelvin(), 0, 1, (0., 60., 90., 120., 150., 180.)
            rng = np.random.default_rng([157, 6, int(arg[0])])
            step, pair = .75 * rng.uniform(.7, 1.3, 12), rng.uniform(.7, 1.3, 12)
            price = np.array([sum(step[e] for e, x in enumerate(net.seams) if c in x) for c in range(6)])
        if arg[0] != "ports":
            s = [v[0] for _, v in sorted(net.sorted(1j).items())][which]
        else:                                           # drawn by lot
            s = tuple(int(x) for x in np.random.default_rng([157, 8, which]).choice([1, -1], len(net.seams)))
        table, rows = Turning(net, 0), []
        table.ready(s, step, pair, price, mirror=mirror)
        for x in angles:
            rows.append((x, table.level(x)))
            print(" ".join(sys.argv[1:7]), f"walls {net.wall_signs(s, 1j)}: {x:g} degrees {rows[-1][1]:.5f}", flush=True)
        save(name, dict(what=arg, signs=s, rows=rows))
    elif what == "apart":
        net, rows = NETS[arg[0]](), []
        step, pair, _ = even(net, .75)
        price, table = np.full(net.n, 3.), Turning(net, 0, np.complex128)
        sets = [v[0] for _, v in sorted(net.sorted(1j).items())] if net.walls else [s for s, _ in classes(net)]
        want = sorted({round(apart(net, s, step, pair, price), 7) for s in net.choices()})
        for s in sets:
            table.ready(s, step, pair, price)
            E = table.level(120)
            rows.append((s, E, min(want, key=lambda w: abs(w - E))))
            print(rows[-1], flush=True)
        save(name, dict(rows=rows, want=want))
    elif what == "wall":
        net, kinds, rows = wall(), int(arg[0]), []
        table = Turning(net, -1, np.complex64 if kinds > 1 else np.complex128, kinds)
        for price in map(float, arg[1:]):
            step, pair, _ = even(net, .75)
            for s in ((1, 1, 1), (1, 1, -1)):
                table.ready(s, step, pair, np.full(3, price))
                E = {x: table.level(x) for x in (0, 60, 110, 120, 130, 180)}
                rows.append(dict(kinds=kinds, price=price, signs=s, level=E, bend=(E[110] + E[130] - 2 * E[120]) / np.radians(10) ** 2))
                print(rows[-1], flush=True)
        save(name, rows)
    else:
        rows = [held(int(arg[0]), L) for L in (2, 3)]
        for r in rows:
            print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items() if k != "rows"}, [{k: round(v, 3) for k, v in x.items()} for x in r["rows"]], flush=True)
        save(name, rows)
