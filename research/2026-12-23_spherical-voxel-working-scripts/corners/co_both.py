"""A voxel's corner that has neither half of the flip rule: does it get both by itself, and who pays for the part? (question 157y, Q2832 to Q2838)

Usage: co_both.py check                                  against co_settle.py (all corners finished), co_switch.py (all plain) and the slopes; many kinds against numbers by hand
       co_both.py signs net workers                      all sets of seam signs for finished corners, at most two pairs: the lowest one is used from then on
       co_both.py corner net around way degrees pairs start ...      one corner of a sort of its own in its best case, from these starts (0: up is up in space; 1, 2 ...: by lot; p2: from the best
                                                         that was found with at most two pairs; m0, m1 ...: from co_both_hand.py product), one after the other (Q2832 to Q2835).
                                                         net: kelvin or whole; around: finished or plain, any phase at each port of a corner that is
                                                         not finished, or finished-straight and plain-straight, no phases; way: + or -, what two unlike ends count at that corner;
                                                         degrees: how far its four ports are turned; pairs: no state with more pairs at once than that (0: none left out)
       co_both.py even net sort way degrees pairs start ...          all corners alike and free. sort: what a crossing may count at each port besides plus or minus and the quarter that all
                                                         have: none, nothing more; light, any phase, the opposite for positrons; alike, any phase, the same for both; any;
                                                         signs, plus or minus, one for electrons and one for positrons; with .n+ or so behind it another plain rule than q+;
                                                         twist, a turn of the spin that passes, about the corner's axis
       co_both.py ports net way pairs sort start ...             half a unit at every corner, all of one way, and each port free to turn it any way, downhill
       co_both.py body net way T J kappa units pairs degrees ...  a plain body on ties at one corner among finished ones, straight ports
       co_both.py seeds net pairs workers [rule mixed [starts]]    some corners finished, all others plain, straight ports: every way to choose them, axes and signs at their best (first with 2
                                                         pairs). rule, mixed: the plain rule between plain corners and next to finished ones, q or n for with or without the quarter, + or -
                                                         for the positrons' sign (q+ if not given)
       co_both.py kinds net kinds pairs way degrees ...           one corner among finished ones, straight ports, a few kinds of particle that share its half unit
       co_both.py rules net kinds pairs way rule degrees ...      the same with another plain rule for that corner's own four seams
       co_both.py crowd kinds way T J kappa units most degrees ...   that many kinds at once, one corner with its four seams, all pairs of a seam as one oscillator, and a
                                                         plain body on ties at the corner: its level angle by angle (Q2836, Q2837). units: turning states up to this j, -.5: half a unit for good; most: pairs
       co_both.py among finished kinds way T J kappa units most degrees ...   the same if so many of the four next corners are finished and the others plain
       co_both.py free kinds T J kappa units most start ...      the same for a minus, downhill from nearly no turn, ports free to turn any way
       co_both.py gear kinds way units most degrees ...      the same with the body in that gear for good and for nothing: what a gear costs can then be added by hand, for any price
       co_both.py few kinds pairs T J kappa units start ...      a few kinds in full on one corner, the minus given: a plain body on ties, from nearly no turn downhill, ports free to turn
                                                         any way; kappa: for one port and all kinds together

Four sorts of a corner. finished: a half unit, turned by a third of a turn about its seam by every end that passes, and a minus for two unlike ends that trade places there.
plain: four on/off switches, a plus for two unlike ends, nothing turned. Between them one half alone. A corner with a plus has its switches painted along an axis, one for
electrons and one for positrons; each of its ports may count any phase, one for electrons and one for positrons. The axes, the phases and the seams' signs are sought downhill:
the lowest state, then the mounts that suit this state best, and again. A level can only fall that way.
Unit: a pair, 619 kJ at a voxel distance of 1e-31 m, 1,769 J at 3.5e-29 m. One kind of particle and its opposite, two spins, step 0.75, price 3.
"""
import ctypes
import itertools
import multiprocessing
import pathlib
import subprocess
import sys
import tempfile

import numpy as np
import scipy.linalg
import scipy.optimize
import scipy.sparse as sp
from scipy.sparse.linalg import LinearOperator, eigsh

from co_common import OUT, load, save
from co_settle import FOUR, SIGMA, turned
from co_sheet import Plain
from co_sorts import spin
from co_switch import Switches, closed, flip_rule, pull, strengths, tables
from co_wind import places

STEP, PRICE = .75, 3.
# the plain rules of question 157w: with the quarter of a cycle or not, positrons stepping with the electrons' sign or against it. What each multiplies an electron's step, a positron's and the
# two ways to make a pair with, if the quarter is there otherwise. Without the quarter the two ways to make a pair have opposite signs.
RULES = {"q+": (1, 1, 1, 1), "q-": (1, -1, 1, 1), "n+": (-1j, -1j, -1j, 1j), "n-": (-1j, 1j, -1j, 1j)}

# seam: adds one seam to H psi; what a crossing does to the half units at its two corners goes by whether the corner is even or odd. seen: how much of each forward move is there.
KERNEL = """
typedef float real;
static void part(real *t, int parts, int bit, const real *u) {
    for (int p = 0; p < parts; p++) if (!(p >> bit & 1)) {
        real *x = t + 2 * p, *y = t + 2 * (p | 1 << bit);
        real a = u[0] * x[0] - u[1] * x[1] + u[2] * y[0] - u[3] * y[1], b = u[0] * x[1] + u[1] * x[0] + u[2] * y[1] + u[3] * y[0];
        real c = u[4] * x[0] - u[5] * x[1] + u[6] * y[0] - u[7] * y[1], d = u[4] * x[1] + u[5] * x[0] + u[6] * y[1] + u[7] * y[0];
        x[0] = a, x[1] = b, y[0] = c, y[1] = d;
    }
}
void seam(int rows, int parts, const int *start, const int *place, const real *val, const unsigned char *odd_a, const unsigned char *odd_b,
          const real *ta, const real *tb, int bit_a, int bit_b, const real *psi, real *out) {
    real t[2 * 1024];
    for (int r = 0; r < rows; r++) {
        if (start[r] == start[r + 1]) continue;
        for (int p = 0; p < 2 * parts; p++) t[p] = 0;
        for (int k = start[r]; k < start[r + 1]; k++) {
            const real vr = val[2 * k], vi = val[2 * k + 1], *x = psi + 2L * parts * place[k];
            for (int p = 0; p < 2 * parts; p += 2) { t[p] += vr * x[p] - vi * x[p + 1]; t[p + 1] += vr * x[p + 1] + vi * x[p]; }
        }
        if (bit_a >= 0) part(t, parts, bit_a, ta + 8 * odd_a[r]);
        if (bit_b >= 0) part(t, parts, bit_b, tb + 8 * odd_b[r]);
        real *o = out + 2L * parts * r;
        for (int p = 0; p < 2 * parts; p++) o[p] += t[p];
    }
}
void seen(int rows, int parts, const int *start, const int *place, const short *kind, const signed char *sign, const unsigned char *odd_a, const unsigned char *odd_b,
          const real *ta, const real *tb, int bit_a, int bit_b, const real *psi, double *G) {
    real t[2 * 1024];
    for (int r = 0; r < rows; r++) {
        if (start[r] == start[r + 1]) continue;
        for (int p = 0; p < 2 * parts; p++) t[p] = psi[2L * parts * r + p];
        if (bit_b >= 0) part(t, parts, bit_b, tb + 8 * (1 - odd_b[r]));          // back again
        if (bit_a >= 0) part(t, parts, bit_a, ta + 8 * (1 - odd_a[r]));
        for (int k = start[r]; k < start[r + 1]; k++) {
            if (kind[k] & 1) continue;
            const real *x = psi + 2L * parts * place[k];
            double a = 0, b = 0;
            for (int p = 0; p < 2 * parts; p += 2) { a += t[p] * x[p] + t[p + 1] * x[p + 1]; b += t[p] * x[p + 1] - t[p + 1] * x[p]; }
            G[kind[k] & ~1] += sign[k] * a, G[kind[k] | 1] += sign[k] * b;
        }
    }
}
"""


def built():
    where = pathlib.Path(tempfile.mkdtemp())
    (where / "both.c").write_text(KERNEL)
    subprocess.run(["cc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", "-o", where / "both.so", where / "both.c"], check=True)
    return ctypes.CDLL(str(where / "both.so"))


