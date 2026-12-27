"""What may a corner cost that is wound up by a full turn? (question 157i, Q2440 on)

A corner is a plain body that hangs on its four seams. It can sit in twelve ways, and it remembers one full turn (Dirac's belt; Grant's words of 25 December, 18:39Z: bonds that
"remember the twist, but converge with 2 full rotations"). A crossing clicks it on by a third of a turn about the seam crossed, forward if the number of ends at the corner was
even, else back (section 9CX, question 157c). There a wound-up corner cost nothing, so each corner kept its sort for life: home after one full turn, or after two.
Here it costs: nought at rest, T for one full turn, and in between by the angle, either as the cosine of half the angle (cos) or as the angle squared (square). A third
law, added after: T wherever a corner has come the long way round, and nothing else (long). At a very high T no corner is ever wound up, but it may sit where it likes.
Which seams are lit fixes how a corner sits. So the memory is one bit for each corner: this way round, or that with one full turn more.

Usage: co_twist.py cost law net T ...              the vacuum: its level, how much of each corner is home only after two full turns, how definite the ring round each wall is
                                                   (Q2440, Q2441, Q2444, Q2445)
       co_twist.py trade law net T ...             two electrons more: do two that trade places count a minus beside one alone? All walls of three corners, both ways
                                                   round (Q2442, Q2443)
       co_twist.py kinds law net many T ...        the vacuum with so many kinds of particle at once (Q2446)
       co_twist.py wrong net                       nothing for a full turn: what corners of the first sort cost the vacuum, and rings of the other sign
                                                   (added after the first runs, to see what gives way first)
       co_twist.py bound law net T ...             any number of kinds N, a full turn costs N T: how many corners can be of the first sort at the most, how definite the
                                                   rings are at the least (added after the first runs; strict on the piece, see the result note). With the word
                                                   blind at the end the search for the lowest level starts from noise alone, to see that nothing lower was missed
       co_twist.py ties net                        the law cos is the same as one bit at each corner that is tied to each of its four seams with a quarter of T
       co_twist.py check net                       nothing for a full turn: against ends that exclude each other everywhere, and that ring moves cost nothing
Unit: a pair, three quarters of hbar c over a seam. Step 0.75, price 3. A kind of particle comes with its opposite and two spins. A minus for two different ends at one
corner is put in, never two alike there. Net: four, ports4, whole or wall, see co_angle.py.
"""
import ctypes
import itertools
import pathlib
import subprocess
import sys
import tempfile

import numpy as np
import scipy.linalg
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


def kernel(text=KERNEL, name="crossings"):
    where = pathlib.Path(tempfile.mkdtemp())
    (where / "twist.c").write_text(text)
    subprocess.run(["cc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", "-o", where / "twist.so", where / "twist.c"], check=True)
    return getattr(ctypes.CDLL(str(where / "twist.so")), name)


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
        self.sits = np.array([[np.trace(m @ q).real / 2 for m in (np.eye(2), *1j * SIGMA)] for q in sits])  # the nearer way round, as four numbers of length one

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
        if law == "long":
            return (c < -1e-9).astype(float)
        return (1 - c) / 2 if law == "cos" else (np.arccos(np.clip(c, -1, 1)) / np.pi) ** 2


