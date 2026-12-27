"""What can sit at a voxel's corner: can one plain part meet every limit at once? (question 157v, Q2808 to Q2813)

Usage: co_sheet.py once net T y ...          a closed net on which a full turn of a corner costs T and a lit seam y, both at once: sorts of the corners and signs of the rings (Q2808, Q2809)
       co_sheet.py trade T y                 the same on four corners with two electrons more: what two that trade places count beside one alone (Q2808)
       co_sheet.py body T B units ends deg ...      one corner with its four neighbors. In the middle a plain body on ties, no half unit in it; every crossing turns it by the same angle about the
                                             seam, forward if the number of ends there was even, else back. Its level angle by angle (Q2810, Q2811). units: turning states up to this j,
                                             ends: no more ends at once than that
       co_sheet.py gear ends j by upto       the same body with nothing for a full turn, so each unit of turning stays what it is: level by unit up to j, every so many degrees
       co_sheet.py dear ends ...             how dear the first half unit may be before a plain body lies lower as it is (Q2812)
       co_sheet.py ports ends starts j ...   one unit of turning for good, ports that may turn any way: its lowest level from so many starts by lot
       co_sheet.py down T kappa j ends degrees starts J ...    the whole body on its ties, stiff ports, from nearly no turn downhill; J: price of the first half unit (Q2814, Q2816)
       co_sheet.py first                     where the first step from a plain body turns from downhill to uphill (Q2815)
       co_sheet.py corner degrees ...        closed nets, half a unit at each corner: one corner turned among right ones and among plain ones, and all together (Q2817, Q2818)
       co_sheet.py signs degrees ...         for that, the signs on which the rings of footprints settle
       co_sheet.py new net T kappa j degrees seed J ...        the plain body on its ties as a new corner among right ones on a closed net (Q2819)
       co_sheet.py straight net T J kappa j degrees ...        the same with all ports turned alike, each about its own seam; also on the smallest whole foam, five corners, where no two
                                             seams run between the same two corners (after the lines)
       co_sheet.py half net degrees ...      half a unit there from the start and nothing to pay for a turn: the level over the angle of its four ports (after the lines)
                                             In new, straight and half a net's name can go on: whole-3 has no more than three pairs at once, which is quicker, and in whole-3-plain the other
                                             corners have no turn, with the signs of the rings that suit them best
       co_sheet.py wrong                     what one lit seam of the wrong sign costs on three small nets where all corners are right (after the lines)
       co_sheet.py line way wide ...         Kelvin's foam without end: what a straight line of wrong walls weighs, along a cube's edge (edge, or zigzag: to and fro through six-sided walls) or from voxel to voxel over six-sided walls
                                             (six), in boxes this many voxels wide (Q2813)
       co_sheet.py check                     the body with 24 places against co_twist.py, and its ties by hand
       co_sheet.py table                     all lines, put together from the outputs
Unit: a pair, 1,769 J at a voxel distance of 3.5e-29 m. One kind of particle and its opposite, two spins, step 0.75, price 3. Costs as in the test note: T for one full turn, in between by the
cosine of half the angle; B j (j + 1) for j units of turning; y for a lit seam; ports not in here (kappa, added in the table).
"""
import ctypes
import itertools
import pathlib
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import scipy.linalg
import scipy.sparse as sp
from scipy.optimize import brentq, minimize
from scipy.sparse.linalg import LinearOperator, eigsh

from co_angle import NETS
from co_common import OUT, load, save
from co_pair import star
from co_settle import even
from co_sorts import spin
from co_twist import Wound

WORK = dict(T=.05, y=.016, B=.004, kappa=.005)                       # the working point, fixed in the test note
ROOM = dict(kelvin=.080, ports=.036)                                 # what the rings of footprints win a corner (section 9CZ, N4)


# ---------------------------------------------------------------- closed nets, all costs at once

def seams_lit(w):
    return np.bitwise_count(w.states >> w.ends * w.n).astype(float)


def closed(name, T, y, more=0):
    net = NETS[name]()
    step, pair, price = even(net, .75)
    w = Wound(net, step, pair, np.full(net.n, 3.), more)
    w.still = w.still + y * seams_lit(w)
    w.wind(T, "cos")
    right = (1 << net.n) - 1
    E, x = w.plain(right)                                            # every corner of the right sort: a good start, and the state itself if a full turn costs nothing
    first = np.zeros(w.shape, complex)
    first[:, right] = x
    if T:
        E, psi, miss = w.lowest(first)
    else:
        psi, miss = first, 0.
    return w, E, psi, miss


def once(job):
    name, T, y = job
    w, E, psi, miss = closed(name, T, y)
    return dict(net=name, T=T, y=y, level=E / w.n, miss=miss, two=[w.two(psi, c) for c in range(w.n)], rings=[float(abs(np.vdot(psi, w.ring(t, psi)))) for t in w.rings()],
                lit=float((abs(psi) ** 2).sum(1) @ seams_lit(w)) / len(w.net.seams))


def trade(T, y):
    w, E, psi, miss = closed("four", T, y, 2)
    lone, both = np.array([r[3:] for r in w.trades(psi[None])]).T
    return dict(T=T, y=y, level=E / w.n, miss=miss, lone=[lone.min(), lone.max()], both=[both.min(), both.mean(), both.max()])


# ---------------------------------------------------------------- one plain body

class Plain:
    """A body on ties: its turning states by j and two pointers, up to a largest j. A crossing turns the first pointer; the ties hold the second one to it."""

    def __init__(self, most):
        self.js = np.arange(0, round(2 * most) + 1) / 2
        self.names = [(j, m, n) for j in self.js for m in np.arange(j, -j - 1, -1) for n in np.arange(j, -j - 1, -1)]
        self.half = np.array([round(2 * j) % 2 for j, _, _ in self.names], bool)
        self.square = np.array([j * (j + 1) for j, _, _ in self.names])
        at = {x: i for i, x in enumerate(self.names)}
        rows, cols, vals = [], [], []
        for (j, m, n), i in at.items():                              # half the trace of a turn, as a product with a half unit
            for up, s in itertools.product((.5, -.5), repeat=2):     # up: to j + 1/2 or j - 1/2; s: the half unit's own pointer
                to = (j + up, m + s, n + s)
                if to in at:
                    rows.append(at[to]), cols.append(i), vals.append(.5 * np.sqrt((2 * j + 1) / (2 * to[0] + 1)) * self.join(j, m, up, s) * self.join(j, n, up, s))
        self.cos = sp.csr_matrix((vals, (rows, cols)), shape=(len(at),) * 2)

    @staticmethod
    def join(j, m, up, s):
        """Half a unit s added to j, m: how much of it is j + up, m + s (Clebsch and Gordan)."""
        if up > 0:
            return np.sqrt((j + 2 * s * m + 1) / (2 * j + 1))
        return -2 * s * np.sqrt((j - 2 * s * m) / (2 * j + 1))

    def turn(self, way, angle):
        """The first pointer turned about way by angle."""
        blocks = []
        for j in self.js:
            d = round(2 * j) + 1
            blocks.append(np.kron(scipy.linalg.expm(-1j * angle * np.tensordot(np.asarray(way), spin(j)[0], 1)), np.eye(d)))
        out = sp.csr_matrix(sp.block_diag([sp.csr_matrix(b) for b in blocks]))
        out.data[abs(out.data) < 1e-14] = 0
        out.eliminate_zeros()
        return out

    def held(self, T, B):
        return sp.diags(B * self.square + T / 2) - T / 2 * self.cos