class Kinds:
    """All states of a few kinds of particle, each with as many positrons as electrons, at most so many pairs in all. The moves are listed as in co_switch.Switches. ways[c] < 0: any two unlike
    ends at corner c count a minus, whatever their kinds; else a plus. Ends at different corners count a plus."""

    def __init__(self, n, seams, kinds, pairs, ways):
        half = np.arange(1 << 2 * n, dtype=np.int64)
        many = np.bitwise_count(half)
        one = [(half[many == m][:, None] + (half[many == m] << 2 * n)[None]).ravel() for m in range(pairs + 1)]
        st, there = np.zeros(1, np.int64), np.zeros(1, int)
        for q in range(kinds):
            st, there = (np.concatenate([(st[there <= pairs - m][:, None] + (one[m] << 4 * n * q)[None]).ravel() for m in range(pairs + 1)]),
                         np.concatenate([np.repeat(there[there <= pairs - m] + m, len(one[m])) for m in range(pairs + 1)]))
        self.state = st = np.sort(st)
        at = lambda q, c, k, sort: 4 * n * q + 2 * n * sort + 2 * c + k
        here = [sum(1 << at(q, c, k, s) for q in range(kinds) for k in (0, 1) for s in (0, 1)) for c in range(n)]
        self.many = np.array([np.bitwise_count(st & here[c]) for c in range(n)], float)
        row, col, kind, sign = [], [], [], []

        def note(what, gone, new):
            ok = np.ones(len(st), bool)
            for b in gone:
                ok &= st >> b & 1 == 1
            for b in new:
                ok &= st >> b & 1 == 0
            who = np.flatnonzero(ok)
            to, minus = st[who], np.zeros(len(who), np.int8)
            for b in gone + new[::-1]:                  # the last one named acts first
                c = b % (2 * n) // 2
                if ways[c] < 0:
                    minus ^= (np.bitwise_count(to & here[c] & ((1 << b) - 1)) & 1).astype(np.int8)
                to = to ^ (1 << b)
            there = np.minimum(np.searchsorted(st, to), len(st) - 1)
            keep = st[there] == to
            who, there, g = who[keep].astype(np.int32), there[keep].astype(np.int32), 1 - 2 * minus[keep]
            row.extend((there, who)), col.extend((who, there)), kind.extend((np.full(len(who), 2 * what, np.int16), np.full(len(who), 2 * what + 1, np.int16))), sign.extend((g, g))
        for q, (e, (a, b)), l, k in itertools.product(range(kinds), enumerate(seams), (0, 1), (0, 1)):
            j = 16 * e + 2 * l + k
            note(j, (at(q, a, k, 0),), (at(q, b, l, 0),)), note(j + 4, (at(q, a, k, 1),), (at(q, b, l, 1),))
            note(j + 8, (), (at(q, a, l, 0), at(q, b, k, 1))), note(j + 12, (), (at(q, b, l, 0), at(q, a, k, 1)))
        row, col, kind, sign = (np.concatenate(x) for x in (row, col, kind, sign))
        o = np.argsort(row, kind="stable")
        self.row, self.col, self.kind, self.sign = row[o], col[o], kind[o], sign[o]


class Mixed:
    """A closed net with one kind in full, or a few. way[c]: -1 or +1, what two unlike ends at corner c count; part[c]: whether a half unit sits there, to be turned."""
    lib = None

    def __init__(self, name, way, part, pairs=0, kinds=1):
        Mixed.lib = Mixed.lib or built()
        self.name, (net, straight) = name, closed(name)
        self.net, self.n, self.at = net, net.n, places(net)[0]
        self.X1, self.X2, self.T = tables(net.way, straight)
        # nothing counted between corners: that is what the half units do, and they are here in full
        t = Switches(net.n, net.seams, pairs or None, way=[(1, w, w) for w in way]) if kinds == 1 else Kinds(net.n, net.seams, kinds, pairs, way)
        self.rows, self.still = len(t.state), (PRICE * t.many.sum(0)).astype(np.float32)[:, None]
        self.bit = np.cumsum(part) - 1
        self.parts, self.bit = 1 << int(np.sum(part)), [int(b) if p else -1 for b, p in zip(self.bit, part)]
        odd, seam = (t.many % 2).astype(np.uint8), t.kind // 32
        self.before = [1 - o for o in odd]              # a crossing changes odd and even, so it was the other way about before
        self.lists = []
        for e in range(len(net.seams)):
            k = np.flatnonzero(seam == e)
            self.lists.append((np.r_[0, np.cumsum(np.bincount(t.row[k], minlength=self.rows))].astype(np.int32), t.col[k].astype(np.int32), (t.kind[k] - 32 * e).astype(np.int16), t.sign[k].astype(np.int8)))

    def turns(self, degrees):
        """For each seam and end what a crossing does to the half unit there, for a corner that was even and one that was odd."""
        x = np.broadcast_to(np.radians(degrees), self.n) / 2
        return [[np.array([np.cos(x[c]) * np.eye(2) - 1j * w * np.sin(x[c]) * np.tensordot(tip, SIGMA, 1) for w in ways]).astype(np.complex64) for c, tip, ways in zip(self.net.seams[e], self.net.tips[e], ((1, -1), (-1, 1)))]
                for e in range(len(self.net.seams))]

    def amps(self, s, U, V):
        """What each forward move counts: an electron's step, a positron's, a pair with the electron at the seam's first corner, a pair with it at the second. U, V: mounts by seam and end."""
        unit = 1j * np.asarray(s)[:, None, None]
        (Ua, Ub), (Va, Vb), t = (U[:, 0], U[:, 1]), (V[:, 0], V[:, 1]), lambda x: x.transpose(0, 2, 1)
        return np.stack([-STEP * unit * (t(Ub) @ self.T @ Ua.conj()), -STEP * unit * (t(Vb) @ self.T @ Va.conj()), unit * (t(Ua) @ self.X1 @ Vb), unit * (t(Ub) @ self.X2 @ Va)], 1)

    def ground(self, amp, turns, first=None, close=1e-5):
        ptr = lambda x: x.ctypes.data_as(ctypes.c_void_p)
        both = np.stack([amp.reshape(len(amp), 16), amp.reshape(len(amp), 16).conj()], 2).reshape(len(amp), 32).astype(np.complex64)
        val = [both[e][kind] * sign for e, (_, _, kind, sign) in enumerate(self.lists)]

        def times(v):
            v = np.ascontiguousarray(v.reshape(self.rows, self.parts), np.complex64)
            out = np.ascontiguousarray(self.still * v, np.complex64)
            for (a, b), (start, place, _, _), x, (ta, tb) in zip(self.net.seams, self.lists, val, turns):
                self.lib.seam(self.rows, self.parts, ptr(start), ptr(place), ptr(x), ptr(self.before[a]), ptr(self.before[b]), ptr(ta), ptr(tb), self.bit[a], self.bit[b], ptr(v), ptr(out))
            return out.ravel()
        size = self.rows * self.parts
        if first is None:
            rng = np.random.default_rng(157)
            first = ((rng.normal(size=(self.rows, self.parts)) + 1j * rng.normal(size=(self.rows, self.parts))) / (1 + self.still)).ravel()
        E, x = eigsh(LinearOperator((size, size), times, dtype=np.complex64), k=1, which="SA", v0=first.astype(np.complex64), tol=close, ncv=12, maxiter=3000)
        return float(E[0]), x[:, 0]

    def seen(self, x, turns):
        ptr, x, out = lambda v: v.ctypes.data_as(ctypes.c_void_p), np.ascontiguousarray(x, np.complex64), []
        for (a, b), (start, place, kind, sign), (ta, tb) in zip(self.net.seams, self.lists, turns):
            G = np.zeros(32)
            self.lib.seen(self.rows, self.parts, ptr(start), ptr(place), ptr(kind), ptr(sign), ptr(self.before[a]), ptr(self.before[b]), ptr(ta), ptr(tb), self.bit[a], self.bit[b], ptr(x), ptr(G))
            out.append((G[::2] + 1j * G[1::2]).reshape(4, 2, 2))
        return np.array(out)


