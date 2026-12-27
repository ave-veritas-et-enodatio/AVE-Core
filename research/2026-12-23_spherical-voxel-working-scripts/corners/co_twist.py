"""What may a corner cost that is wound up by a full turn? (question 157i, Q2440 on)

A corner is a plain body that hangs on its four seams. It can sit in twelve ways, and it remembers one full turn (Dirac's belt; Grant's words of 25 December, 18:39Z: bonds that
"remember the twist, but converge with 2 full rotations"). A crossing clicks it on by a third of a turn about the seam crossed, forward if the number of ends at the corner was
even, else back (section 9CX, question 157c). There a wound-up corner cost nothing, so each corner kept its sort for life: home after one full turn, or after two.
Here it costs: nought at rest, T for one full turn, and in between by the angle, either as the cosine of half the angle (cos) or as the angle squared (square).
Which seams are lit fixes how a corner sits. So the memory is one bit for each corner: this way round, or that with one full turn more.

Usage: co_twist.py cost law net price T ...        the vacuum: level, how much of each corner is of the other sort, how definite the ring round each wall is, next level
       co_twist.py trade law net price T ...       two electrons more: do two that trade places count a minus beside one alone? (all walls of three corners, both ways round)
       co_twist.py check net price                 nothing for a full turn: against ends that exclude each other everywhere, and that ring moves cost nothing
Unit: a pair, three quarters of hbar c over a seam. One kind of particle and its opposite, two spins. A minus for two different ends at one corner is put in.
"""
import ctypes
import itertools
import pathlib
import subprocess
import sys
import tempfile

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import LinearOperator, eigsh

from co_angle import NETS
from co_common import save
from co_flip import free
from co_settle import SIGMA, even

THIRD = 2 * np.pi / 3

# H psi without the costs. One column for each choice of sorts: a crossing that winds a corner by a full turn counts a minus there where that corner is home after two.
KERNEL = """
void crossings(int rows, int sorts, const int *start, const int *place, const double *val, const unsigned char *wound, const double *sign, const double *psi, double *out) {
    for (int r = 0; r < rows; r++) {
        double *o = out + 2L * sorts * r;
        for (int k = start[r]; k < start[r + 1]; k++) {
            const double a = val[2 * k], b = val[2 * k + 1], *x = psi + 2L * sorts * place[k], *s = sign + (long) sorts * wound[k];
            for (int q = 0; q < sorts; q++) { o[2 * q] += s[q] * (a * x[2 * q] - b * x[2 * q + 1]); o[2 * q + 1] += s[q] * (a * x[2 * q + 1] + b * x[2 * q]); }
        }
    }
}
"""


def kernel():
    where = pathlib.Path(tempfile.mkdtemp())
    (where / "twist.c").write_text(KERNEL)
    subprocess.run(["cc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", "-o", where / "twist.so", where / "twist.c"], check=True)
    return ctypes.CDLL(str(where / "twist.so")).crossings


def turn(v, angle):
    return np.cos(angle / 2) * np.eye(2) - 1j * np.sin(angle / 2) * np.tensordot(np.asarray(v, float), SIGMA, 1)


class Body:
    """One corner: for each pattern of lit seams how it sits, and which clicks bring one full turn more."""

    def __init__(self, ways):
        many, click = len(ways), [turn(v, THIRD) for v in ways]
        sits = [np.eye(2, dtype=complex)]
        for L in range(1, 1 << many):
            e = L.bit_length() - 1
            q = self.on(click, L ^ 1 << e, e) @ sits[L ^ 1 << e]
            sits.append(q if np.trace(q).real > -1e-9 else -q)                              # the nearer of the two ways round
        self.round = np.array([[self.sign(self.on(click, L, e) @ sits[L], sits[L ^ 1 << e]) for e in range(many)] for L in range(1 << many)], np.int8)
        self.half = np.array([np.trace(q).real / 2 for q in sits])                          # cosine of half the angle, for the nearer way round

    @staticmethod
    def on(click, L, e):
        return click[e] if bin(L).count("1") % 2 == 0 else click[e].conj().T

    @staticmethod
    def sign(p, q):
        s = np.trace(q.conj().T @ p).real / 2
        assert abs(abs(s) - 1) < 1e-12 and np.allclose(p, s * q)                            # the lit seams alone tell how it sits, up to a full turn
        return s < 0

    def cost(self, law):
        """For each pattern of lit seams and each way round: 0 at rest, 1 for one full turn."""
        c = np.stack([self.half, -self.half], 1)
        return (1 - c) / 2 if law == "cos" else (np.arccos(np.clip(c, -1, 1)) / np.pi) ** 2