class Places:
    """The same body with 24 places only, those that thirds of a turn about its four seams lead to: to compare with co_twist.py."""

    def __init__(self, ways):
        def times(p, q):
            return np.r_[p[0] * q[0] - p[1:] @ q[1:], p[0] * q[1:] + q[0] * p[1:] + np.cross(p[1:], q[1:])]
        self.clicks = [np.r_[np.cos(np.pi / 3), np.sin(np.pi / 3) * np.asarray(v)] for v in ways]
        self.at, self.times = [np.r_[1., 0, 0, 0]], times
        for p in self.at:
            for c in self.clicks:
                q = times(c, p)
                if min(np.linalg.norm(q - r) for r in self.at) > 1e-9:
                    self.at.append(q)
        assert len(self.at) == 24
        self.half = None

    def turn(self, k):
        to = [int(np.argmin([np.linalg.norm(self.times(self.clicks[k], p) - r) for r in self.at])) for p in self.at]
        return sp.csr_matrix((np.ones(24), (to, range(24))), shape=(24, 24))

    def held(self, T, B):
        return sp.diags([T * (1 - p[0]) / 2 for p in self.at])


class Cross:
    """One corner and its four neighbors. Ends exclude at one and the same corner only; between corners all goes by what the body in the middle does."""

    def __init__(self, ends, price=3., step=.75):
        net = star(4)
        w = Wound(net, np.full(4, step), np.ones(4), np.full(net.n, price), most=ends)
        self.still, self.lit, self.rows = w.still, seams_lit(w), len(w.states)
        odd = np.bitwise_count(w.states & 15) & 1                    # is the number of ends in the middle odd?
        self.ways, self.go = [], []
        for e, (a, b) in enumerate(net.seams):
            assert a == 0
            self.ways.append(np.array(net.tips[e][0]))
            rows, cols, vals = [], [], []
            todo = [((a, s), (b, s), (1, 0), 1j * step) for s in range(4)]
            todo += [((i, k), (j, 2 + l), (0, 0), -1j * net.turn[e][k, l]) for i, j in ((a, b), (b, a)) for k, l in itertools.product((0, 1), repeat=2) if abs(net.turn[e][k, l]) > 1e-12]
            for p, q, before, amp in todo:
                i, j, sign, _ = w.crossing(p, q, before, e)
                even_ = odd[i] == 0                                  # out of an even middle: as it is; else the way back
                rows += [j[even_], i[~even_]]
                cols += [i[even_], j[~even_]]
                vals += [amp * sign[even_], np.conj(amp) * sign[~even_]]
            self.go.append(sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(self.rows,) * 2))

    def lowest(self, body, turns, T, B, y=0., first=None, tol=1e-5):
        """The lowest level, how much of the body is home only after two turns, and the state."""
        held, back = body.held(T, B).tocsr(), [g.conj().T.tocsr() for g in self.go]
        size, still = (self.rows, held.shape[0]), (self.still + y * self.lit)[:, None]
        over, home = [t.tocsr() for t in turns], [t.conj().T.tocsr() for t in turns]

        def act(v):
            v = v.reshape(size)
            out = still * v + (held @ v.T).T
            for g, h, t, u in zip(self.go, back, over, home):
                out += (t @ (g @ v).T).T + (u @ (h @ v).T).T
            return out.ravel()
        if first is None:
            first = np.random.default_rng(157).normal(size=size) + 0j
        E, x = eigsh(LinearOperator((size[0] * size[1],) * 2, act, dtype=complex), k=1, which="SA", v0=first.ravel(), tol=tol, ncv=32, maxiter=4000)
        x = x[:, 0].reshape(size)
        return float(E[0]), float((abs(x[:, body.half]) ** 2).sum()) if body.half is not None else None, x


class Unit:
    """The same body with nothing for a full turn: its second pointer is then a bystander, and one j stays one j for good."""

    def __init__(self, j):
        self.j, self.many, self.half = j, round(2 * j) + 1, None

    def turn(self, way, angle):
        return sp.csr_matrix(scipy.linalg.expm(-1j * angle * np.tensordot(np.asarray(way), spin(self.j)[0], 1)))

    def held(self, T, B):
        return sp.identity(self.many, format="csr") * (B * self.j * (self.j + 1))


CROSS = {}


def gear_at(job):
    """One unit of turning j for good, all four ports turned by deg: the level without what the unit itself costs."""
    j, ends, deg = job
    cross, body = CROSS.setdefault(ends, Cross(ends) if ends not in CROSS else None), Unit(j)
    E, _, x = cross.lowest(body, [body.turn(v, np.radians(deg)) for v in cross.ways], 0., 0., WORK["y"])
    return dict(j=j, ends=ends, deg=deg, level=E, lit=float((abs(x) ** 2).sum(1) @ cross.lit))


def turns_of(j, v):
    """Four turns given by their axes times their angles, for a body with j units."""
    return [scipy.linalg.expm(-1j * np.tensordot(x, spin(j)[0], 1)) for x in v]


def own(cross, j, v, B, first=None):
    """The lowest level at these turns with j units of turning for good, with what the unit costs; and what each port's crossings bring, as a table to be met by its turn."""
    t = [sp.csr_matrix(x) for x in turns_of(j, v)]
    E, _, x = cross.lowest(None if j is None else Unit(j), t, 0., B, WORK["y"], first)
    return E, x, [(x.conj().T @ (g @ x)) for g in cross.go]


def best_ports(job):
    """One unit of turning j for good and four ports that may turn any way, by any angle: a lowest level from one start by lot (the ports' own cost left out). At the place found: the levels of
    the other units there, and how the four turns stand to each other."""
    j, ends, seed, start = job
    cross = CROSS[ends] = CROSS.get(ends) or Cross(ends)
    if start is None:
        rng = np.random.default_rng([157, 23, round(2 * j), seed])
        v = rng.normal(size=(4, 3))
        v = v / np.linalg.norm(v, axis=1)[:, None] * np.radians(rng.uniform(20, 180, 4))[:, None]
    else:
        v = np.array(start, float)
    keep = {}

    def f(flat):
        v = flat.reshape(4, 3)
        E, x, M = own(cross, j, v, 0., keep.get("x"))
        keep["x"] = x
        slope, eps = np.zeros((4, 3)), 1e-5
        for p, i in itertools.product(range(4), range(3)):
            d = np.zeros(3)
            d[i] = eps
            up, down = (2 * np.real(np.sum(turns_of(j, [v[p] + s * d])[0] * M[p])) for s in (1, -1))
            slope[p, i] = (up - down) / (2 * eps)
        return E, slope.ravel()
    got = minimize(f, v.ravel(), jac=True, method="L-BFGS-B", options=dict(maxiter=120, ftol=1e-7, gtol=1e-4))
    v = got.x.reshape(4, 3)
    size = np.linalg.norm(v, axis=1)
    q = np.array([np.r_[np.cos(s / 2), np.sin(s / 2) * x / s] for s, x in zip(size, v)])
    rounds = np.degrees(2 * np.arccos(np.clip(abs(q @ q.T), 0, 1)))                                       # how far one port's turn is from another's
    other = {f"{u:g}": own(cross, u, v, 0.)[0] for u in np.arange(1, 9) / 2}
    return dict(j=j, ends=ends, seed=seed, level=float(got.fun), rounds=int(got.nfev), degrees=np.degrees(2 * np.arccos(np.clip(abs(q[:, 0]), 0, 1))).round(1).tolist(),
                between=rounds[np.triu_indices(4, 1)].round(1).tolist(), others=other, v=v.tolist())