class Mounts:
    """The mounts of the free corners: an axis for electrons and one for positrons, as a frame each, and what a crossing counts at each port besides the seam's plus or minus and the quarter
    of a cycle that all have. sort: any, a phase of its own for electrons and for positrons; alike, the same one for both; light, the opposite one, as a field through the rings
    would give it; signs, plus or minus, one for electrons and one for positrons; twist, each port turns the spin of what passes about the corner's axis, so that up and down count opposite
    phases; none, no phase. All other corners stand straight."""

    def __init__(self, table, free, s, start, sort="any", rules=None):
        n, rng = table.n, np.random.default_rng([157, 25, start if isinstance(start, int) else 0])
        self.table, self.free, self.s, self.sort, at = table, free, np.array(s, float), sort, table.at
        self.rule = np.array([RULES[r] for r in rules or ["q+"] * len(at)], complex)[:, :, None, None]
        self.frame, self.phase = np.array([[np.eye(2) + 0j] * 2] * n), np.ones((n, 2, 4), complex)
        if isinstance(start, dict):                     # one that was found before
            self.s, self.frame, self.phase = np.array(start["signs"]), np.array(start["frame"][0]) + 1j * np.array(start["frame"][1]), np.exp(1j * np.array(start["phase"]))
        for c in free if isinstance(start, int) else ():    # start 0: up is up in space, no phases; else by lot
            if start:
                w, _, v = np.linalg.svd(rng.normal(size=(2, 2, 2)) + 1j * rng.normal(size=(2, 2, 2)))
                self.frame[c], self.phase[c] = w @ v, self.held_to(np.exp(2j * np.pi * rng.random((2, 4))))
        self.ends = [[(e, k) for e in range(len(at)) for k in (0, 1) if at[e, k, 0] == c] for c in range(n)]

    def held_to(self, z):
        """The phases of this sort that lie nearest to these."""
        if self.sort == "signs":
            return np.where(z.real < 0, -1., 1.) + 0j
        if self.sort not in ("any", "twist"):
            z = dict(none=np.ones((2, 4)), alike=np.array([z[0] + z[1]] * 2), light=np.array([z[0] + z[1].conj(), z[0].conj() + z[1]]))[self.sort]
        return np.where(abs(z) > 1e-9, z / np.maximum(abs(z), 1e-300), 1) if self.sort != "none" else z

    def updown(self, z):
        """What up and down count."""
        return np.stack([z, z.conj() if self.sort == "twist" else z], -1)

    def both(self):
        at = self.table.at
        out = self.updown(self.phase[at[:, :, 0], :, at[:, :, 1]])[..., None, :] * self.frame[at[:, :, 0]]
        return out[:, :, 0], out[:, :, 1]

    def grip(self, c, A):
        """How the state's energy goes with each port's phase at corner c: twice the real part of phase times this."""
        up, down = np.moveaxis((self.frame[c][:, None] * A).sum(2), -1, 0)
        return up + (down.conj() if self.sort == "twist" else down)

    def frame_grip(self, c, A):
        return (self.updown(self.phase[c])[:, :, None, :] * A).sum(1)

    def amps(self):
        return self.table.amps(self.s, *self.both()) * self.rule

    def energy(self, M):
        """What the moves bring, seam by seam, if the state stays as it is."""
        return 2 * (self.amps() * M).sum((1, 2, 3)).real

    def asked(self, c, M):
        """What the state asks of each port's mount at corner c: its energy is twice the real part of the sum of mount times this."""
        (U, V), t, out, M = self.both(), self.table, np.zeros((2, 4, 2, 2), complex), M * self.rule
        for e, k in self.ends[c]:
            p, unit, (Me, Mp, M1, M2), d = t.at[e, k, 1], 1j * self.s[e], M[e], 1 - k
            if k == 0:
                out[0, p] = -STEP * np.conj(unit) * t.T[e].conj().T @ U[e, d].conj() @ Me.conj() + unit * t.X1[e] @ V[e, d] @ M1.T
                out[1, p] = -STEP * np.conj(unit) * t.T[e].conj().T @ V[e, d].conj() @ Mp.conj() + unit * t.X2[e].T @ U[e, d] @ M2
            else:
                out[0, p] = -STEP * unit * t.T[e] @ U[e, d].conj() @ Me.T + unit * t.X2[e] @ V[e, d] @ M2.T
                out[1, p] = -STEP * unit * t.T[e] @ V[e, d].conj() @ Mp.T + unit * t.X1[e].T @ U[e, d] @ M1
        return out

    def fit(self, M, rounds=200):
        """Mounts and signs that lie lowest for a state that is left as it is."""
        last = self.energy(M).sum()
        for _ in range(rounds):
            for c in self.free:
                A = self.asked(c, M)
                for _ in range(4):
                    for q in (0, 1):
                        self.frame[c, q] = pull(self.frame_grip(c, A)[q])
                    self.phase[c] = self.held_to(-self.grip(c, A).conj())
            one = self.energy(M)
            self.s = np.where(one > 0, -self.s, self.s)
            now = -abs(one).sum()
            if last - now < 1e-8:
                return
            last = now


def turned_by(y):
    long = np.linalg.norm(y)
    return np.eye(2) if long < 1e-14 else np.cos(long / 2) * np.eye(2) - 1j * np.sin(long / 2) * np.tensordot(y / long, SIGMA, 1)


def settle(table, degrees, free, s, start, rounds=6, asks=40, close=1e-5, first=None, sort="any", rules=None):
    """Downhill in the mounts and signs: a few rounds in which they are fitted to the state, then by the slopes. Gives the level, the mounts, the state and how often it was asked for."""
    turns, mounts, now = table.turns(degrees), Mounts(table, free, s, start, sort, rules), dict(x=first, asked=0)
    tie = dict(any=((1, 0), (0, 1)), alike=((1, 1), (0, 0)), light=((1, -1), (0, 0)), none=((0, 0), (0, 0)), signs=((0, 0), (0, 0)), twist=((1, 0), (0, 1)))[sort]

    def level(tight):
        now["asked"] += 1
        E, now["x"] = table.ground(mounts.amps(), turns, now["x"], tight)
        return E
    E = level(3e-5)
    for _ in range(rounds if free and isinstance(start, int) else 0):
        mounts.fit(table.seen(now["x"], turns))
        E = level(3e-5)
    if free:
        frame, phase, eps = mounts.frame.copy(), mounts.phase.copy(), 1e-5

        def ask(y):
            y = y.reshape(len(free), 2, 7)
            for c, q in itertools.product(range(len(free)), (0, 1)):
                mounts.frame[free[c], q] = turned_by(y[c, q, :3]) @ frame[free[c], q]
                mounts.phase[free[c], q] = phase[free[c], q] * np.exp(1j * sum(tie[r][q] * y[c, r, 3:] for r in (0, 1)))
            E = level(3e-6)
            M, slope = table.seen(now["x"], turns), np.zeros(y.shape)
            for c, a in enumerate(free):
                A = mounts.asked(a, M)
                for q in (0, 1):
                    for r in (0, 1):
                        slope[c, r, 3:] -= tie[r][q] * 2 * np.imag(mounts.phase[a, q] * mounts.grip(a, A)[q])
                    B = mounts.frame_grip(a, A)[q]
                    for k in range(3):
                        d = eps * np.eye(3)[k]
                        slope[c, q, k] = 2 * np.real(((turned_by(y[c, q, :3] + d) - turned_by(y[c, q, :3] - d)) / (2 * eps) @ frame[a, q] * B).sum())
            now["slope"] = float(abs(slope).max())
            if E < now.get("E", 9e9):
                now.update(E=E, best=(mounts.frame.copy(), mounts.phase.copy()), at=now["slope"])
            return E, slope.ravel()
        scipy.optimize.minimize(ask, np.zeros(len(free) * 14), jac=True, method="L-BFGS-B", options=dict(maxfun=asks, ftol=close / 10, gtol=1e-4))
        E, (mounts.frame, mounts.phase) = now["E"], now["best"]
    return E, mounts, now["x"], now.get("at", 0.), now["asked"]


def best_signs(name):
    """The seams' signs on which finished corners lie lowest."""
    return np.array(min(load(f"both_signs_{name}.json"), key=lambda x: x["level"])["signs"])


def signs(job):
    name, s = job
    table = Mixed(name, [-1] * closed(name)[0].n, [True] * closed(name)[0].n, 2)
    return dict(signs=[int(x) for x in s], level=table.ground(Mounts(table, [], s, 0).amps(), table.turns(120.))[0])


def from_product(sort, start):
    """m0, m1 ...: the mounts of the lowest states in which each corner is by itself, as co_both_hand.py product left them."""
    return max((load(f.name) for f in OUT.glob(f"both_hand_product_{sort}_*.json")), key=lambda x: len(x["levels"]))["best"][int(start[1:])]