class Wound:
    """All states with so many electrons more than positrons: which ends are there and which seams are lit, the rows (four bits for the ends at each corner, then the
    seams), and the sorts of the corners, the columns: bit c is 1 where corner c is home only after two full turns. A corner wound by a full turn is the difference
    of its two sorts, one at rest their sum."""

    def __init__(self, net, step, pair, price, more=0, kinds=1, odd_ones=0, most=None):
        n, S, m = net.n, len(net.seams), 4 * kinds
        self.most = most                                                                    # with a number here no more ends at once than that
        self.net, self.n, self.ends, self.at = net, n, m, [[e for e, x in enumerate(net.seams) if a in x] for a in range(n)]
        self.body = [Body([net.tips[e][0] if net.seams[e][0] == a else -net.tips[e][1] for e in self.at[a]]) for a in range(n)]
        ends = np.zeros(1, np.int64)
        for q in range(kinds):                                                              # kind by kind as many electrons as positrons, but for those more of the first
            one = np.arange(1 << 4 * n, dtype=np.int64)
            one = one[sum((1 if s < 2 else -1) * (one >> 4 * a + s & 1).astype(np.int8) for a in range(n) for s in range(4)) == (0 if q else more)]
            ends = (ends[:, None] | sum((one >> 4 * a & 15) << m * a + 4 * q for a in range(n))[None]).ravel()
            if most is not None:
                ends = ends[np.bitwise_count(ends) <= most]
        lit = np.arange(1 << S, dtype=np.int64)
        odd = lambda x, bits: sum((x >> k & 1).astype(np.int8) for k in bits) % 2
        need = sum(odd(ends, range(m * a, m * a + m)).astype(np.int64) << a for a in range(n))  # a corner with an odd number of ends has an odd number of lit seams
        have = sum(odd(lit, self.at[a]).astype(np.int64) << a for a in range(n)) ^ odd_ones  # corners with an odd number of others' ends, which stay where they are
        self.states = np.sort(np.concatenate([(ends[need == k][:, None] | lit[have == k][None] << m * n).ravel() for k in np.unique(have)]))
        self.still = sum(price[a] * np.bitwise_count(self.states >> m * a & (1 << m) - 1).astype(float) for a in range(n))
        self.lit = [sum((self.states >> m * n + e & 1).astype(np.int8) << k for k, e in enumerate(self.at[a])) for a in range(n)]
        rows, cols, vals, turns = [], [], [], []
        for e, (a, b) in enumerate(net.seams):
            todo = [((a, s), (b, s), (1, 0), 1j * step[e]) for s in range(m)]
            todo += [((i, q + k), (j, q + 2 + l), (0, 0), -1j * pair[e] * net.turn[e][k, l]) for q in range(0, m, 4) for i, j in ((a, b), (b, a))
                     for k, l in itertools.product((0, 1), repeat=2) if abs(net.turn[e][k, l]) > 1e-12]
            for p, q, before, amp in todo:
                i, j, sign, wound = self.crossing(p, q, before, e)
                rows.extend([j, i]), cols.extend([i, j]), vals.extend([amp * sign, np.conj(amp) * sign]), turns.extend([wound, wound])
        r = np.concatenate(rows)
        o = np.argsort(r, kind="stable")
        self.start = np.r_[0, np.cumsum(np.bincount(r, minlength=len(self.states)))].astype(np.int32)
        self.place, self.val, self.wound = np.concatenate(cols)[o].astype(np.int32), np.concatenate(vals)[o], np.concatenate(turns)[o].astype(np.uint8)
        self.shape, self.sorts = (len(self.states), 1 << n), np.arange(1 << n)
        both = np.arange(1 << n)[:, None] & np.arange(1 << n)[None]
        self.sign = 1. - 2 * (np.bitwise_count(both) & 1)                                   # corners wound by a full turn, sorts
        self.fast, self.push = kernel(), None

    def crossing(self, p, q, before, e, among=None):
        """State p[1] at corner p[0] and state q[1] at corner q[0] go or come over seam e; before: on or off, as they are at first. From which rows to which, with
        what sign (one for each other end between the two in the row), and which corners are wound by a full turn more."""
        st, m = self.states, self.ends
        i = np.arange(len(st)) if among is None else among
        ok = (st[i] >> m * p[0] + p[1] & 1 == before[0]) & (st[i] >> m * q[0] + q[1] & 1 == before[1])
        assert among is None or ok.all()
        i = i[ok].astype(np.int64)
        x, minus, wound = st[i], np.zeros(len(i), np.int64), np.zeros(len(i), np.int64)
        for c, s in (p, q):
            minus ^= np.bitwise_count(x >> m * c + s + 1 & (1 << m - 1 - s) - 1).astype(np.int64) & 1
            wound |= self.body[c].round[self.lit[c][i], self.at[c].index(e)].astype(np.int64) << c
        to = x ^ (1 << m * p[0] + p[1] | 1 << m * q[0] + q[1] | 1 << m * self.n + e)
        j = np.searchsorted(st, to)
        if self.most is not None:
            here = st[np.minimum(j, len(st) - 1)] == to
            i, j, minus, wound = i[here], j[here], minus[here], wound[here]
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
        if self.push is not None:
            out += self.push(psi)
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

    def lowest(self, first=None, close=1e-10, most=1500, level_only=False, seed=2440):
        """The lowest state, by Lanczos' way with three vectors, gone through twice: first the level, then the state. And by how much it misses.
        A search for the next level needs another seed: from the same start a twin of the lowest has no share in it (found by the blind check of section 9MA)."""
        rng = np.random.default_rng(seed)
        v = rng.normal(size=self.shape) + 1j * rng.normal(size=self.shape)
        if first is not None:
            v = v / np.linalg.norm(v) * .03 + first
        start = v / np.linalg.norm(v)
        a, b, seen, best = [], [], [], None
        for out in (False, True):
            old, v = np.zeros_like(start), start.copy()
            psi = best[0] * v if out else None
            for k in range(len(best) if out else most):
                u = self.times(v).reshape(self.shape)
                if not out:
                    a.append(float(np.vdot(v, u).real))
                u -= a[k] * v
                if k:
                    u -= b[k - 1] * old
                if not out:
                    b.append(float(np.linalg.norm(u)))
                    if k > 20 and k % 5 == 0:
                        E, w = scipy.linalg.eigh_tridiagonal(a, b[:-1], select="i", select_range=(0, 0))
                        seen.append(float(E[0]))
                        if len(seen) > 3 and seen[-4] - seen[-1] < close:
                            if level_only:
                                return float(E[0])
                            best = w[:, 0]
                            break
                elif k + 1 < len(best):
                    psi += best[k + 1] * u / b[k]
                old, v = v, u / b[k]
            else:
                assert out, "no level found"
        psi /= np.linalg.norm(psi)
        u = self.times(psi).reshape(self.shape)
        E = float(np.vdot(psi, u).real)
        return E, psi, float(np.linalg.norm(u - E * psi))

    # ---------------------------------------------------------------- what is read off

    def favor(self, wrong, loose, values):
        """Take off so much for each corner of the first sort, and so much for the mean ring that has lost its value (values: that of each ring at no cost)."""
        sorts = self.sorts
        first = wrong * (self.n - np.bitwise_count(sorts).astype(float))
        rings = []
        for t, value in zip(self.rings(), values):
            twice = np.prod([1 - 2. * (sorts >> c & 1) for c, _, _ in t], axis=0)                # a ring move done twice winds each of its corners by one full turn
            rings.append((t, loose / len(values) * (np.conj(value) + value * twice) / 2))   # its part that is a plain number, +1 at no cost
        self.push = lambda psi: sum((self.ring(t, psi) * f for t, f in rings if loose), -first * psi)

    def two(self, psi, c):
        """How much of corner c is home only after two full turns."""
        return float((abs(psi[:, self.sorts >> c & 1 == 1]) ** 2).sum())

    def rings(self):
        """The shortest rings: round each wall of three corners. If there is none, each pair of seams that join the same two corners, and one ring of four. Each as a
        list: a corner, the seam one comes by, the seam one leaves by."""
        if self.walls():
            return [[(c, self.seam(c, t[k - 1]), self.seam(c, t[(k + 1) % 3])) for k, c in enumerate(t)] for t in self.walls()]
        seams = [tuple(x) for x in self.net.seams]
        out = [[(x[0], e, f), (x[1], f, e)] for (e, x), (f, y) in itertools.combinations(enumerate(seams), 2) if set(x) == set(y)]
        t = next(t for t in itertools.permutations(range(self.n)) if all({t[k - 1], t[k]} in map(set, seams) for k in range(4)))
        return out + [[(c, self.seam(c, t[k - 1]), self.seam(c, t[(k + 1) % 4])) for k, c in enumerate(t)]]

    def ring(self, ring, psi):
        """A ring move: lit seams dark, dark ones lit, each corner clicked twice, no end moved."""
        w, wound = np.arange(len(self.states)), np.zeros(len(self.states), np.int64)
        flip = 0
        for c, e, f in ring:
            i, j = self.at[c].index(e), self.at[c].index(f)
            wound |= (self.body[c].round[self.lit[c], i] ^ self.body[c].round[self.lit[c] ^ 1 << i, j]).astype(np.int64) << c
            flip |= 1 << self.ends * self.n + f
        to = np.searchsorted(self.states, self.states ^ flip)
        out = np.empty_like(psi)
        for m in np.unique(wound):
            k = wound == m
            out[to[k]] = psi[k] * self.sign[m]
        return out

    def plain(self, sorts, first=None):
        """No cost for a full turn, and these corners of the second sort (bits), for good: the lowest level and state."""
        size, sign = self.shape[0], self.sign[:, [sorts]].copy()

        def act(v):
            v, out = np.ascontiguousarray(v, complex), self.still * v
            self.fast(ctypes.c_int(size), ctypes.c_int(1), *(x.ctypes.data_as(ctypes.c_void_p) for x in (self.start, self.place, self.val, self.wound, sign, v, out)))
            return out
        E, x = eigsh(LinearOperator((size, size), act, dtype=complex), k=1, which="SA", tol=1e-8, v0=np.random.default_rng(2).normal(size=size) + 0j if first is None else first, ncv=24)
        return float(E[0]), x[:, 0]

    def signs(self, sorts):
        """The same for each choice of the ring signs round the walls of three."""
        size, rows, moves = self.shape[0], [], []

        def ring(t, v):
            full = np.zeros(self.shape, complex)
            full[:, sorts] = v
            return self.ring(t, full)[:, sorts]

        rng = np.random.default_rng(1)
        v = rng.normal(size=size) + 0j
        for t in self.rings():
            to = ring(t, np.arange(size) + 1j).real                                         # where each row comes from; its sign from a second go
            how = ring(t, np.ones(size) + 0j).real
            place = np.rint(to * how).astype(np.int64)
            back = how * how[place]
            assert abs(back - back[0]).max() < 1e-12
            moves.append((place, how * (1 if back[0] > 0 else -1j)))                        # done twice it is no move, or a full turn: then with i
            assert np.allclose(moves[-1][1] * v[place], ring(t, v) * (1 if back[0] > 0 else -1j))
        for want in itertools.product((1, -1), repeat=len(moves)):
            u = v.copy()
            for (place, how), eta in zip(moves, want):
                u = (u + eta * how * u[place]) / 2
            if np.linalg.norm(u) < 1e-6 * np.linalg.norm(v):
                continue                                                                    # rings that close on each other don't allow it
            E, x = self.plain(sorts, u)
            rows.append((want, E, [float(np.vdot(x, how * x[place]).real) for place, how in moves]))
        return sorted(rows, key=lambda r: r[1])

    def seam(self, a, b):
        return next(e for e, x in enumerate(self.net.seams) if set(x) == {a, b})

    def walls(self):
        have = {frozenset(x) for x in self.net.seams}
        return [t for t in itertools.combinations(range(self.n), 3) if all(frozenset(p) in have for p in itertools.combinations(t, 2))]

    def path(self, V, held, empty, steps, s=0):
        """Electrons of one spin stand at the corners held, nobody else is there or at the empty ones. They cross as told. Table of the states V, before and after."""
        ok = np.ones(len(self.states), bool)
        for c, want in [(c, 1 << s) for c in held] + [(c, 0) for c in empty]:
            ok &= self.states >> self.ends * c & (1 << self.ends) - 1 == want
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