def down(job):
    """The whole body with its ties, ports with a cost of their own that may turn any way: from nearly no turn (small degrees, axes by lot) downhill in small steps, all at rest. What the
    level does on the way and where it ends."""
    T, J, kappa, units, ends, small, seed = job
    cross, body = CROSS.setdefault(ends, CROSS.get(ends) or Cross(ends)), Plain(units)
    B, rng, eps = J / .75, np.random.default_rng([157, 24, seed]), 1e-5
    v = rng.normal(size=(4, 3))
    v = np.radians(small) * v / np.linalg.norm(v, axis=1)[:, None]
    ways, last, path, move = [(k, [i for i, n in enumerate(body.names) if n[0] == k]) for k in body.js], None, [], np.radians(4.)

    def turn(x):
        return sp.csr_matrix(sp.block_diag([np.kron(scipy.linalg.expm(-1j * np.tensordot(x, spin(k)[0], 1)), np.eye(round(2 * k) + 1)) for k in body.js]))

    def cost(v):
        return kappa * (1 - np.cos(np.linalg.norm(v, axis=1) / 2)).sum()
    for k in range(300):
        E, half, x = cross.lowest(body, [turn(p) for p in v], T, B, WORK["y"], last, 1e-6)
        last, whole = x, E + cost(v)
        share = {f"{u:g}": round(float((abs(x[:, at]) ** 2).sum()), 3) for u, at in ways}
        path.append((whole, float(np.degrees(np.linalg.norm(v, axis=1)).mean()), half, share))
        slope = np.zeros((4, 3))
        M = [x.conj().T @ (g @ x) for g in cross.go]
        for p, i in itertools.product(range(4), range(3)):
            d = np.zeros((4, 3))
            d[p, i] = eps
            up, down_ = (2 * np.real(turn(v[p] + s * d[p]).multiply(M[p]).sum()) + cost(v + s * d) for s in (1, -1))
            slope[p, i] = (up - down_) / (2 * eps)
        size = np.linalg.norm(slope, axis=1).max()
        if len(path) > 1 and whole > path[-2][0]:
            move /= 2                                                # past the lowest point of this way
        if move < np.radians(.05) or size < 1e-7 or k > 25 and path[-9][0] - whole < 2e-5:
            break
        v = v - slope / size * move
    q = np.array([np.r_[np.cos(np.linalg.norm(x) / 2), np.sin(np.linalg.norm(x) / 2) * x / np.linalg.norm(x)] for x in v])
    between = np.degrees(2 * np.arccos(np.clip(abs(q @ q.T), 0, 1)))[np.triu_indices(4, 1)]
    levels = np.array([p[0] for p in path])
    return dict(T=T, J=J, kappa=kappa, units=units, ends=ends, small=small, seed=seed, start=float(levels[0]), end=float(levels[-1]), climb=float((levels - np.minimum.accumulate(levels)).max()),
                half=path[-1][2], share=path[-1][3], degrees=np.degrees(np.linalg.norm(v, axis=1)).round(1).tolist(), between=between.round(1).tolist(), rounds=len(path), slope=float(size),
                path=[(round(a, 6), round(b_, 1), round(c, 4)) for a, b_, c, _ in path[::max(1, len(path) // 30)]])


def body_at(job):
    T, B, units, ends, deg = job
    cross, body = Cross(ends), Plain(units)
    turns = [body.turn(v, np.radians(deg)) for v in cross.ways]
    E, half, x = cross.lowest(body, turns, T, B, WORK["y"])
    return dict(T=T, B=B, units=units, ends=ends, deg=deg, level=E, half=half, rest=float(np.linalg.eigvalsh(body.held(T, B).toarray())[0]),
                top=float((abs(x[:, body.square > units * (units + 1) - 1e-9]) ** 2).sum()), pairs=float((abs(x) ** 2).sum(1) @ cross.still) / 6)


AMONG = """
#include <stdint.h>
#include <string.h>
typedef float real;
/* one seam: every state of the ends (a row of d x k body states) first gets the tables of its class, then the ends move */
void seam(int N, int d, int k, const int *ptr, const int *col, const real *val, const uint8_t *cls, const real *A, const real *B, int turn, const real *psi, real *out, real *tmp) {
    int w = d * k;
    for (int n = 0; n < N; n++) {
        const real *x = psi + 2L * n * w;
        real *z = tmp + 2L * n * w, y[2 * 512];
        const real *b = B + 2L * cls[n] * k * k, *a = A + 2L * cls[n] * d * d;
        memset(y, 0, sizeof(real) * 2 * w);
        for (int i = 0; i < k; i++) for (int j = 0; j < k; j++) {
            real br = b[2 * (i * k + j)], bi = b[2 * (i * k + j) + 1];
            if (br == 0 && bi == 0) continue;
            for (int m = 0; m < d; m++) {
                const real *s = x + 2 * (m * k + j);
                real *t = y + 2 * (m * k + i);
                t[0] += br * s[0] - bi * s[1], t[1] += br * s[1] + bi * s[0];
            }
        }
        if (!turn) { memcpy(z, y, sizeof(real) * 2 * w); continue; }
        memset(z, 0, sizeof(real) * 2 * w);
        for (int i = 0; i < d; i++) for (int j = 0; j < d; j++) {
            real ar = a[2 * (i * d + j)], ai = a[2 * (i * d + j) + 1];
            if (ar == 0 && ai == 0) continue;
            for (int m = 0; m < k; m++) {
                const real *s = y + 2 * (j * k + m);
                real *t = z + 2 * (i * k + m);
                t[0] += ar * s[0] - ai * s[1], t[1] += ar * s[1] + ai * s[0];
            }
        }
    }
    for (int r = 0; r < N; r++) for (int q = ptr[r]; q < ptr[r + 1]; q++) {
        real vr = val[2 * q], vi = val[2 * q + 1], *o = out + 2L * r * w;
        const real *z = tmp + 2L * col[q] * w;
        for (int m = 0; m < 2 * w; m += 2) o[m] += vr * z[m] - vi * z[m + 1], o[m + 1] += vr * z[m + 1] + vi * z[m];
    }
}
"""


class Among:
    """A plain body on ties at corner 0 of a closed net whose other corners are all of the right sort already (half a unit, a third of a turn at each port). One kind in full, every state of the
    ends, nothing for a lit seam. In whole-3 no more than three pairs are there at once, in whole-3-plain the other corners have no turn, and their half units nothing to do."""

    def __init__(self, name, step=.75):
        from co_wind import PARTS, One, places
        name, *how = name.split("-")
        pairs, plain = min((int(x) for x in how if x.isdigit()), default=99), "plain" in how
        self.net = net = NETS[name]()
        st, pair, _ = even(net, step)
        one, (at, way) = One(net, -1, np.complex64), places(net)
        one.ready(np.ones(len(net.seams)), st, pair, np.full(net.n, 3.))
        keep = np.flatnonzero(one.at.sum(0) <= 2 * pairs)
        self.over, self.still, self.rows, self.k = [h[keep][:, keep] for h in one.over], one.still.real.ravel()[keep], len(keep), 1 if plain else 1 << net.n - 1
        third = np.concatenate([np.full((len(net.seams), 2, 1), .5), np.sqrt(.75) * way], -1)
        T = np.einsum("eki,wixy->ekwxy", third, PARTS)               # by seam, end, parity of the corner
        odd, self.cls, self.B, self.mine, self.ways = one.at[:, keep] % 2, [], [], [], []

        def put(c, t):
            return np.kron(np.kron(np.eye(1 << c - 1), t), np.eye(1 << net.n - 1 - c)) if c and not plain else np.eye(self.k)
        for e, (a, b) in enumerate(net.seams):
            assert b
            self.cls.append((2 * odd[a] + odd[b]).astype(np.uint8))
            self.B.append(np.array([put(a, T[e, 0, i]) @ put(b, T[e, 1, j]) for i in (0, 1) for j in (0, 1)]).astype(np.complex64))
            if a == 0:
                self.mine.append(e), self.ways.append(way[e, 0])
        if plain:
            self.B = [np.complex64(x) * b for x, b in zip(min(net.choices(), key=self.bare), self.B)]
        where = pathlib.Path(tempfile.mkdtemp())
        (where / "seam.c").write_text(AMONG)
        subprocess.run(["cc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", "-o", where / "seam.so", where / "seam.c"], check=True)
        self.fast = ctypes.CDLL(str(where / "seam.so")).seam

    def bare(self, signs):
        """The level where no corner has any turn, with these signs of the seams."""
        H = sp.diags(self.still.astype(np.complex64)) + sum(x * h for x, h in zip(signs, self.over))
        return eigsh(H, k=1, which="SA", v0=np.random.default_rng(157).normal(size=self.rows).astype(np.complex64), tol=1e-5, return_eigenvectors=False)[0]

    def seam(self, e, d, A, psi, out, cls=None, B=None):
        H, ptr = self.over[e], lambda x: x.ctypes.data_as(ctypes.c_void_p)
        A = np.zeros((4, d, d), np.complex64) if A is None else A
        self.fast(self.rows, d, self.k, ptr(H.indptr), ptr(H.indices), ptr(H.data), ptr(self.cls[e]), ptr(A), ptr(self.B[e] if B is None else B), int(A.any()), ptr(psi), ptr(out), ptr(self.tmp))
        return out

    def lowest(self, body, turns, T, B, first=None, tol=1e-5):
        held = body.held(T, B).toarray().astype(np.complex64)
        d = len(held)
        shape = (self.rows, d, self.k)
        self.tmp = np.zeros(shape, np.complex64)
        tables = [np.array([t, t, t.conj().T, t.conj().T]).astype(np.complex64) for t in (np.asarray(t.todense()) for t in turns)]

        def act(v):
            v = np.ascontiguousarray(v.reshape(shape), np.complex64)
            out = np.einsum("ij,njk->nik", held, v) + self.still[:, None, None].astype(np.float32) * v
            out = np.ascontiguousarray(out, np.complex64)
            for e in range(len(self.over)):
                self.seam(e, d, tables[self.mine.index(e)] if e in self.mine else None, v, out)
            return out.ravel()
        if first is None:
            rng = np.random.default_rng(157)
            first = (rng.normal(size=shape) + 1j * rng.normal(size=shape)) / (1 + self.still[:, None, None])
        E, x = eigsh(LinearOperator((np.prod(shape),) * 2, act, dtype=np.complex64), k=1, which="SA", v0=first.ravel().astype(np.complex64), tol=tol, ncv=20, maxiter=2000)
        x = np.ascontiguousarray(x[:, 0].reshape(shape), np.complex64)
        half = float((abs(x[:, body.half]) ** 2).sum()) if body.half is not None else None
        # what each port's crossings bring, out of an even corner: a table to be met by the port's turn
        M = []
        for e in self.mine:
            even_only = self.B[e].copy()
            even_only[2:] = 0
            y = self.seam(e, d, None, x, np.zeros(shape, np.complex64), B=even_only)
            M.append(np.einsum("nik,njk->ij", x.conj(), y))
        return float(E[0]), half, x, M


def new_corner(job):
    """As down(), but on a closed net among corners of the right sort."""
    name, T, J, kappa, units, small, seed = job
    net, body = Among(name), Plain(units)
    B, rng, eps = J / .75, np.random.default_rng([157, 25, seed]), 1e-4
    v = rng.normal(size=(4, 3))
    v = np.radians(small) * v / np.linalg.norm(v, axis=1)[:, None]
    ways, last, path, move = [(k, [i for i, n in enumerate(body.names) if n[0] == k]) for k in body.js], None, [], np.radians(6.)

    def turn(x):
        return sp.csr_matrix(sp.block_diag([np.kron(scipy.linalg.expm(-1j * np.tensordot(x, spin(k)[0], 1)), np.eye(round(2 * k) + 1)) for k in body.js]))

    def cost(v):
        return kappa * (1 - np.cos(np.linalg.norm(v, axis=1) / 2)).sum()
    E, _, x, _ = net.lowest(Unit(0), [Unit(0).turn((0, 0, 1), 0)] * 4, 0., 0.)                               # a body that has never turned: a good place to start from
    last = np.zeros((net.rows, len(body.names), net.k), np.complex64)
    last[:, 0] = x[:, 0]
    last += 1e-3 * np.random.default_rng(157).normal(size=last.shape) / (1 + net.still[:, None, None])
    for k in range(120):
        E, half, x, M = net.lowest(body, [turn(p) for p in v], T, B, last, 1e-4)
        last, whole = x, E + cost(v)
        share = {f"{u:g}": round(float((abs(x[:, at]) ** 2).sum()), 3) for u, at in ways}
        path.append((round(whole, 6), round(float(np.degrees(np.linalg.norm(v, axis=1)).mean()), 1), round(half, 4), share))
        slope = np.zeros((4, 3))
        for p, i in itertools.product(range(4), range(3)):
            d = np.zeros((4, 3))
            d[p, i] = eps
            up, down_ = (2 * np.real(turn(v[p] + s * d[p]).multiply(M[p]).sum()) + cost(v + s * d) for s in (1, -1))
            slope[p, i] = (up - down_) / (2 * eps)
        size = np.linalg.norm(slope, axis=1).max()
        if len(path) > 1 and whole > path[-2][0]:
            move /= 2
        if move < np.radians(.1) or size < 1e-7 or k > 25 and path[-9][0] - whole < 1e-4:
            break
        v = v - slope / size * move
    q = np.array([np.r_[np.cos(np.linalg.norm(x) / 2), np.sin(np.linalg.norm(x) / 2) * x / np.linalg.norm(x)] for x in v])
    between = np.degrees(2 * np.arccos(np.clip(abs(q @ q.T), 0, 1)))[np.triu_indices(4, 1)]
    levels = np.array([p[0] for p in path])
    return dict(net=name, T=T, J=J, kappa=kappa, units=units, small=small, seed=seed, start=float(levels[0]), end=float(levels[-1]), climb=float((levels - np.minimum.accumulate(levels)).max()),
                half=path[-1][2], share=path[-1][3], degrees=np.degrees(np.linalg.norm(v, axis=1)).round(1).tolist(), between=between.round(1).tolist(), rounds=len(path), slope=float(size), path=path)


def straight(job):
    """The same new corner, but its four ports turned all alike, each about its own seam: the level over the angle. The net "whole" is the smallest whole foam, five corners, each joined
    to each other once, so that no two seams run between the same two corners."""
    name, T, J, kappa, units, degrees = job
    net, body = Among(name), Plain(units)
    rows = []
    noise = np.random.default_rng(157).normal(size=(net.rows, len(body.names), net.k)).astype(np.float32) / (1 + net.still[:, None, None].astype(np.float32)) ** 2
    last = (noise + 0j).astype(np.complex64)
    for x in degrees:                                   # ports turned alike keep the net's own likeness, so the next search has to start with a bit of everything
        turns = [sp.csr_matrix(sp.block_diag([np.kron(scipy.linalg.expm(-1j * np.radians(x) * np.tensordot(way, spin(k)[0], 1)), np.eye(round(2 * k) + 1)) for k in body.js])) for way in net.ways]
        E, _, last, _ = net.lowest(body, turns, T, J / .75, last / np.linalg.norm(last) + .1 * noise / np.linalg.norm(noise), 1e-4)
        share = [round(float((abs(last[:, [i for i, n in enumerate(body.names) if n[0] == k]]) ** 2).sum()), 4) for k in body.js]
        rows.append((x, E + len(net.ways) * kappa * (1 - np.cos(np.radians(x) / 2)), *share))
        print(name, T, J, kappa, units, "degrees, level, share of no turning, half a unit, a whole one ...:", np.round(rows[-1], 5).tolist(), flush=True)
    return dict(net=name, T=T, J=J, kappa=kappa, units=units, rows=rows)


def half(job):
    """Half a unit at corner 0 from the start and nothing to pay for a turn, its four ports turned alike: the level over the angle."""
    name, degrees = job
    net, body, rows = Among(name), Unit(.5), []
    for x in degrees:
        rows.append((x, net.lowest(body, [body.turn(way, np.radians(x)) for way in net.ways], 0., 0.)[0]))
        print(name, "degrees, level:", np.round(rows[-1], 5).tolist(), flush=True)
    return dict(net=name, rows=rows)


def wrong():
    """Every corner right: the level, and how much higher it is with one seam's sign the other way, each seam in turn."""
    from co_settle import exclude
    out = []
    for name in ("four", "ports4", "whole"):
        net = NETS[name]()
        step, pair, _ = even(net, .75)

        def level(signs):
            return exclude(net, signs, step, pair, np.full(net.n, 3.))[0] * net.n
        best = min(net.choices(), key=level)
        up = [level([-x if i == e else x for i, x in enumerate(best)]) - level(best) for e in range(len(net.seams))]
        out.append(dict(net=name, level=float(level(best)), up=[float(min(up)), float(max(up))]))
        print(out[-1], flush=True)
    return out


SETTLED = np.array([1, -1, 1, -1, 1, -1, -1, 1.])                    # signs of the eight seams of ports4 on which plain corners lie lowest (found by signs(), all 32 ways tried)


def corners(name, which, degrees, signs=None, close=3e-4):
    """One kind in full on a closed net, half a unit at each corner, ports turned about their seams. which: old, corner 0 is turned by so many degrees and all others by a third; plain, the
    others have no turn; all, every corner is turned alike."""
    from co_wind import One, places
    net = NETS[name]()
    step, pair, _ = even(net, .75)
    (at, way), one = places(net), One(net, -1, np.complex64)
    one.ready(np.ones(len(net.seams)) if signs is None else np.asarray(signs, float), step, pair, np.full(net.n, 3.))

    def turned(deg):
        x = np.radians(deg) / 2
        return np.concatenate([np.full((len(net.seams), 2, 1), np.cos(x)), np.sin(x) * way], -1)
    mine, X, out = at[..., 0] == 0, None, []
    for d in degrees:
        W = (turned(d) if which == "all" else turned(120 if which == "old" else 0)).copy()
        W[mine] = turned(d)[mine]
        for _ in range(6):
            w, X, left = one.lowest(W, X, close=close, most=40 if X is None else 16)
            if left < 1e-3:
                break
        out.append(dict(deg=d, level=float(w[0]), left=left))
    return out


def signs(job):
    """No corner turned, or one of them by a third among plain ones: the lowest level with these signs on the seams, three of which can be had by naming."""
    deg, free = job
    net, tree, seen = NETS["ports4"](), [], {0}
    for _ in range(3):
        for e, (a, b) in enumerate(net.seams):
            if (a in seen) != (b in seen):
                tree.append(e)
                seen |= {a, b}
                break
    s = np.ones(8)
    s[[e for e in range(8) if e not in tree]] = free
    x = corners("ports4", "plain", [deg], s, 1e-3)[0]
    return dict(deg=deg, signs=s.tolist(), level=x["level"], left=x["left"])


def first(job):
    """The price of the first half unit at which the first step from a plain body turns from downhill to uphill, on the cross, ports turned about their seams; and what the hand sum says."""
    T, kappa = job
    cross, body, g = Cross(4), Plain(1.), .25

    def wins(J, deg=2.):
        E = [cross.lowest(body, [body.turn(v, np.radians(d)) for v in cross.ways], T, J / .75, WORK["y"], None, 1e-9)[0] for d in (0., deg)]
        return (E[0] - E[1]) / np.radians(deg) ** 2 > kappa / 2
    star = T / 4 * np.sqrt(2 * g / kappa)
    low, high = .3 * star, 3 * star
    for _ in range(9):
        J = np.sqrt(low * high)
        low, high = (J, high) if wins(J) else (low, J)
    return dict(T=T, kappa=kappa, J=float(np.sqrt(low * high)), hand=float(star))


def dear(ends):
    """How dear the first half unit may be at the most: the plain body as it is against half a unit with all four ports at their best angle, all other costs at the working point."""
    cross, body, T, k = Cross(ends), Plain(1.), WORK["T"], WORK["kappa"]

    def gap(J):
        plain = cross.lowest(body, [body.turn(v, 0.) for v in cross.ways], T, J / .75, WORK["y"])[0]
        wound = min(cross.lowest(body, [body.turn(v, np.radians(d)) for v in cross.ways], T, J / .75, WORK["y"])[0] + 4 * k * (1 - np.cos(np.radians(d) / 2)) for d in (112., 116., 120.))
        return plain - wound
    return dict(ends=ends, J=float(brentq(gap, .1, .9, xtol=1e-4)), wins=gap(.1))


def many(work, jobs, file):
    with ProcessPoolExecutor(4) as pool:
        out = []
        for x in pool.map(work, jobs):
            out.append(x)
            print({k: (round(v, 7) if isinstance(v, float) else v) for k, v in x.items()}, flush=True)
    save(file, out)
    return out


# ---------------------------------------------------------------- a line of wrong walls

EDGE = 2 ** (1 / 3)                                                  # Kelvin's cube, two voxels of room 1; places below in quarters of it
WIDE = 3.5e-29                                                        # voxel distance that goes with 1,769 J a pair, m
FAR = 1.1635                                                         # mean distance of a voxel from its 14 neighbors, in cube roots of its room


class Box:
    """Kelvin's foam in a long box that repeats: thin along the lines (one voxel's step), wide across. way: edge, the lines run through four-sided walls; six, through six-sided ones;
    zigzag, along the cube's edge as well, but to and fro through six-sided walls (found by the independent check of 27 December)."""

    def __init__(self, way, wide):
        along, u, w = dict(edge=((4, 0, 0), (0, 4, 0), (0, 0, 4)), six=((2, 2, 2), (4, -4, 0), (0, 4, -4)), zigzag=((4, 0, 0), (0, 4, 0), (0, 0, 4)))[way]
        self.box = np.array([along, wide * np.array(u), wide * np.array(w)])
        into, r = np.linalg.inv(self.box), 4 * wide + 4
        half = np.array([wide // 2, wide - wide // 2]) if way == "edge" else np.array([wide // 2, 0])
        self.second = half / wide if way == "six" else np.array([.5, .5])              # where the second line runs, in shares of the box (a row of voxels' middles both times)
        every = np.array([p for p in itertools.product(range(-r, 2 * r), repeat=3) if sorted(x % 4 for x in p) in ([0, 1, 2], [0, 2, 3])])
        share = every @ into
        inside = every[((share > -1e-9) & (share < 1 - 1e-9)).all(1)]
        self.n, at = len(inside), {}
        for i, p in enumerate(inside):
            at[tuple(np.round((p @ into) % 1, 6) % 1)] = i
        a, b, d, hop = [], [], [], []
        for i, p in enumerate(inside):
            for x in itertools.product((-1, 0, 1), repeat=3):
                if np.abs(x).sum() == 2 and sorted(v % 4 for v in p + x) in ([0, 1, 2], [0, 2, 3]):
                    s = (p + x) @ into
                    j = at[tuple(np.round(s % 1, 6) % 1)]
                    a.append(i), b.append(j), d.append(x), hop.append(np.floor(s + 1e-9))
        self.a, self.b, self.d, self.hop = np.array(a), np.array(b), np.array(d, float), np.array(hop)
        assert len(a) == 4 * self.n and self.n == round(6 * abs(np.linalg.det(self.box)) / 32)
        if way == "zigzag":
            self.sign = self.folded(inside, wide)
            return
        flat = (inside @ into)[:, 1:]                                                  # looked at along the lines
        bend = self.second / 2 + np.array([.0137, -.0211]) / wide                      # the sheet between the two lines goes over a bend, so that it meets no corner
        self.sign = np.ones(len(a))
        for i, (p, x) in enumerate(zip(flat[self.a], self.d @ into[:, 1:])):
            for t in itertools.product((-1, 0, 1), repeat=2):
                for one, two in ((np.zeros(2), bend), (bend, self.second)):
                    self.sign[i] *= -1 if self.meet(p, p + x, one + t, two + t) else 1

    def folded(self, inside, wide):
        """A folded sheet hung between two zigzag lines half a box apart: a minus for each time a seam goes through it. It bends half way, so that it meets no corner."""
        sign, far = np.ones(len(self.a)), np.array([0., 4 * (wide // 2), 4 * (wide - wide // 2)])
        mid = far / 2 + np.array([.031, .0137, -.0211])
        for start, step in (((0, 0, 0), (2, 2, 2)), ((2, 2, 2), (2, -2, -2))):
            for foot, over in ((np.zeros(3), mid), (mid, far - mid)):
                M = np.stack([self.d, -np.broadcast_to(np.array(step, float), self.d.shape), -np.broadcast_to(over, self.d.shape)], 2)
                for t in itertools.product((-1, 0, 1), repeat=3):
                    x = np.linalg.solve(M, (np.array(start) + foot + np.array(t) @ self.box - inside[self.a])[..., None])[..., 0]
                    sign[((x > 0) & (x < 1)).all(1)] *= -1
        return sign

    @staticmethod
    def meet(p, q, r, s):
        def side(a, b, c):
            return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
        return side(p, q, r) * side(p, q, s) < 0 and side(r, s, p) * side(r, s, q) < 0

    def level(self, k, sign, step=.75):
        """The vacuum's level, one kind: prices less all the singular values of prices, steps and directed pulls (section 9MH)."""
        phase = np.exp(1j * self.hop @ np.asarray(k)) * sign
        n = self.d / np.sqrt(2)
        spins = [2 * s for s in spin(.5)[0]]
        M = 4 * step * sp.identity(2 * self.n, dtype=complex, format="csr")
        M = M - step * sp.kron(sp.csr_matrix((phase, (self.b, self.a)), shape=(self.n,) * 2), np.eye(2))
        for x in range(3):
            M = M + sp.kron(sp.csr_matrix((phase * n[:, x], (self.b, self.a)), shape=(self.n,) * 2), spins[x])
        M = M.toarray()
        return 8 * step * self.n - np.sqrt(np.clip(np.linalg.eigvalsh(M.conj().T @ M), 0, None)).sum()


BOXES = {}


def line_at(job):
    way, wide, k = job
    box = BOXES[way, wide] = BOXES.get((way, wide)) or Box(way, wide)
    return [float(box.level(k, box.sign)), float(box.level(k, np.ones(len(box.a)))), box.n]


def line(way, wides, along=8, across=2):
    """Two straight lines, half a box apart, every wall they go through wrong. What one of them weighs for each voxel of way, less the same box with none."""
    step = EDGE * np.sqrt(3) / 2 if way == "six" else EDGE
    out = []
    ks = [(2 * np.pi * (i + .5) / along, 2 * np.pi * (j + .5) / across, 2 * np.pi * (l + .5) / across) for i in range(along // 2) for j in range(across) for l in range(across)]
    with ProcessPoolExecutor(4) as pool:
        for wide in wides:
            got = np.array(list(pool.map(line_at, [(way, wide, k) for k in ks])))
            wrong, plain, n = got.mean(0)
            out.append(dict(way=way, wide=wide, corners=int(n), plain=plain / n, wall=(wrong - plain) / 2, voxel=(wrong - plain) / 2 * FAR / step))
            print(out[-1], flush=True)
    return out


PAIR_J, FINE = 1769., 1e-31                                          # a pair at a voxel distance of 3.5e-29 m; the size at which Grant wants joules (27 December)


def table():
    """Every line of the test note, and what was seen beside them, from the outputs."""
    J = lambda x: f"{x * PAIR_J:.0f} J, {x * PAIR_J * WIDE / FINE / 1e3:.3g} kJ at 1e-31 m"
    few = lambda x, d=3: f"{min(x):.{d}f} to {max(x):.{d}f}"
    out, T, y = [], f"{WORK['T']:g}", f"{WORK['y']:g}"
    for name in ("four", "ports4"):
        x = load(f"sheet_once_{name}_{T}_{y}.json")
        out.append(f"Q2808  {name}, both costs: home only after two {min(x['two']):.5f}, a ring keeps {few(x['rings'], 5)} of its sign, a seam is lit {x['lit']:.3f} of the time")
    x = load(f"sheet_trade_{T}_{y}.json")
    out.append(f"Q2808  four corners, two electrons that trade count {np.mean(x['both']):.5f} in the mean, one alone {np.mean(x['lone']):.5f}")
    for name in ("four", "ports4"):
        lost = {k: 1 - np.mean(load(f"sheet_once_{name}_{k[0]}_{k[1]}.json")["rings"]) for k in ((T, y), (T, "0"), ("0", y))}
        out.append(f"Q2809  {name}: a ring loses {lost[T, y]:.6f} with both, {lost[T, '0']:.6f} and {lost['0', y]:.6f} with one at a time, over their sum {lost[T, y] / (lost[T, '0'] + lost['0', y]):.3f}")
    x = load("sheet_body_0.05_0.004_2_4.json")
    ports = lambda d: 4 * WORK["kappa"] * (1 - np.cos(np.radians(d) / 2))
    level = [(r["level"] + ports(r["deg"]), r["deg"], r["half"]) for r in sorted(x, key=lambda r: r["deg"])]
    low = min(level)
    out.append(f"Q2810  first half unit .003, ports about their seams: falls by {level[0][0] - low[0]:.3f} pairs, lowest at {low[1]:g} degrees")
    out.append(f"Q2811  half units there {low[2]:.3f}, at no turn {level[0][2]:.3f}")
    gear = load("sheet_gear_4.json")
    for B in (WORK["B"], .1 / .75):                                    # each unit of turning by itself, its own cost and the ports' on top: where a body with nothing for a full turn would sit
        best = min((r["level"] + B * r["j"] * (r["j"] + 1) + ports(r["deg"]), r["j"], r["deg"]) for r in gear)
        path = [min((r["level"] + B * r["j"] * (r["j"] + 1) + ports(r["deg"]), r["j"]) for r in gear if r["deg"] == d) for d in sorted({r["deg"] for r in gear})]
        lev = np.array([p[0] for p in path])[: sorted({r["deg"] for r in gear}).index(best[2]) + 1]             # up to the lowest point of all
        climb = lev - np.minimum.accumulate(lev)
        stuck = int(np.argmin(lev[: climb.argmax() + 1]))
        out.append(f"Q2810  gears, first half unit {B * .75:g}: best {best[1]:g} units at {best[2]:g} degrees; the lowest gear at each angle climbs by {climb.max():.3f} pairs on the way ({J(climb.max())}), "
                   f"from {path[stuck][1]:g} units at {sorted({r['deg'] for r in gear})[stuck]:g} degrees")
    for x in load("sheet_dear.json"):
        out.append(f"Q2812  up to {x['ends']} ends: a plain body stays the lowest from {x['J']:.3f} pairs on ({J(x['J'])}); at .1 the wound one lies {x['wins']:.3f} lower ({J(x['wins'])})")
    for way in ("edge_2_4_6_8", "six_2_4_6"):
        w = [r["voxel"] for r in load(f"sheet_line_{way}.json")]
        out.append(f"Q2813  a line of wrong walls, {way.split('_')[0]}: {', '.join(f'{v:.4f}' for v in w)} pairs a voxel distance, by width; "
                   + "; ".join(f"G mu/c^2 {w[-1] * PAIR_J * WIDE / a / a * 6.674e-11 / (2.998e8) ** 4:.1e} at {a:g} m" for a in (WIDE, 3.7e-31, FINE)) + " for one kind")
    runs = lambda f: [(r["J"], r["seed"], r["share"], r["between"], r["climb"], r["start"], r["end"], r["half"]) for r in load(f)]
    for r in runs("sheet_down_0.05_0.005_1.5_6_2_1-3_0.1.json"):
        out.append(f"Q2814  first half unit {r[0]:g}, start {r[1]}, up to 6 ends: half units {r[7]:.4f}, ports {min(r[3])} to {max(r[3])} degrees apart, climbs by {r[4]:.0e}, level {r[5]:.4f} to {r[6]:.4f}")
    x = load("sheet_first.json")
    out.append("Q2815  first step downhill up to J over the hand sum: " + ", ".join(f"{r['J'] / r['hand']:.3f} (T {r['T']:g}, k {r['kappa']:g})" for r in x))
    for price in (.05, .08):
        r = [q for q in runs("sheet_down_0.05_0.005_1.5_4_2_8_0.05_0.08.json") if q[0] == price]
        ends = [max(q[2], key=q[2].get) for q in r]
        out.append(f"Q2816  first half unit {price:g}: of {len(r)} starts " + ", ".join(f"{ends.count(k)} end at {k}" for k in sorted(set(ends))) + f", level {few([q[6] for q in r], 5)}, climb at the most {max(q[4] for q in r):.4f}")
    out.append("beside  one start each, up to 4 ends: " + "; ".join(f"{q[0]:g} -> {max(q[2], key=q[2].get)}" for q in sorted(runs("sheet_down_0.05_0.005_1.5_4_2_1_0.06_0.07_0.08_0.09_0.11_0.125_0.15_0.2.json"))))
    for name in ("four_old", "ports4_old", "ports4_plain", "ports4_all"):
        x = load(f"sheet_corner_{name}.json")
        e = [r["level"] - x[0]["level"] for r in x]
        out.append(f"Q281{7 if 'old' in name else 8}  {name}: " + ", ".join(f"{v:+.4f} at {r['deg']:g}" for v, r in zip(e, x)))
    for deg in (0, 120):
        x = sorted([r for r in load("sheet_signs.json") if r["deg"] == deg], key=lambda r: r["level"])
        out.append(f"Q2818  signs of the rings, one corner among plain ones at {deg}: lowest {x[0]['level']:.4f} of {len(x)} ways, next {x[1]['level']:.4f}, highest {x[-1]['level']:.4f}")
    new = [r for p in OUT.glob("sheet_new_*.json") for r in load(p.name)]
    for r in sorted(new, key=lambda r: (r["net"], r["units"] != 1, r["J"])):
        out.append(f"{'Q2819 ' if r['net'] == 'ports4' and r['units'] == 1 else 'beside'} a new corner on {r['net']}, up to {r['units']:g} units, first half unit {r['J']:g}, start {r['seed']}: "
                   f"half units {r['half']:.4f}, one unit {r['share'].get('1', 0):.3f}, ports {min(r['between'])} to {max(r['between'])} degrees apart, climbs by {r['climb']:.5f}, level {r['start']:.4f} to {r['end']:.4f}")
    for p in sorted(OUT.glob("sheet_straight_*.json")):
        x = load(p.name)
        rows = sorted(r[:2] for r in x["rows"] if r[0] >= 0)
        low, top = min(rows, key=lambda r: r[1]), max(rows, key=lambda r: r[1])
        out.append(f"beside  {x['net']}, four ports turned alike, first half unit {x['J']:g}: highest {top[1] - rows[0][1]:+.5f} at {top[0]:g} degrees, lowest {low[1] - rows[0][1]:+.4f} at {low[0]:g}"
                   + "".join(f", {r[1] - rows[0][1]:+.4f} at {r[0]:g}" for r in x["rows"] if r[0] == -120))
    for p in sorted(OUT.glob("sheet_half_*.json")):
        x = load(p.name)
        out.append(f"beside  {x['net']}, half a unit from the start: {x['rows'][0][1]:.4f}, " + ", ".join(f"{r[1] - x['rows'][0][1]:+.4f} at {r[0]:g}" for r in x["rows"][1:]))
    for r in load("sheet_wrong.json"):
        out.append(f"beside  {r['net']}, all corners right, level {r['level']:.4f}: one seam of the wrong sign costs {few(r['up'])} pairs ({J(r['up'][0])} the least)")
    for j in (.5, 1., 1.5, 2.):
        x = [r for r in load("sheet_ports_4_4_.5_1_1.5_2.json") if r["j"] == j]
        out.append(f"beside  {j:g} units for good, ports free, four starts: " + ", ".join("%.5f" % r["level"] for r in x))
    for r in load("sheet_check.json"):
        out.append(f"check  body with 24 places, a full turn costs {r['T']:g}: level {r['level']:.6f}, home only after two {r['two']:.4f}" if "T" in r else
                   f"check  half a unit on {r['net']}, all by a third: {r['among']:.5f} here, {r['one']:.5f} in co_wind.py")
    print("\n".join(out))
    (OUT / "table_sheet.txt").write_text("\n".join(out) + "\n")


def check():
    p = Plain(3)
    c = p.cos.toarray()
    low = p.square <= 2 * 3 + 1e-9                                   # away from the cut
    print(f"ties by hand: symmetric to {abs(c - c.T).max():.0e}, between {np.linalg.eigvalsh(c)[0]:.3f} and {np.linalg.eigvalsh(c)[-1]:.3f}; the mean of its square at rest {(c @ c)[0, 0]:.6f} (a quarter)")
    way, x = np.array([.36, .48, .8]), .7                            # half the trace of a turn stays what it is if both pointers are turned together
    one, two = p.turn(way, x).toarray(), scipy.linalg.block_diag(*[np.kron(np.eye(round(2 * j) + 1), scipy.linalg.expm(-1j * x * np.tensordot(way, spin(j)[0], 1)).conj()) for j in p.js])
    both = one @ two
    print(f"   turned as a whole: changes by {abs((both @ c - c @ both)[np.ix_(low, low)]).max():.0e}")
    cross = Cross(6)
    body = Places(cross.ways)
    rows = []
    for T in (0., .25, .5):
        E, _, x = cross.lowest(body, [body.turn(k) for k in range(4)], T, 0.)
        full = int(np.argmin([np.linalg.norm(q + np.r_[1., 0, 0, 0]) for q in body.at]))
        other = [int(np.argmin([np.linalg.norm(q + r) for r in body.at])) for q in body.at]
        two_ = float((abs(x - x[:, other]) ** 2).sum()) / 4          # odd under one full turn
        rows.append(dict(T=T, level=E, two=two_))
        print(f"24 places, full turn {T}: level {E:.6f}, home only after two {two_:.4f} (a full turn is place {full})", flush=True)
    from co_wind import One, places                                   # the closed net against co_wind.py, few pairs at once
    for name in ("four-2", "ports4-2", "whole-2"):
        net = NETS[name[:-2]]()
        step, pair, _ = even(net, .75)
        one, way = One(net, -1, np.complex64), places(net)[1]
        one.ready(np.ones(len(net.seams)), step, pair, np.full(net.n, 3.))
        keep, W = one.at.sum(0) <= 4, np.concatenate([np.full((len(net.seams), 2, 1), .5), np.sqrt(.75) * way], -1)

        def act(v):
            x = np.zeros((len(keep), 1 << net.n), np.complex64)
            x[keep] = v.reshape(-1, 1 << net.n)
            return one.times(x, W)[keep].ravel()
        n = int(keep.sum()) << net.n
        E = eigsh(LinearOperator((n, n), act, dtype=np.complex64), k=1, which="SA", v0=np.random.default_rng(1).normal(size=n).astype(np.complex64), tol=1e-5, ncv=20, return_eigenvectors=False)[0]
        rows.append(dict(net=name, one=float(E), among=half((name, [120.]))["rows"][0][1]))
        print(rows[-1], flush=True)
    save("sheet_check.json", rows)


if __name__ == "__main__":
    what, arg = sys.argv[1], sys.argv[2:]
    if what == "once":
        jobs = [(arg[0], float(a), float(b)) for a, b in zip(arg[1::2], arg[2::2])]
        for x in map(once, jobs):
            save(f"sheet_once_{x['net']}_{x['T']:g}_{x['y']:g}.json", x)
            print(x, flush=True)
    elif what == "trade":
        x = trade(float(arg[0]), float(arg[1]))
        save(f"sheet_trade_{x['T']:g}_{x['y']:g}.json", x)
        print(x)
    elif what == "body":
        T, B, units, ends = float(arg[0]), float(arg[1]), float(arg[2]), int(arg[3])
        many(body_at, [(T, B, units, ends, float(d)) for d in arg[4:]], f"sheet_body_{T:g}_{B:g}_{units:g}_{ends}.json")
    elif what == "gear":
        ends, most, by, upto = int(arg[0]), float(arg[1]), float(arg[2]), float(arg[3])
        many(gear_at, [(j / 2, ends, float(d)) for d in np.arange(0, upto + .1, by) for j in range(1, round(2 * most) + 1)], f"sheet_gear_{ends}.json")
    elif what == "ports":
        many(best_ports, [(float(j), int(arg[0]), seed, None) for j in arg[2:] for seed in range(int(arg[1]))], f"sheet_ports_{'_'.join(arg)}.json")
    elif what == "down":
        T, kappa, units, ends, small = float(arg[0]), float(arg[1]), float(arg[2]), int(arg[3]), float(arg[4])
        seeds = range(int(arg[5].split("-")[0]), int(arg[5].split("-")[1]) + 1) if "-" in arg[5] else range(int(arg[5]))                 # 8: starts 0 to 7; 1-3: starts 1 to 3
        many(down, [(T, float(J), kappa, units, ends, small, seed) for J in arg[6:] for seed in seeds], f"sheet_down_{'_'.join(arg)}.json")
    elif what == "corner":
        for name, which, settled in (("four", "old", None), ("ports4", "old", None), ("ports4", "plain", SETTLED), ("ports4", "all", SETTLED)):
            out = corners(name, which, [float(d) for d in arg], settled)
            save(f"sheet_corner_{name}_{which}.json", out)
            print(name, which, [round(x["level"], 4) for x in out], f"left {max(x['left'] for x in out):.0e}", flush=True)
    elif what == "signs":
        many(signs, [(float(d), f) for d in arg for f in itertools.product((1, -1), repeat=5)], "sheet_signs.json")
    elif what == "dear":
        many(dear, [int(x) for x in arg], "sheet_dear.json")
    elif what == "first":
        many(first, [(T, k) for T in (.03, .1, .3) for k in (.002, .01, .03)], "sheet_first.json")
    elif what == "new":
        T, kappa, units, small, seed = float(arg[1]), float(arg[2]), float(arg[3]), float(arg[4]), int(arg[5])
        many(new_corner, [(arg[0], T, float(J), kappa, units, small, seed) for J in arg[6:]], f"sheet_new_{'_'.join(arg)}.json")
    elif what == "straight":
        save(f"sheet_straight_{'_'.join(arg)}.json", straight((arg[0], *map(float, arg[1:5]), list(map(float, arg[5:])))))
    elif what == "half":
        save(f"sheet_half_{arg[0]}.json", half((arg[0], list(map(float, arg[1:])))))
    elif what == "wrong":
        save("sheet_wrong.json", wrong())
    elif what == "line":
        save(f"sheet_line_{'_'.join(arg)}.json", line(arg[0], [int(x) for x in arg[1:]]))
    elif what == "check":
        check()
    elif what == "table":
        table()