def corner(name, around, way, degrees, pairs, starts, alike=False, asks=40):
    """One corner of its own sort in its best case. A start like p2: the best mounts found with at most two pairs. m0: see from_product. alike: all corners of that sort, and around says what a crossing may count, and
    after a dot the plain rule if it isn't q+."""
    n, straight, (sort, _, rule) = closed(name)[0].n, not alike and around.endswith("-straight"), around.partition(".")
    right = around.startswith("finished")
    ways = [way] * n if alike else [way] + [-1 if right else 1] * (n - 1)
    turned = np.array([degrees] * n if alike else [degrees] + [120. if right else 0.] * (n - 1))
    table = Mixed(name, ways, [x > 0 for x in turned], pairs)
    free, s, out = list(range(n)) if alike or not right else [0], best_signs(name), []
    for start in starts:
        before = None
        if start[0] == "p":
            files = OUT.glob(f"both_{'even' if alike else 'corner'}_{name}_{around}_{'+-'[way < 0]}_{degrees:g}_{start[1:]}_*.json")
            before = min((x for f in files for x in load(f.name) if "frame" in x), key=lambda x: x["level"])
        if start[0] == "m":
            before = from_product(around, start)
        E, mounts, x, slope, asked = settle(table, turned, free, s, before or int(start), asks=asks, sort=sort if alike else "none" if straight else "any", rules=[rule or "q+"] * len(s))
        axes = np.einsum("kab,cqa,cqb->cqk", SIGMA, mounts.frame[..., 0].conj(), mounts.frame[..., 0]).real
        out.append(dict(net=name, around="alike" if alike else around, way=way, degrees=degrees, pairs=pairs, start=start, level=E, slope=slope, asked=asked, signs=mounts.s.tolist(), axes=axes[free].round(3).tolist(),
                        frame=np.stack([mounts.frame.real, mounts.frame.imag]).tolist(), phase=np.angle(mounts.phase).tolist()))
        print(f"{name}, {'all alike, phases ' + around if alike else 'among ' + around}, {way:+d}, {degrees:g} degrees, at most {pairs or 'all'} pairs, start {start}: {E:.4f} in all, steepest slope left {slope:.1e}, asked {asked} times", flush=True)
    return out


def ports_free(name, way, pairs, start, sort="none", asks=150):
    """Half a unit at every corner, all corners of one way, and every port free to turn it any way, frames free, too: the lowest level that is found downhill from this start (0: nearly no turn,
    -1: a third of a turn about each seam, a little off; 1, 2 ...: any turn, by lot)."""
    net = closed(name)[0]
    n, rng, table = net.n, np.random.default_rng([157, 26, abs(start)]), Mixed(name, [way] * net.n, [True] * net.n, pairs)
    mounts, now, eps = Mounts(table, list(range(n)), best_signs(name), max(start, 0), sort), dict(x=None, asked=0), 1e-3
    if start <= 0:                                      # a little off the straight mounts, so that nothing is missed for its likeness
        for c, q in itertools.product(range(n), (0, 1)):
            mounts.frame[c, q] = turned_by(.05 * rng.normal(size=3))
    E = len(net.seams)
    tips = np.array([[net.tips[e][k] for k in (0, 1)] for e in range(E)])
    if start > 0:                                       # any turn, all alike likely
        v = rng.normal(size=(E, 2, 4))
        v /= np.linalg.norm(v, axis=2)[:, :, None]
        half = np.arccos(np.clip(abs(v[:, :, 0]), 0, 1))
        base = 2 * half[:, :, None] * v[:, :, 1:] * np.sign(v[:, :, :1]) / np.maximum(np.sin(half), 1e-9)[:, :, None]
    else:
        base = np.radians(120. if start < 0 else 0.) * tips + .1 * rng.normal(size=(E, 2, 3))
    back = lambda R: np.array([R, R.conj().T]).astype(np.complex64)
    frame, phase = mounts.frame.copy(), mounts.phase.copy()
    tie = dict(any=((1, 0), (0, 1)), alike=((1, 1), (0, 0)), light=((1, -1), (0, 0)), none=((0, 0), (0, 0)), signs=((0, 0), (0, 0)), twist=((1, 0), (0, 1)))[sort]
    size = E * 6

    def ask(z):
        turn, y = base + z[:size].reshape(E, 2, 3), z[size:].reshape(n, 2, 7)
        for c, q in itertools.product(range(n), (0, 1)):
            mounts.frame[c, q] = turned_by(y[c, q, :3]) @ frame[c, q]
            mounts.phase[c, q] = phase[c, q] * np.exp(1j * sum(tie[r][q] * y[c, r, 3:] for r in (0, 1)))
        R = [[back(turned_by(turn[e, k])) for k in (0, 1)] for e in range(E)]
        amp = mounts.amps()
        now["asked"] += 1
        level, now["x"] = table.ground(amp, R, now["x"], 3e-6)
        x, slope = np.ascontiguousarray(now["x"], np.complex64), np.zeros((n, 2, 7))
        M = table.seen(x, R)
        for c in range(n):
            A = mounts.asked(c, M)
            for q in (0, 1):
                for r in (0, 1):
                    slope[c, r, 3:] -= tie[r][q] * 2 * np.imag(mounts.phase[c, q] * mounts.grip(c, A)[q])
                B = mounts.frame_grip(c, A)[q]
                for i in range(3):
                    d = eps * np.eye(3)[i]
                    slope[c, q, i] = 2 * np.real(((turned_by(y[c, q, :3] + d) - turned_by(y[c, q, :3] - d)) / (2 * eps) @ frame[c, q] * B).sum())
        S = np.zeros((E, 2, 3))
        for k, i in itertools.product((0, 1), range(3)):
            d, W = eps * np.eye(3)[i], []
            for e in range(E):                          # a level goes with each port's turn in a straight line, so the turn's own slope can stand in its place
                D = (back(turned_by(turn[e, k] + d)) - back(turned_by(turn[e, k] - d))) / (2 * eps)
                W.append([D, R[e][1]] if k == 0 else [R[e][0], D])
            S[:, k, i] = 2 * np.real((amp * table.seen(x, W)).sum((1, 2, 3)))
        if level < now.get("E", 9e9):
            now.update(E=level, turn=turn.copy(), steep=float(max(abs(S).max(), abs(slope).max())))
        return level, np.r_[S.ravel(), slope.ravel()]
    scipy.optimize.minimize(ask, np.zeros(size + n * 14), jac=True, method="L-BFGS-B", options=dict(maxfun=asks, ftol=1e-7, gtol=1e-4))
    q = np.array([[np.r_[np.cos(np.linalg.norm(v) / 2), np.sin(np.linalg.norm(v) / 2) * v / max(np.linalg.norm(v), 1e-12)] for v in two] for two in now["turn"]])
    cross = []                                          # how much each two ports of a corner share: 1 alike, 0 at right angles
    for c in range(n):
        mine = np.array([q[e, k] for e in range(E) for k in (0, 1) if table.at[e, k, 0] == c])
        cross.append(abs(mine @ mine.T)[np.triu_indices(4, 1)])
    out = dict(net=name, way=way, pairs=pairs, start=start, sort=sort, level=now["E"], slope=now["steep"], asked=now["asked"], share=np.round(cross, 3).tolist())
    print(f"{name}, half a unit everywhere, {way:+d}, ports free, phases {sort}, at most {pairs or 'all'} pairs, start {start}: {now['E']:.4f} in all, steepest slope left {now['steep']:.1e}, asked {now['asked']} times, "
          f"two ports of a corner share {np.mean(cross):.3f} in the middle, {np.max(cross):.3f} at most", flush=True)
    return out