def rows_of(what, law, name, costs, many=1):
    """One row for each cost of a full turn, each lowest state with the one before as a start."""
    net = NETS[name]()
    step, pair, _ = even(net, .75)
    w, psi = Wound(net, step, pair, np.full(net.n, 3.), 2 if what == "trade" else 0, many), None
    for T in costs:
        w.wind(T, law)
        E, psi, miss = w.lowest(psi)
        row = dict(what=what, law=law, net=name, kinds=many, cost=T, level=E / net.n, miss=miss, two=[w.two(psi, c) for c in range(net.n)],
                   rings=[float(abs(np.vdot(psi, w.ring(t, psi)))) for t in w.rings()])
        w.wind(0, law)
        row["corners"] = E / net.n - float(np.vdot(psi, w.times(psi).reshape(w.shape)).real) / net.n  # what sits in wound-up corners, for each corner
        w.wind(T, law)
        text = f"{name}, {law}, {many} kind{'s' if many > 1 else ''}, a full turn costs {T:g}: level {row['level']:.6f} (misses by {miss:.0e}); home after two full turns {np.round(row['two'], 4)}; rings definite {np.round(row['rings'], 4)}"
        if what == "trade":
            row["trades"] = w.trades(psi[None])
            lone, both = np.array([r[3:] for r in row["trades"]]).T
            text += f"; two electrons more, all {len(both)} ways: one alone definite {lone.min():.4f} to {lone.max():.4f}, two that trade {both.min():.4f} to {both.max():.4f}, mean {both.mean():.4f}"
        print(text, flush=True)
        yield row