class Wound:
    """All states with so many electrons more than positrons: which ends are there and which seams are lit, the rows (four bits for the ends at each corner, then the
    seams), and the sorts of the corners, the columns: bit c is 1 where corner c is home only after two full turns. A corner wound by a full turn is the difference
    of its two sorts, one at rest their sum."""

    def __init__(self, net, step, pair, price, more=0):
        n, S = net.n, len(net.seams)
        self.net, self.n, self.at = net, n, [[e for e, x in enumerate(net.seams) if a in x] for a in range(n)]
        self.body = [Body([net.tips[e][0] if net.seams[e][0] == a else -net.tips[e][1] for e in self.at[a]]) for a in range(n)]
        ends = np.arange(1 << 4 * n, dtype=np.int64)
        ends = ends[sum((1 if s < 2 else -1) * (ends >> 4 * a + s & 1) for a in range(n) for s in range(4)) == more]
        lit = np.arange(1 << S, dtype=np.int64)
        odd = lambda x, bits: sum(x >> k & 1 for k in bits) % 2
        need = sum(odd(ends, [4 * a + s for s in range(4)]) << a for a in range(n))         # a corner with an odd number of ends has an odd number of lit seams
        have = sum(odd(lit, self.at[a]) << a for a in range(n))
        self.states = np.sort(np.concatenate([(ends[need == k][:, None] | lit[have == k][None] << 4 * n).ravel() for k in np.unique(have)]))
        self.still = sum(price[a] * sum(self.states >> 4 * a + s & 1 for s in range(4)) for a in range(n)).astype(float)
        self.lit = [sum((self.states >> 4 * n + e & 1) << k for k, e in enumerate(self.at[a])) for a in range(n)]
        rows, cols, vals, turns = [], [], [], []
        for e, (a, b) in enumerate(net.seams):
            todo = [((a, s), (b, s), (1, 0), 1j * step[e]) for s in range(4)]
            todo += [((i, k), (j, 2 + l), (0, 0), -1j * pair[e] * net.turn[e][k, l]) for i, j in ((a, b), (b, a)) for k, l in itertools.product((0, 1), repeat=2)
                     if abs(net.turn[e][k, l]) > 1e-12]
            for p, q, before, amp in todo:
                i, j, sign, wound = self.crossing(p, q, before, e)
                rows.extend([j, i]), cols.extend([i, j]), vals.extend([amp * sign, np.conj(amp) * sign]), turns.extend([wound, wound])
        r = np.concatenate(rows)
        o = np.argsort(r, kind="stable")
        self.start = np.r_[0, np.cumsum(np.bincount(r, minlength=len(self.states)))].astype(np.int32)
        self.place, self.val, self.wound = np.concatenate(cols)[o].astype(np.int32), np.concatenate(vals)[o], np.concatenate(turns)[o].astype(np.uint8)
        self.shape = len(self.states), 1 << n
        both = np.arange(1 << n)[:, None] & np.arange(1 << n)[None]
        self.sign = 1. - 2 * (np.bitwise_count(both) & 1)                                   # corners wound by a full turn, sorts
        self.fast = kernel()

    def crossing(self, p, q, before, e, among=None):
        """State p[1] at corner p[0] and state q[1] at corner q[0] go or come over seam e; before: on or off, as they are at first. From which rows to which, with
        what sign (one for each other end between the two in the row), and which corners are wound by a full turn more."""
        st = self.states
        i = np.arange(len(st)) if among is None else among
        ok = (st[i] >> 4 * p[0] + p[1] & 1 == before[0]) & (st[i] >> 4 * q[0] + q[1] & 1 == before[1])
        assert among is None or ok.all()
        i = i[ok].astype(np.int64)
        x, minus, wound = st[i], np.zeros(len(i), np.int64), np.zeros(len(i), np.int64)
        for c, s in (p, q):
            for u in range(s + 1, 4):
                minus ^= x >> 4 * c + u & 1
            wound |= self.body[c].round[self.lit[c][i], self.at[c].index(e)].astype(np.int64) << c
        j = np.searchsorted(st, x ^ (1 << 4 * p[0] + p[1] | 1 << 4 * q[0] + q[1] | 1 << 4 * self.n + e))
        return i, j, 1 - 2. * minus, wound

    def wind(self, T, law):
        """What a corner costs: the mean of its two ways round, and half their difference, which is what mixes its two sorts."""
        self.mean, self.half = np.zeros(self.shape[0]), []
        for c in range(self.n):
            near, far = T * self.body[c].cost(law)[self.lit[c]].T
            self.mean += (near + far) / 2
            self.half.append((far - near) / 2)

    def times(self, psi):
        psi = np.ascontiguousarray(psi, complex).reshape(self.shape)
        out = (self.still + self.mean)[:, None] * psi
        self.fast(*map(ctypes.c_int, self.shape), *(x.ctypes.data_as(ctypes.c_void_p) for x in (self.start, self.place, self.val, self.wound, self.sign, psi, out)))
        for c, half in enumerate(self.half):
            if half.any():
                x, o = (y.reshape(len(y), -1, 2, 1 << c) for y in (psi, out))
                o -= half[:, None, None, None] * x[:, :, ::-1]
        return out.ravel()

    def low(self, many, first=None, tol=1e-9):
        size = self.shape[0] * self.shape[1]
        rng = np.random.default_rng(2440)
        v = rng.normal(size=size) + 1j * rng.normal(size=size)
        if first is not None:
            v = v / np.linalg.norm(v) * .01 + first.ravel()
        E, V = eigsh(LinearOperator((size, size), self.times, dtype=complex), k=many, which="SA", tol=tol, v0=v, ncv=max(3 * many, 24))
        o = np.argsort(E)
        return E[o], V[:, o].T.reshape(many, *self.shape)

    # ---------------------------------------------------------------- what is read off

    def two(self, psi, c):
        """How much of corner c is home only after two full turns."""
        return float((abs(psi[:, np.arange(1 << self.n) >> c & 1 == 1]) ** 2).sum())

    def ring(self, corners, psi):
        """A ring move round a wall of three corners: lit seams dark, dark ones lit, each corner clicked twice, no end moved."""
        w, wound = np.arange(len(self.states)), np.zeros(len(self.states), np.int64)
        flip = 0
        for k, c in enumerate(corners):
            e, f = (self.seam(c, corners[(k + d) % len(corners)]) for d in (-1, 1))         # comes by one, leaves by the other
            i, j = self.at[c].index(e), self.at[c].index(f)
            wound |= (self.body[c].round[self.lit[c], i] ^ self.body[c].round[self.lit[c] ^ 1 << i, j]).astype(np.int64) << c
            flip |= 1 << 4 * self.n + f
        to = np.searchsorted(self.states, self.states ^ flip)
        out = np.empty_like(psi)
        for m in np.unique(wound):
            k = wound == m
            out[to[k]] = psi[k] * self.sign[m]
        return out

    def seam(self, a, b):
        return next(e for e, x in enumerate(self.net.seams) if set(x) == {a, b})

    def walls(self):
        have = {frozenset(x) for x in self.net.seams}
        return [t for t in itertools.combinations(range(self.n), 3) if all(frozenset(p) in have for p in itertools.combinations(t, 2))]

    def path(self, V, held, empty, steps, s=0):
        """Electrons of one spin stand at the corners held, nobody else is there or at the empty ones. They cross as told. Table of the states V, before and after."""
        ok = np.ones(len(self.states), bool)
        for c, want in [(c, 1 << s) for c in held] + [(c, 0) for c in empty]:
            ok &= self.states >> 4 * c & 15 == want
        here = np.flatnonzero(ok)
        i, amp, wound = here, np.ones(len(here), complex), np.zeros(len(here), np.int64)
        for a, b in steps:
            e = self.seam(a, b)
            _, j, sign, w = self.crossing((a, s), (b, s), (1, 0), e, i)
            amp, wound, i = amp * sign * (1j if self.net.seams[e] == (a, b) else -1j), wound ^ w, j
        A = V[:, here]
        B = np.empty_like(A)
        for m in np.unique(wound):
            k = wound == m
            B[:, k] = V[:, i[k]] * self.sign[m]                                             # what is found where they arrive
        B = B.conj() * amp[None, :, None]
        flat = lambda x: x.reshape(len(V), -1)
        return flat(B) @ flat(A).T, flat(A).conj() @ flat(A).T

    def trades(self, V):
        rows = []
        for wall in self.walls():
            for one, two, three in itertools.permutations(wall):
                both, B = self.path(V, (one, two), (three,), ((two, three), (one, two), (three, one)))
                alone, A = self.path(V, (one,), (two, three), ((one, two), (two, three), (three, one)))
                lone = np.sqrt((np.vdot(alone, alone) / np.vdot(A, A)).real)
                rows.append((one, two, three, float(lone), float((np.vdot(alone, both) / np.vdot(A, B)).real / lone)))
        return rows


def alike(E, apart=1e-6):
    return int(np.sum(E < E[0] + apart))


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "check":
        net, x = NETS[sys.argv[2]](), float(sys.argv[3])
        step, pair, _ = even(net, .75)
        for more in (0, 2):
            w = Wound(net, step, pair, np.full(net.n, x), more)
            w.wind(0, "cos")
            E, V = w.low(8)
            want = free(net, step, pair, np.full(net.n, x), more)
            psi = V[0]
            print(f"{sys.argv[2]}, {more} more, {w.shape[0]} by {w.shape[1]} states: levels", np.round(E, 6), "; ends that exclude", np.round(want, 6), flush=True)
            print("  home after two:", [round(w.two(psi, c), 6) for c in range(net.n)], "; a ring move changes the level by", [float(abs(w.times(w.ring(t, psi)).reshape(w.shape) - E[0] * w.ring(t, psi)).max()) for t in w.walls()])
            if more:
                m = alike(E, 1e-5)
                print("  alike", m, "; one alone, two that trade:", [tuple(np.round(r[3:], 4)) for r in w.trades(V[:m])])