def body_among(name, way, T, J, kappa, units, pairs, degrees):
    """One corner that holds a plain body on ties and nothing half, among finished ones, straight ports: its level while its ports turn, each about its own seam. The axis: the best ones that were
    found for a corner with nothing turned and for one with half a unit turned by a third, whichever lies lower."""
    n, body = closed(name)[0].n, Plain(units)
    table, m = Mixed(name, [way] + [-1] * (n - 1), [False] + [True] * (n - 1), pairs), len(body.square)
    wide = 1 << int(np.ceil(np.log2(m)))                # the body's states filled up to a power of two, so that they are spectators for the other corners' half units
    held = np.zeros((wide, wide), np.float32)
    held[:m, :m] = body.held(T, J / .75).toarray()
    held[range(m, wide), range(m, wide)] = 50.
    table.bit = [b + int(np.log2(wide)) if b >= 0 else -1 for b in table.bit]
    parts, tips, ptr = table.parts * wide, table.net.tips, lambda x: x.ctypes.data_as(ctypes.c_void_p)
    found = [0]                                         # with a minus the axis makes no difference
    if way > 0:
        found = [min((x for f in OUT.glob(f"both_corner_{name}_finished-straight_+_{d}_2_*.json") for x in load(f.name) if "frame" in x), key=lambda x: x["level"]) for d in (0, 120)]
    mounts = [Mounts(table, [0], best_signs(name), x, "none") for x in found]
    others, x, rows = table.turns(np.array([0.] + [120.] * (n - 1))), None, []
    units_of = np.array([j for j, _, _ in body.names])
    for d in degrees:
        best = None
        for k, mount in enumerate(mounts):
            amp = mount.amps()
            both = np.stack([amp.reshape(len(amp), 16), amp.reshape(len(amp), 16).conj()], 2).reshape(len(amp), 32).astype(np.complex64)
            val = [both[e][kind] * sign for e, (_, _, kind, sign) in enumerate(table.lists)]
            D = {}
            for e, (a, b) in enumerate(table.net.seams):
                if 0 in (a, b):
                    full = np.eye(wide, dtype=np.complex64)
                    v = np.radians(d) * np.asarray(tips[e][0 if a == 0 else 1])
                    full[:m, :m] = scipy.linalg.block_diag(*[np.kron(Crowd.turn(j, v), np.eye(round(2 * j) + 1)) for j in body.js])
                    D[e] = full

            def times(v):
                v = np.ascontiguousarray(v.reshape(table.rows, parts), np.complex64)
                out = np.ascontiguousarray(table.still * v, np.complex64)
                out += (v.reshape(-1, wide) @ held.T).reshape(out.shape)
                for e, ((a, b), (start, place, _, _), y, (ta, tb)) in enumerate(zip(table.net.seams, table.lists, val, others)):
                    to = np.zeros_like(out) if e in D else out
                    table.lib.seam(table.rows, parts, ptr(start), ptr(place), ptr(y), ptr(table.before[a]), ptr(table.before[b]), ptr(ta), ptr(tb), table.bit[a], table.bit[b], ptr(v), ptr(to))
                    if e in D:
                        back = table.before[0].astype(bool)
                        for rows_, turn in ((~back, D[e].T), (back, D[e].conj())):
                            out[rows_] += (to[rows_].reshape(-1, wide) @ turn).reshape(-1, parts)
                return out.ravel()
            size = table.rows * parts
            rng = np.random.default_rng(157)
            first = (rng.normal(size=(table.rows, parts)) / (1 + table.still) if x is None else x.reshape(table.rows, parts) + .03 * rng.normal(size=(table.rows, parts)) / np.sqrt(size)).ravel()
            E, y = eigsh(LinearOperator((size, size), times, dtype=np.complex64), k=1, which="SA", v0=first.astype(np.complex64), tol=3e-6, ncv=12, maxiter=3000)
            if best is None or E[0] < best[0]:
                w = (abs(y[:, 0].reshape(-1, wide)) ** 2).sum(0)[:m]
                best = float(E[0]), y[:, 0], [float(w[units_of == j].sum()) for j in body.js], k
        x = best[1]
        cost = 4 * kappa * (1 - np.cos(np.radians(d) / 2))
        rows.append(dict(net=name, way=way, T=T, J=J, kappa=kappa, units=units, pairs=pairs, degrees=d, level=best[0] + cost, share=best[2], axis=best[3]))
        print(f"{name}, a plain body at one corner among finished ones, {way:+d}, T {T:g}, J {J:g}, kappa {kappa:g}, at most {pairs} pairs, {d:g} degrees: {best[0] + cost:.4f}, by units {np.round(best[2], 3).tolist()}", flush=True)
    return rows


def seed(job):
    """Some corners finished and all others plain, straight ports, axes and seam signs free: the lowest level of these starts (0: the signs that suit finished corners; else signs by lot, too).
    rule, mixed: the plain rule for seams between two plain corners, and for those between a plain and a finished one."""
    name, pairs, right, starts, before, rule, mixed = job
    n = closed(name)[0].n
    table, plain, best = Mixed(name, [-1 if c in right else 1 for c in range(n)], [c in right for c in range(n)], pairs), [c for c in range(n) if c not in right], None
    turned = np.array([120. if c in right else 0. for c in range(n)])
    rules = [("q+", mixed, rule)[sum(c in plain for c in ab)] for ab in table.net.seams]
    for k in starts:
        s = best_signs(name) if k == 0 else np.random.default_rng([157, 27, k]).choice([1., -1.], len(table.net.seams))
        E, mounts, _, slope, _ = settle(table, turned, plain, s, before or k, rounds=12, sort="none", rules=rules)
        if best is None or E < best["level"]:
            best = dict(net=name, pairs=pairs, rule=rule, mixed=mixed, finished=list(right), level=E, slope=slope, start=k, signs=mounts.s.tolist(), frame=np.stack([mounts.frame.real, mounts.frame.imag]).tolist(),
                        phase=np.angle(mounts.phase).tolist())
        if before or not plain:
            break
    return best


def seeds(name, pairs, crew, rule="q+", mixed="q+", starts=8):
    """Every way to finish some of the corners. With more than two pairs: from the best that was found with at most two."""
    n, more = closed(name)[0].n, "" if (rule, mixed) == ("q+", "q+") else f"_{rule}_{mixed}"
    if pairs == 2:
        jobs = [(name, 2, right, range(starts), None, rule, mixed) for k in range(n + 1) for right in itertools.combinations(range(n), k)]
        if name == "whole":                             # all corners alike there
            jobs = [j for j in jobs if j[2] == tuple(range(len(j[2])))]
    else:
        jobs, by = [], {}
        for x in load(f"both_seeds_{name}_2{more}.json"):
            by.setdefault(len(x["finished"]), []).append(x)
        for k in by:                                    # the two best of each number
            jobs += [(name, pairs, tuple(x["finished"]), [0], x, rule, mixed) for x in sorted(by[k], key=lambda x: x["level"])[:2]]
    with multiprocessing.get_context("fork").Pool(crew) as pool:
        rows = pool.map(seed, jobs, chunksize=1)
    for k in range(n + 1):
        E = sorted(x["level"] for x in rows if len(x["finished"]) == k)
        print(f"{name}, plain rule {rule}, {mixed} next to finished ones, at most {pairs or 'all'} pairs, {k} of {n} corners finished: lowest {E[0]:.4f}, middle {np.median(E):.4f}, highest {E[-1]:.4f} of {len(E)}; the best one", next(x["finished"] for x in rows if x["level"] == E[0]), flush=True)
    return rows


def kinds_in(name, kinds, pairs, way, degrees, start, rule="q+"):
    """One corner of its own sort among finished ones, with a few kinds of particle that share its half unit; straight ports, axes free (the same for all kinds). rule: for its own four seams."""
    n = closed(name)[0].n
    table = Mixed(name, [way] + [-1] * (n - 1), [degrees > 0] + [True] * (n - 1), pairs, kinds)
    rules = [rule if 0 in ab else "q+" for ab in table.net.seams]
    E, mounts, _, slope, asked = settle(table, np.array([degrees] + [120.] * (n - 1)), [0], best_signs(name), start, sort="none", rules=rules)
    print(f"{name}, {kinds} kinds, at most {pairs or 'all'} pairs, among finished-straight, rule {rule}, {way:+d}, {degrees:g} degrees, start {start}: {E:.4f} in all, steepest slope left {slope:.1e}, asked {asked} times", flush=True)
    return dict(net=name, kinds=kinds, pairs=pairs, way=way, rule=rule, degrees=degrees, start=start, level=E, slope=slope, signs=mounts.s.tolist())


# ---------------------------------------------------------------- many kinds at once on one corner with its four seams