def one_of_each(net):
    """Sets of corners, as bits, one for each sort of set. On the pieces used here the corners are all alike and so are the seams."""
    out = {}
    for k in range(1 << net.n):
        out.setdefault((bin(k).count("1"), sum((k >> a & k >> b & 1) for a, b in net.seams)), k)
    return [out[k] for k in sorted(out)]


if __name__ == "__main__":
    what, arg = sys.argv[1], sys.argv[2:]
    if what == "ties":
        net = NETS[arg[0]]()
        for a in range(net.n):
            at = [e for e, x in enumerate(net.seams) if a in x]
            half = Body([net.tips[e][0] if net.seams[e][0] == a else -net.tips[e][1] for e in at]).half
            dark = np.array([4 - 2 * bin(L).count("1") for L in range(1 << len(at))]) / 4   # +1 for a dark seam, -1 for a lit one, a quarter of their sum; no fourth seam: dark
            print(f"{arg[0]}, corner {a}, {len(at)} seams: cosine of half the angle, up to a full turn, against a quarter of the sum over the four seams: off by at most {abs(abs(half) - abs(dark)).max():.0e}")
    elif what == "wrong":
        net = NETS[arg[0]]()
        step, pair, _ = even(net, .75)
        w = Wound(net, step, pair, np.full(net.n, 3.))
        w.wind(0, "cos")
        out = dict(corners=[], rings=[])
        for sorts in one_of_each(net):
            out["corners"].append((net.n - bin(sorts).count("1"), sorts, w.plain(sorts)[0]))
            print(f"{arg[0]}, {out['corners'][-1][0]} corners home after one full turn ({sorts:0{net.n}b}): {out['corners'][-1][2]:.6f} for the piece", flush=True)
            save(f"twist_wrong_{arg[0]}.json", out)
        for want, E, held in w.signs((1 << net.n) - 1):
            out["rings"].append((want, E))
            print(f"{arg[0]}, every corner home after two full turns, ring signs {want}: {E:.6f} for the piece; they hold to {min((a * b for a, b in zip(want, held)), default=1):.6f}", flush=True)
        save(f"twist_wrong_{arg[0]}.json", out)
    elif what == "bound":
        blind = arg[-1] == "blind"                                                           # start from noise alone: is there a lower level that the all-right vacuum hides?
        law, name, costs = arg[0], arg[1], [float(x) for x in arg[2:len(arg) - blind]]
        pushes = [("first", .2), ("rings", .1)] + [("first", .1), ("rings", .2), ("first", .3)] * (name != "ports4")
        net = NETS[name]()
        step, pair, _ = even(net, .75)
        n, price, all_right, seen = net.n, np.full(net.n, 3.), (1 << net.n) - 1, {}
        for odd_ones in one_of_each(net):
            if bin(odd_ones).count("1") % 2:
                continue
            w = Wound(net, step, pair, price, odd_ones=odd_ones)
            E, x = w.plain(all_right)
            first = np.zeros(w.shape, complex)
            first[:, all_right] = x
            seen[odd_ones] = w, E, first
        w, good, first = seen[0]
        values = [complex(np.vdot(first, w.ring(t, first))) for t in w.rings()]
        rise = 0.
        for w, _, first in seen.values():                                                   # what the corners of the all-right vacuum cost, in units of a full turn
            w.wind(1, law)
            rise = max(rise, float((abs(first[:, all_right]) ** 2 * w.mean).sum()))
        print(f"{name}, {law}: at no cost {np.round([x[1] for x in seen.values()], 6)} for the piece, wherever others stand; rings {np.round(values, 6)}; all right, it is wound up by {rise:.6f} full turns' worth", flush=True)
        for T in costs:
            row = dict(law=law, net=name, cost=T, good=good, rise=rise, first=[], rings=[])
            for key, push in pushes:
                levels = []
                for w, _, first in seen.values():
                    w.wind(T, law)
                    w.favor(push if key == "first" else 0, push if key == "rings" else 0, values)
                    levels.append(w.lowest(None if blind else first, close=1e-7, level_only=True))
                most = (good + T * rise - min(levels)) / push
                row[key].append((push, levels, most / n if key == "first" else -most))
                print(f"{name}, {law}, {T:g} for each kind, {key} pushed by {push:g}: levels {np.round(levels, 6)}; "
                      + (f"at the most {most / n:.4f} of the corners of the first sort" if key == "first" else f"mean ring at least {-most:.4f}"), flush=True)
                save(f"twist_{'blind' if blind else 'bound'}_{law}_{name}_{T:g}.json", row)
    elif what == "check":
        net = NETS[arg[0]]()
        step, pair, _ = even(net, .75)
        for more in (0, 2):
            w = Wound(net, step, pair, np.full(net.n, 3.), more)
            w.wind(0, "cos")
            E, psi, miss = w.lowest()
            want = free(net, step, pair, np.full(net.n, 3.), more)[0]
            print(f"{arg[0]}, {more} more, {w.shape[0]} by {w.shape[1]} states: {E:.8f}, ends that exclude {want:.8f}; home after two full turns:", [round(w.two(psi, c), 8) for c in range(net.n)],
                  "; a ring move changes the level by", max([float(abs(w.times(w.ring(t, psi)).reshape(w.shape) - E * w.ring(t, psi)).max()) for t in w.rings()], default=0.), flush=True)
            if more and w.walls():
                print("   one alone, two that trade:", sorted({tuple(np.round(r[3:], 6)) for r in w.trades(psi[None])}))
    else:
        many, costs = (int(arg[2]), arg[3:]) if what == "kinds" else (1, arg[2:])
        rows = []
        for row in rows_of(what, arg[0], arg[1], [float(x) for x in costs], many):
            rows.append(row)
            save(f"twist_{'_'.join(sys.argv[1:])}.json", rows)