class Crowd:
    """All pairs of a seam, of all kinds, as one oscillator: price 2x for each, pulled with twice the root of the number of kinds. In the middle a plain body on ties, turned by every crossing
    about its seam, forward if the number of ends was even, else back. way -1: a crossing counts a minus for each pair on an earlier seam, that is what is left of the ends' own minus.
    finished: so many of the four next corners are finished and the others plain. Two pairs on one seam trade ends at both of its corners. If one corner counts a minus there and the other a
    plus, all pairs of that seam shut each other out, and it holds one at most. Not given: the next corners are whatever suits."""

    def __init__(self, kinds, way, units, most, finished=None):
        self.kinds, self.body, modes = kinds, Plain(abs(units)), 4
        if units < 0:                                   # that gear for good, for nothing
            keep = self.body.square == abs(units) * (abs(units) + 1)
            self.body.js, self.body.square, self.body.cos = np.array([abs(units)]), self.body.square[keep], self.body.cos[keep][:, keep]
        count = np.zeros((1, 0), np.int64)
        cap = [most if finished is None or (p < finished) == (way < 0) else 1 for p in range(modes)]
        for p in range(modes):
            left = np.minimum(most - count.sum(1), cap[p])
            rows = np.repeat(np.arange(len(count)), left + 1)
            count = np.column_stack([count[rows], np.arange(len(rows)) - np.repeat(np.cumsum(left + 1) - left - 1, left + 1)])
        key, self.total = count @ (most + 1) ** np.arange(modes)[::-1], count.sum(1)
        self.low, self.up, self.root = [], [], []
        for p in range(modes):
            for q in (0, 1):                            # even and odd before
                lo = np.flatnonzero((self.total < most) & (count[:, p] < cap[p]) & (self.total % 2 == q))
                self.low.append(lo)
                self.up.append(np.searchsorted(key, key[lo] + (most + 1) ** (modes - 1 - p)))
                self.root.append((np.sqrt(count[lo, p] + 1) * ((-1.) ** count[lo, :p].sum(1) if way < 0 else 1)).astype(np.float32))
        self.blocks, k = [], 0
        for j in self.body.js:
            d = round(2 * j) + 1
            self.blocks.append((slice(k, k + d * d), d))
            k += d * d
        self.shape, self.ways = (len(count), k), np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)

    def straight(self, degrees):
        """All four ports turned alike, each about its own seam."""
        return np.radians(degrees) * self.ways

    def cross(self, v, d):
        """The body's first pointer turned."""
        out = np.empty_like(v)
        for (at, k), m in zip(self.blocks, d):
            out[:, at] = (v[:, at].reshape(-1, k, k).transpose(0, 2, 1).reshape(-1, k) @ m.T).reshape(-1, k, k).transpose(0, 2, 1).reshape(-1, k * k)
        return out

    def level(self, T, J, ports, first=None, close=1e-6):
        """ports: for each of the four a turn, as an axis times an angle."""
        held = self.body.held(T, J / .75).tocsr().astype(np.float32)
        pull_, many, cross = np.float32(2 * np.sqrt(self.kinds)), self.shape[0], self.cross
        D = [[self.turn(j, back * v) for j in self.body.js] for v in ports for back in (1, -1)]
        still = (2 * PRICE * self.total).astype(np.float32)[:, None]

        def times(v):
            v = v.reshape(self.shape).astype(np.complex64)
            out = still * v + (held @ v.T).T
            for p in range(4):
                for q in (0, 1):
                    k = 2 * p + q
                    lo, up, root = self.low[k], self.up[k], self.root[k][:, None]
                    out[up] += pull_ * root * cross(v[lo], D[k])
                    out[lo] += pull_ * root * cross(v[up], D[2 * p + 1 - q])        # and back
            return out.ravel()
        size = many * self.shape[1]
        if first is None:
            first = np.random.default_rng(157).normal(size=self.shape) / (1 + abs(self.total - 1.8 * self.kinds / PRICE)[:, None])
            first = first / (1 + 4 * self.body.square)
        E, x = eigsh(LinearOperator((size, size), times, dtype=np.complex64), k=1, which="SA", v0=first.ravel().astype(np.complex64), tol=close, ncv=16, maxiter=2000)
        w = abs(x[:, 0].reshape(self.shape)) ** 2
        return float(E[0]), x[:, 0], [float(w[:, at].sum()) for at, _ in self.blocks], float(w.sum(1) @ self.total), float(w[self.total == self.total.max()].sum())

    def slope(self, x, ports, eps=1e-3):
        """How the level changes with each port's turn, for a state left as it is."""
        x, pull_, out = x.reshape(self.shape), 2 * np.sqrt(self.kinds), np.zeros((4, 3))
        for p in range(4):
            seen = []                                   # what the state holds of each gear's turn at this port, forward from even and from odd
            for q in (0, 1):
                lo, up, root = self.low[2 * p + q], self.up[2 * p + q], self.root[2 * p + q][:, None]
                a, b = root * x[lo], x[up]
                seen.append([np.einsum("rmk,rnk->mn", b[:, at].reshape(-1, k, k).conj(), a[:, at].reshape(-1, k, k), optimize=True) for at, k in self.blocks])
            for i in range(3):
                d = eps * np.eye(3)[i]
                for s in (1, -1):
                    for q, back in ((0, 1), (1, -1)):
                        out[p, i] += s * sum(2 * pull_ * float(np.real((self.turn(j, back * (ports[p] + s * d)) * m).sum())) for j, m in zip(self.body.js, seen[q])) / (2 * eps)
        return out

    @staticmethod
    def turn(j, v):
        w, x = np.linalg.eigh(np.tensordot(v, spin(j)[0], 1))
        return ((x * np.exp(-1j * w)) @ x.conj().T).astype(np.complex64)


class Star:
    """A few kinds in full on one corner and the four next to it, no more than so many pairs at once. Two unlike ends at one corner count a minus, whatever their kinds. The body in the middle
    is turned by every crossing about its seam, forward if the number of ends there was even, else back."""

    def __init__(self, kinds, pairs):
        n, X = 5, np.array(turned([FOUR[k] for k in range(4)]))
        half = np.arange(1 << 2 * n, dtype=np.int64)     # corner c, up or down: bit 2 c + k; electrons of kind q from bit 4 n q, positrons from 2 n further on
        many = np.bitwise_count(half)
        one = [np.sort(np.concatenate([(half[many == m][:, None] + (half[many == m] << 2 * n)[None]).ravel() for m in [m]])) for m in range(pairs + 1)]
        st, there = np.zeros(1, np.int64), np.zeros(1, int)
        for q in range(kinds):
            st, there = (np.concatenate([(st[there <= pairs - m][:, None] + (one[m] << 4 * n * q)[None]).ravel() for m in range(pairs + 1)]),
                         np.concatenate([np.repeat(there[there <= pairs - m] + m, len(one[m])) for m in range(pairs + 1)]))
        self.st = st = np.sort(st)
        at = lambda q, c, k, sort: 4 * n * q + 2 * n * sort + 2 * c + k
        here = [sum(1 << at(q, c, k, s) for q in range(kinds) for k in (0, 1) for s in (0, 1)) for c in range(n)]
        self.still, self.odd = PRICE * np.bitwise_count(st).astype(np.float32)[:, None], (np.bitwise_count(st & here[0]) & 1).astype(bool)
        self.rows, self.seam, self.ways = len(st), [], [np.array(FOUR[k]) / np.linalg.norm(FOUR[k]) for k in range(4)]

        def move(bits, new):
            """Ends go or come one after the other, the last one named first; each counts a minus for every lower bit that is taken at its corner."""
            ok = np.ones(len(st), bool)
            for b, come in zip(bits, new):
                ok &= (st >> b & 1) == (0 if come else 1)
            who = np.flatnonzero(ok)
            to, minus = st[who], np.zeros(len(who), np.int64)
            for b, _ in reversed(list(zip(bits, new))):
                c = b % (2 * n) // 2
                minus ^= np.bitwise_count(to & here[c] & ((1 << b) - 1)).astype(np.int64) & 1
                to = to ^ (1 << b)
            k = np.minimum(np.searchsorted(st, to), len(st) - 1)
            good = st[k] == to
            return k[good], who[good], 1. - 2 * minus[good]
        for p in range(4):
            a, b, row, col, val = 0, p + 1, [], [], []
            for q in range(kinds):
                todo = [((at(q, b, k, s), at(q, a, k, s)), (1, 0), -1j * STEP) for k in (0, 1) for s in (0, 1)]
                todo += [((at(q, i, k, 0), at(q, j, l, 1)), (1, 1), 1j * X[p][k, l]) for i, j in ((a, b), (b, a)) for k in (0, 1) for l in (0, 1) if abs(X[p][k, l]) > 1e-12]
                for bits, new, amp in todo:
                    r, c, g = move(bits, new)
                    row += [r, c]
                    col += [c, r]
                    val += [amp * g, np.conj(amp) * g]
            self.seam.append(sp.csr_matrix((np.concatenate(val).astype(np.complex64), (np.concatenate(row), np.concatenate(col))), shape=(self.rows,) * 2))

    def level(self, body, turns, T, J, first=None, close=1e-6):
        held, shape = body.held(T, J / .75).tocsr().astype(np.complex64), (self.rows, len(body.square))
        over = [t.astype(np.complex64).tocsr() for t in turns]
        back = [t.conj().T.tocsr() for t in over]

        def times(v):
            v = v.reshape(shape).astype(np.complex64)
            out = self.still * v + (held @ v.T).T
            for h, t, u in zip(self.seam, over, back):
                w = h @ v
                out[self.odd] += (t @ w[self.odd].T).T   # odd after, so even before: forward
                out[~self.odd] += (u @ w[~self.odd].T).T
            return out.ravel()
        if first is None:
            first = np.random.default_rng(157).normal(size=shape) / (1 + self.still)
        E, x = eigsh(LinearOperator((shape[0] * shape[1],) * 2, times, dtype=np.complex64), k=1, which="SA", v0=first.ravel().astype(np.complex64), tol=close, ncv=16, maxiter=3000)
        x = x[:, 0].reshape(shape)
        return float(E[0]), x, [x[~self.odd].conj().T @ (h @ x)[~self.odd] for h in self.seam], [x[self.odd].conj().T @ (h @ x)[self.odd] for h in self.seam]


STARS = {}


def few(kinds, pairs, T, J, kappa, units, seed, small=5., rounds=80):
    """From nearly no turn downhill, ports free to turn any way, each stiff by kappa in all. As co_sheet.py down, but for several kinds on the one body."""
    star, body = STARS.setdefault((kinds, pairs), STARS.get((kinds, pairs)) or Star(kinds, pairs)), Plain(units)
    rng, x, path, move, eps = np.random.default_rng([157, 24, seed]), None, [], np.radians(6.), 1e-3
    v = rng.normal(size=(4, 3))
    v = np.radians(small) * v / np.linalg.norm(v, axis=1)[:, None]

    def turn(w):
        return sp.csr_matrix(sp.block_diag([np.kron(Crowd.turn(k, w), np.eye(round(2 * k) + 1)) for k in body.js]))

    def cost(v):
        return kappa * (1 - np.cos(np.linalg.norm(v, axis=1) / 2)).sum()
    for k in range(rounds):
        if x is not None and k % 5 == 0:                # a little of everything, so that nothing is missed for its likeness
            x = x + .01 * rng.normal(size=x.shape) / np.sqrt(x.size)
        E, x, Me, Mo = star.level(body, [turn(p) for p in v], T, J, x, 3e-6)
        share = [float((abs(x[:, [i for i, n in enumerate(body.names) if n[0] == u]]) ** 2).sum()) for u in body.js]
        path.append((E + cost(v), float(np.degrees(np.linalg.norm(v, axis=1)).mean()), share))
        slope = np.zeros((4, 3))
        for p, i in itertools.product(range(4), range(3)):
            d = np.zeros((4, 3))
            d[p, i] = eps
            up, down = (float(np.real(turn(v[p] + s * d[p]).multiply(Mo[p]).sum() + turn(v[p] + s * d[p]).conj().T.multiply(Me[p]).sum())) + cost(v + s * d) for s in (1, -1))
            slope[p, i] = (up - down) / (2 * eps)
        size = np.linalg.norm(slope, axis=1).max()
        if len(path) > 1 and path[-1][0] > path[-2][0]:
            move /= 2
        if move < np.radians(.2) or size < 1e-6 or k > 12 and path[-7][0] - path[-1][0] < 1e-4:
            break
        v = v - slope / size * move
    q = np.array([np.r_[np.cos(np.linalg.norm(x) / 2), np.sin(np.linalg.norm(x) / 2) * x / np.linalg.norm(x)] for x in v])
    overlap = abs(q @ q.T)[np.triu_indices(4, 1)]
    right = star.level(body, [turn(np.radians(120) * w) for w in star.ways], T, J, None, 3e-6)[0] + 4 * kappa / 2
    out = dict(kinds=kinds, pairs=pairs, T=T, J=J, kappa=kappa, units=units, seed=seed, start=path[0][0], end=path[-1][0], rounds=len(path), degrees=np.degrees(np.linalg.norm(v, axis=1)).round(1).tolist(),
               overlap=float(overlap.max()), share=np.round(path[-1][2], 4).tolist(), thirds=right, path=[(round(a, 5), round(b, 1)) for a, b, _ in path])
    print(f"{kinds} kinds, at most {pairs} pairs, T {T:g}, J {J:g}, kappa {kappa:g}, start {seed}: {out['start']:.4f} to {out['end']:.4f} in {len(path)} rounds, ports {out['degrees']}, by units {out['share']};"
          f" at just a third of a turn {right:.4f}", flush=True)
    return out


def crowd(kinds, way, T, J, kappa, units, most, degrees, finished=None):
    c, rows, x = Crowd(kinds, way, units, most, finished), [], None
    noise = np.random.default_rng(157).normal(size=c.shape).astype(np.float32) / (1 + c.total[:, None])
    for d in degrees:
        if x is not None:                               # ports turned alike keep the net's likeness, so start with a bit of everything
            x = x.reshape(c.shape) + .05 * noise / np.linalg.norm(noise)
        E, x, share, mean, edge = c.level(T, J, c.straight(d), x)
        cost = 4 * kappa * (1 - np.cos(np.radians(d) / 2))
        rows.append(dict(degrees=d, level=E + cost, share=share, pairs=mean, edge=edge))
        print("" if finished is None else f"{finished} of 4 next corners finished: ", end="")
        print(f"{kinds} kinds, {way:+d}, T {T:g}, J {J:g}, kappa {kappa:g}, units to {units:g}, at most {most} pairs, {d:g} degrees: {E + cost:.4f}, by units", np.round(share, 3).tolist(), f"pairs {mean:.1f}, at the edge {edge:.0e}", flush=True)
    return rows


def crowd_down(kinds, T, J, kappa, units, most, seed, small=5., rounds=70):
    """As few, but for very many kinds: from nearly no turn downhill, ports free to turn any way, each stiff by kappa in all."""
    c, rng, x, path, move = Crowd(kinds, -1, units, most), np.random.default_rng([157, 24, seed]), None, [], np.radians(8.)
    noise = rng.normal(size=c.shape).astype(np.float32) / (1 + c.total[:, None])
    v = rng.normal(size=(4, 3))
    v = np.radians(small) * v / np.linalg.norm(v, axis=1)[:, None]
    cost = lambda v: kappa * (1 - np.cos(np.linalg.norm(v, axis=1) / 2)).sum()
    for k in range(rounds):
        if x is not None and k % 5 == 0:
            x = x.reshape(c.shape) + .02 * noise / np.linalg.norm(noise)
        E, x, share, mean, edge = c.level(T, J, v, x, 1e-5)
        path.append((E + cost(v), float(np.degrees(np.linalg.norm(v, axis=1)).mean()), share))
        print(f"  {k}: {path[-1][0]:.4f}, ports {path[-1][1]:.1f} degrees, by units {np.round(share, 3).tolist()}, pairs {mean:.1f}, at the edge {edge:.0e}", flush=True)
        n = np.linalg.norm(v, axis=1)[:, None]
        slope = c.slope(x, v) + kappa * np.sin(n / 2) / 2 * v / n
        size = np.linalg.norm(slope, axis=1).max()
        if len(path) > 1 and path[-1][0] > path[-2][0]:
            move /= 2
        if move < np.radians(.3) or size < 1e-6 or k > 12 and path[-6][0] - path[-1][0] < 1e-3:
            break
        v = v - slope / size * move
    out = dict(kinds=kinds, T=T, J=J, kappa=kappa, units=units, most=most, seed=seed, start=path[0][0], end=path[-1][0], rounds=len(path), degrees=np.degrees(np.linalg.norm(v, axis=1)).round(1).tolist(),
               share=np.round(path[-1][2], 4).tolist(), path=[(round(a, 5), round(b, 1), np.round(s, 3).tolist()) for a, b, s in path])
    print(f"{kinds} kinds, T {T:g}, J {J:g}, kappa {kappa:g}, units to {units:g}, at most {most} pairs, ports free, start {seed}: {out['start']:.4f} to {out['end']:.4f} in {len(path)} rounds, ports {out['degrees']}, by units {out['share']}", flush=True)
    return out


def gear(job):
    kinds, way, j, most, degrees = job
    c, x, out = Crowd(kinds, way, -j, most), None, []
    noise = np.random.default_rng(157).normal(size=c.shape).astype(np.float32) / (1 + c.total[:, None])
    for d in degrees:
        E, x, _, mean, edge = c.level(0., 0., c.straight(d), None if x is None else x.reshape(c.shape) + .05 * noise / np.linalg.norm(noise))
        out.append(dict(j=j, degrees=d, level=E, pairs=mean, edge=edge))
        print(f"{kinds} kinds, {way:+d}, {j:g} units for good and for nothing, {d:g} degrees: {E:.4f}, pairs {mean:.1f}, at the edge {edge:.0e}", flush=True)
    return out


def check():
    for name in ("whole", "kelvin"):
        net, straight = closed(name)
        E, s, _, _ = flip_rule(net, straight, PRICE)
        if name == "whole":
            t = Mixed(name, [-1] * net.n, [True] * net.n, 0)
            print(f"{name}, all finished, every state: {t.ground(Mounts(t, [], best_signs(name), 0).amps(), t.turns(120.))[0] / net.n:.5f} a corner, ends that exclude {E:.5f}", flush=True)
        t, o = Mixed(name, [-1] * net.n, [False] * net.n, 2), Switches(net.n, net.seams, 2, way=(1, -1, -1))
        I = np.array([np.eye(2)] * net.n) + 0j
        a, b = t.ground(Mounts(t, [], s, 0).amps(), t.turns(0.))[0], o.ground(strengths(net.seams, I, I, *tables(net.way, straight), s, STEP, 1, True), [PRICE] * net.n)[0]
        print(f"{name}, a minus everywhere and no turn, at most two pairs: {a:.5f}, co_switch.py {b:.5f}", flush=True)
        t, k = (Mixed(name, [1] + [-1] * (net.n - 1), [False] + [True] * (net.n - 1), 2, 1) for _ in (0, 1))
        k.rows = len((one := Kinds(net.n, net.seams, 1, 2, [1] + [-1] * (net.n - 1))).state)
        k.still, k.lists, seam = (PRICE * one.many.sum(0)).astype(np.float32)[:, None], [], one.kind // 32
        k.before = [1 - o for o in (one.many % 2).astype(np.uint8)]
        for e in range(len(net.seams)):
            at = np.flatnonzero(seam == e)
            k.lists.append((np.r_[0, np.cumsum(np.bincount(one.row[at], minlength=k.rows))].astype(np.int32), one.col[at].astype(np.int32), (one.kind[at] - 32 * e).astype(np.int16), one.sign[at].astype(np.int8)))
        turns = t.turns(np.array([0.] + [120.] * (net.n - 1)))
        print(f"{name}, one plain corner, by the list for one kind {t.ground(Mounts(t, [], best_signs(name), 0).amps(), turns)[0]:.5f}, by the list for several {k.ground(Mounts(k, [], best_signs(name), 0).amps(), turns)[0]:.5f}", flush=True)
    t = Mixed("kelvin", [1, -1, 1, 1, -1, 1], [True, False, True, False, False, True], 2)
    m, deg = Mounts(t, [0, 2, 3, 5], np.random.default_rng(3).choice([1, -1], 12), 7, rules=["q+", "n+", "q-", "n-"] * 3), [50., 0, 120, 0, 0, 90]
    E, x = t.ground(m.amps(), t.turns(deg), None, 1e-7)
    M = t.seen(x, t.turns(deg))
    still = float((abs(x.reshape(t.rows, t.parts)) ** 2).sum(1) @ t.still[:, 0])
    print(f"a mixed net: level {E:.5f}, from its moves {still + m.energy(M).sum():.5f}", flush=True)
    A = m.asked(2, M)
    want = 2 * np.real(sum(m.phase[2, q, p] * (m.frame[2, q] * A[q, p]).sum() for q in (0, 1) for p in range(4)))
    print(f"what corner 2 brings: {want:.6f}, seam by seam {m.energy(M)[[e for e, _ in m.ends[2]]].sum():.6f}", flush=True)
    for way, degrees, finished in ((1, 0, None), (-1, 120, None), (1, 0, 4), (-1, 120, 0)):
        c = Crowd(24, way, -.5, 22, finished)
        hand = 24 * -8 / PRICE if finished is None else 4 * (PRICE - np.sqrt(PRICE ** 2 + 4 * 24))
        print(f"24 kinds, half a unit for good, {way:+d}, {degrees} degrees, next corners {'as suits' if finished is None else 'finished' if finished else 'plain'}: {c.level(0., 0., c.straight(degrees))[0]:.4f}, by hand {hand:.4f}", flush=True)
    c, rng = Crowd(6, -1, 1., 6), np.random.default_rng(1)
    v = rng.normal(size=(4, 3)) / 2
    x, i = c.level(.05, .3, v, None, 1e-9)[1], (2, 1)
    d = np.zeros((4, 3))
    d[i] = .03
    up, down = (c.level(.05, .3, v + s * d, x, 1e-9)[0] for s in (1, -1))
    print(f"slope in one port's turn: {c.slope(x, v)[i]:.5f}, by difference {(up - down) / .06:.5f}", flush=True)


if __name__ == "__main__":
    what, arg = sys.argv[1], sys.argv[2:]
    if what == "check":
        check()
    elif what == "signs":
        with multiprocessing.get_context("fork").Pool(int(arg[1])) as crew:
            rows = crew.map(signs, [(arg[0], s) for s in closed(arg[0])[0].choices()], chunksize=1)
        low = sorted(x["level"] for x in rows)
        print(f"{arg[0]}, {len(rows)} sets of signs, all corners finished, at most two pairs: lowest {low[0]:.4f}, {sum(x < low[0] + 1e-3 for x in low)} alike, then {next((x for x in low if x > low[0] + 1e-3), low[0]):.4f}, highest {low[-1]:.4f}")
        save(f"both_signs_{arg[0]}.json", rows)
    elif what in ("corner", "even"):
        name, around, way, degrees, pairs, starts = arg[0], arg[1], int(arg[2] + "1"), float(arg[3]), int(arg[4]), arg[5:]
        save(f"both_{'_'.join([what, *arg])}.json", corner(name, around, way, degrees, pairs, starts, what == "even", 40 if what == "corner" else 80))
    elif what == "body":
        save(f"both_{'_'.join([what, *arg])}.json", body_among(arg[0], int(arg[1] + "1"), *map(float, arg[2:6]), int(arg[6]), [float(x) for x in arg[7:]]))
    elif what == "seeds":
        save(f"both_seeds_{'_'.join(arg[:2] + arg[3:5])}.json", seeds(arg[0], int(arg[1]), int(arg[2]), *arg[3:5], *map(int, arg[5:])))
    elif what == "kinds":
        save(f"both_{'_'.join([what, *arg])}.json", [kinds_in(arg[0], int(arg[1]), int(arg[2]), int(arg[3] + "1"), float(d), 1) for d in arg[4:]])
    elif what == "rules":
        save(f"both_{'_'.join([what, *arg])}.json", [kinds_in(arg[0], int(arg[1]), int(arg[2]), int(arg[3] + "1"), float(d), 1, arg[4]) for d in arg[5:]])
    elif what == "ports":
        save(f"both_{'_'.join([what, *arg])}.json", [ports_free(arg[0], int(arg[1] + "1"), int(arg[2]), int(s), arg[3]) for s in arg[4:]])
    elif what == "few":
        save(f"both_{'_'.join([what, *arg])}.json", [few(int(arg[0]), int(arg[1]), *map(float, arg[2:6]), int(x)) for x in arg[6:]])
    elif what == "free":
        save(f"both_{'_'.join([what, *arg])}.json", [crowd_down(int(arg[0]), *map(float, arg[1:5]), int(arg[5]), int(s)) for s in arg[6:]])
    elif what == "gear":
        save(f"both_{'_'.join([what, *arg])}.json", gear((int(arg[0]), int(arg[1] + "1"), float(arg[2]), int(arg[3]), [float(x) for x in arg[4:]])))
    elif what in ("crowd", "among"):
        (finished, *rest) = (None, *arg) if what == "crowd" else (int(arg[0]), *arg[1:])
        kinds, way, T, J, kappa, units, most = int(rest[0]), int(rest[1] + "1"), *map(float, rest[2:6]), int(rest[6])
        save(f"both_{'_'.join([what, *arg])}.json", crowd(kinds, way, T, J, kappa, units, most, [float(x) for x in rest[7:]], finished))
