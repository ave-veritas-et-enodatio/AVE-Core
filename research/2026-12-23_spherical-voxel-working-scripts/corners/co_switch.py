"""Four plain switches for each kind at a corner, mounted on any axis: does the vacuum find "never two alike, whichever way is up" by itself? (question 157w, Q2827 to Q2831)

Usage: co_switch.py check [all]                           against co_settle.py with one axis for all, and that turning all axes and all seams together changes nothing;
                                                          all: no state left out, else at most 3 pairs in the first six levels
       co_switch.py dear draws [price]                    five corners all joined, price 24, axes by lot: levels against the formula (Q2827)
       co_switch.py loss foam starts                      least loss for dear ends over all axes, by the formula; foam: kelvin, wp, wp2, or evened or fell with a seed, as evened1 (Q2828)
       co_switch.py best net price pairs first last [step] [way]     the best axes and signs from many starts, first to last - 1; net: whole or kelvin (Q2829, Q2831);
                                                          start -1 is one axis for all, starts 0 to 2 on Kelvin's voxel are axes that are carried along, the others are by lot
       co_switch.py foam-rest net price loose size many part of [file]          pieces one size larger, a sample by lot: what they add to the lead. Without a ring a plain
                                                          crossing is a quarter of a cycle with the positrons' other sign, so two numbers serve four ways
       co_switch.py signs net price pairs rule ...        one axis for all, every set of signs; rule: 0 to 3 for positrons +1 and -1 with a quarter, +1 and -1 plain
       co_switch.py final asks rule first last pairs shake file ...     of the levels in those files (in out/), sorted, first to last - 1 once more: axes sought by the slopes, tried
                                                          anew at most so many times, signs left as they are; rule: all or 0 to 3; pairs 0: no state left out; shake:
                                                          how much by lot the axes are moved first (from one axis for all the slopes are nought), 9 is as good as by lot
       co_switch.py wp price loose part of [others]       Weaire and Phelan's foam, axes of least loss, pieces of up to three seams and the closed walls with five sides (Q2830);
                                                          loose as in co_seat.py: what a missing seam puts on its corner's price
       co_switch.py wp-sum price loose of [others]        the sum of those parts
       co_switch.py foam-best net price loose mirror quarter|plain asks workers [pairs] [start]   net wp or kelvin: the same sum with axes sought anew at this price, each wall
                                                          with the better of its signs; pairs: at most so many in a piece (4); start: a file whose best axes to go on from, or
                                                          lot1, lot2 ... for axes by lot
       co_switch.py closings file rule pairs            Kelvin's voxel: of the best axes and signs in that file, the eight ways to close the voxel with the same walls, and their mean
       co_switch.py nostep start pairs                  Kelvin's voxel without any steps: best axes and signs from this start, a quarter, and the flip rule beside it
       co_switch.py lone rule price ...                 Kelvin's voxel, one axis: what one more electron costs, all signs plus; price all: the least over all sets of signs at price 3
       co_switch.py exact                               the flip rule on Kelvin's voxel, all eight ways to close it, and on the endless foam
Electron up, electron down, positron up, positron down: four switches at a corner, each on or off by itself, no sign when two ends trade places anywhere.
way, others: the other three ways to count that favor an axis, written like ++-: two ends at two corners, two of one charge at one corner, an electron with a
positron at one corner. They were not in the test note; tried afterwards, so that the comparison is fair. With --- the switches are the flip rule, on any axes.
Up is an axis; at each corner the electrons have one and the positrons have one. A seam makes its pair turned half a turn about itself, a step keeps the spin
in space, so both are seen from the axes at their two corners. quarter: a crossing counts a quarter of a cycle forward and back the other way; plain: it doesn't.
+1, -1: positrons step with the electrons' sign or with the other one. pairs: states with more pairs than that are left out in the search, not in the last level.
Unit: a pair. Energies for one corner.
"""
import collections
import functools
import itertools
import multiprocessing
import sys

import numpy as np
import scipy.optimize
import scipy.sparse as sp
import scipy.sparse.linalg

from co_common import load, save
from co_five import free, weaire_phelan
from co_seat import Pieces, cell, ring_of
from co_settle import FLIP, SIGMA, Net, Share, exclude, kelvin, turned, whole

RULES = [(m, q) for q in (True, False) for m in (1, -1)]
PLAIN, ALL_FLIP = (1, 1, 1), (-1, -1, -1)
WAYS = [PLAIN, (1, 1, -1), (-1, 1, 1), (-1, 1, -1)]     # the four that favor an axis


def word(m, quarter, way=PLAIN):
    return ("" if tuple(way) == PLAIN else f"({' '.join('+-'[x < 0] for x in way)}), ") + f"positrons {m:+d}, {'a quarter' if quarter else 'plain'}"


def signs_of(x):
    """A way to count from the command line: ++-, -++, -+-."""
    return tuple(1 if c == "+" else -1 for c in x)


def by_lot(rng, n):
    """Axes by lot, as frames: the first column is up along the axis, the second down."""
    v = rng.normal(size=(n, 3))
    return along(v / np.linalg.norm(v, axis=1)[:, None])


def along(axes):
    """Frames are kept as what an electron up or down in space holds of the two switches: the conjugate of the two states along the axis."""
    w, x = np.linalg.eigh(np.tensordot(axes, SIGMA, 1))
    return x[:, :, ::-1].conj()


def axis(U):
    return np.real(np.einsum("kab,...a,...b->...k", SIGMA, U[..., 0], U[..., 0].conj()))


def strengths(seams, U, V, X1, X2, T, s, step, m, quarter):
    """For each seam the four tables of what a forward move counts."""
    out = np.zeros((len(seams), 4, 2, 2), complex)
    for e, (a, b) in enumerate(seams):
        unit = s[e] * (1j if quarter else 1)
        out[e] = [-step * unit * U[b].T @ T[e] @ U[a].conj(), -m * step * unit * V[b].T @ T[e] @ V[a].conj(),
                  unit * U[a].T @ X1[e] @ V[b], unit * (1 if quarter else -1) * U[b].T @ X2[e] @ V[a]]
    return out


class Switches:
    """All states with as many electrons as positrons (and `more` electrons), at most `pairs` pairs. The moves are listed once, forward and back.
    way: what a trade counts, (two ends at two corners, two of one charge at one corner, an electron with a positron at one corner). Plain switches: (1, 1, 1).
    One for all corners, or a list with one for each (co_both.py)."""

    def __init__(self, n, seams, pairs=None, more=0, way=PLAIN):
        self.n, self.seams, pairs = n, seams, 2 * n if pairs is None else pairs
        ways = [way] * n if np.ndim(way) == 1 else way
        half = np.arange(1 << 2 * n, dtype=np.int64)
        many = np.zeros(len(half), int)
        for k in range(2 * n):
            many += half >> k & 1
        st = np.sort(np.concatenate([(half[many == m + more][:, None] + (half[many == m] << 2 * n)[None]).ravel() for m in range(min(pairs, 2 * n) + 1) if m + more <= 2 * n]))
        self.state = st
        at = lambda c, k, sort: 2 * c + k + 2 * n * sort            # its bit: corner, up or down, electron or positron
        self.many = np.array([sum((st >> at(c, k, s) & 1) for k in (0, 1) for s in (0, 1)) for c in range(n)], float)
        row, col, kind, sign = [], [], [], []
        before = {}                                     # the ends that count a minus with this one and stand before it in the list: lower corners, then electrons up, down, positrons up, down
        for c, k, sort in itertools.product(range(n), (0, 1), (0, 1)):
            low = sum(1 << at(d, i, j) for d in range(c) for i in (0, 1) for j in (0, 1)) if ways[c][0] < 0 else 0
            low |= (1 << at(c, 0, sort) if k and ways[c][1] < 0 else 0) | (sum(1 << at(c, i, 0) for i in (0, 1)) if sort and ways[c][2] < 0 else 0)
            before[at(c, k, sort)] = low
        odd = lambda x: (np.bitwise_count(x) & 1).astype(np.int8)

        def note(q, gone, new):
            ok = np.ones(len(st), bool)
            for k in gone:
                ok &= st >> k & 1 == 1
            for k in new:
                ok &= st >> k & 1 == 0
            who = np.flatnonzero(ok)
            to, minus = st[who], np.zeros(len(who), np.int8)
            for k in gone + new[::-1]:                  # the last one named acts first
                minus ^= odd(to & before[k])
                to = to ^ (1 << k)
            there = np.searchsorted(st, to)
            keep = there < len(st)
            keep[keep] = st[there[keep]] == to[keep]
            who, there, g = who[keep].astype(np.int32), there[keep].astype(np.int32), 1 - 2 * minus[keep]
            row.extend((there, who)), col.extend((who, there)), kind.extend((np.full(len(who), 2 * q, np.int16), np.full(len(who), 2 * q + 1, np.int16))), sign.extend((g, g))
        for e, (a, b) in enumerate(seams):
            for l, k in itertools.product((0, 1), repeat=2):
                j = 16 * e + 2 * l + k
                note(j, (at(a, k, 0),), (at(b, l, 0),)), note(j + 4, (at(a, k, 1),), (at(b, l, 1),))                # steps from a to b
                note(j + 8, (), (at(a, l, 0), at(b, k, 1))), note(j + 12, (), (at(b, l, 0), at(a, k, 1)))           # an electron at a and a positron at b, or the other way round
        row, col, kind, sign = np.concatenate(row), np.concatenate(col), np.concatenate(kind), np.concatenate(sign)
        o = np.argsort(row, kind="stable")
        self.row, self.col, self.kind, self.sign = row[o], col[o], kind[o], sign[o]
        self.start = np.r_[0, np.cumsum(np.bincount(row, minlength=len(st)))]
        self.short = len(st) > 5e5

    def ground(self, amp, price, start=None, close=1e-7):
        a = np.stack([amp.ravel(), amp.ravel().conj()], 1).ravel()
        H = sp.csr_matrix((a.astype(np.complex64 if self.short else complex)[self.kind] * self.sign, self.col, self.start), shape=(len(self.state),) * 2)
        still = np.asarray(price, float) @ self.many
        if len(still) < 300:
            w, x = np.linalg.eigh(H.toarray() + np.diag(still))
            return float(w[0]), x[:, 0]
        H = H + sp.diags(still.astype(np.float32 if self.short else float)).tocsr()
        v = np.random.default_rng(5).normal(size=len(still)) + 0j if start is None else start + 0j
        w, x = scipy.sparse.linalg.eigsh(H, 1, which="SA", v0=v.astype(H.dtype), tol=close if not self.short else 1e-5, ncv=24)
        return float(w[0]), x[:, 0].astype(complex)

    def seen(self, x):
        """How much of each forward move there is in this state: the energy is the sum of these times the strengths, twice the real part."""
        fwd = self.kind % 2 == 0
        r, c, q = self.row[fwd], self.col[fwd], self.kind[fwd] // 2
        z = x[r].conj() * x[c] * self.sign[fwd]
        many = 16 * len(self.seams)
        return (np.bincount(q, z.real, many) + 1j * np.bincount(q, z.imag, many)).reshape(-1, 4, 2, 2)


def tables(way, straight=None):
    X = np.array(turned(way))
    T = np.array([np.eye(2) + 0j] * len(way)) if straight is None else np.array(straight)
    return np.array([t.conj().T @ x for t, x in zip(T, X)]), np.array([t @ x for t, x in zip(T, X)]), T


def pull(G):
    W, _, Z = np.linalg.svd(G)
    return -W.conj() @ Z.conj()


def asked(c, touch, M, U, V, X1, X2, T, s, step, m, quarter):
    """What a state asks of the two frames at corner c: its energy hangs on them as twice the real part of the sum of U[c] * A, and of V[c] * B."""
    A, B, g = np.zeros((2, 2), complex), np.zeros((2, 2), complex), (1 if quarter else -1)
    for e, d, first in touch[c]:
        unit, (Me, Mp, M1, M2) = s[e] * (1j if quarter else 1), M[e]
        if first:
            A += -step * np.conj(unit) * T[e].conj().T @ U[d].conj() @ Me.conj() + unit * X1[e] @ V[d] @ M1.T
            B += -m * step * np.conj(unit) * T[e].conj().T @ V[d].conj() @ Mp.conj() + unit * g * X2[e].T @ U[d] @ M2
        else:
            A += -step * unit * T[e] @ U[d].conj() @ Me.T + unit * g * X2[e] @ V[d] @ M2.T
            B += -m * step * unit * T[e] @ V[d].conj() @ Mp.T + unit * X1[e].T @ U[d] @ M1
    return A, B


def touching(n, seams):
    out = [[] for _ in range(n)]
    for e, (a, b) in enumerate(seams):
        out[a].append((e, b, True)), out[b].append((e, a, False))
    return out


def better(seams, M, U, V, X1, X2, T, s, step, m, quarter, signs=True, rounds=60):
    """Axes and signs that lie lowest for a state that is left as it is. The energy of the new lowest state can only be lower still."""
    U, V, s, touch, last = U.copy(), V.copy(), np.array(s, float), touching(len(U), seams), None
    for _ in range(rounds):
        for c in range(len(U)):
            A, B = asked(c, touch, M, U, V, X1, X2, T, s, step, m, quarter)
            U[c], V[c] = pull(A), pull(B)
        one = [2 * (S * M[e]).sum().real for e, S in enumerate(strengths(seams, U, V, X1, X2, T, np.ones(len(seams)), step, m, quarter))]
        if signs:
            s = np.where(np.array(one) > 0, -1., 1.)
        now = float(np.dot(s, one))
        if last is not None and last - now < 1e-10:
            break
        last = now
    return U, V, s


def slopes(seams, M, U, V, X1, X2, T, s, step, m, quarter):
    """How the energy changes as each axis is moved: one vector for each, at right angles to it. The state is the lowest one, so its own change doesn't count."""
    touch, out = touching(len(U), seams), []
    for c in range(len(U)):
        for F, G in zip((U[c], V[c]), asked(c, touch, M, U, V, X1, X2, T, s, step, m, quarter)):
            turn = np.array([2 * ((.5j * S.conj() @ F) * G).sum().real for S in SIGMA])
            out.append(np.cross(turn, axis(F[None])[0]))
    return np.array(out).reshape(-1, 2, 3).transpose(1, 0, 2)               # electrons, positrons


def downhill(level, U, V, most):
    """Axes that lie lowest, by the slopes. level(U, V) gives the energy and its slopes."""
    def ask(y):
        y = y.reshape(2, -1, 3)
        long = np.linalg.norm(y, axis=2)[:, :, None]
        E, S = level(along(y[0] / long[0]), along(y[1] / long[1]))
        return E, (S / long).ravel()
    r = scipy.optimize.minimize(ask, np.array([axis(U), axis(V)]).ravel(), jac=True, method="L-BFGS-B", options=dict(maxfun=most, maxiter=most, ftol=1e-9, gtol=1e-5))
    y = r.x.reshape(2, -1, 3)
    y /= np.linalg.norm(y, axis=2)[:, :, None]
    return float(r.fun), along(y[0]), along(y[1]), int(r.nfev)


def search(table, way, price, m, quarter, U, V, s, straight=None, step=.75, signs=True, most=12, close=2e-6, asks=60):
    """Axes and signs that lie lowest: some rounds in which both are fitted to the state, then the axes along the slopes, and again until nothing is gained."""
    X1, X2, T = tables(way, straight)
    price, last, now = np.broadcast_to(np.asarray(price, float), (table.n,)), None, {}

    def level(U, V):
        E, now["x"] = table.ground(strengths(table.seams, U, V, X1, X2, T, s, step, m, quarter), price, now.get("x"))
        return E, slopes(table.seams, table.seen(now["x"]), U, V, X1, X2, T, s, step, m, quarter)
    for _ in range(most):
        for _ in range(3 if signs else 0):
            _, now["x"] = table.ground(strengths(table.seams, U, V, X1, X2, T, s, step, m, quarter), price, now.get("x"))
            U, V, s = better(table.seams, table.seen(now["x"]), U, V, X1, X2, T, s, step, m, quarter)
        E, U, V, _ = downhill(level, U, V, asks)
        if last is not None and last - E < close:
            break
        last = E
    return E / table.n, U, V, s


# ---------------------------------------------------------------- dear ends, by the formula

def half_turn(d):
    d = np.asarray(d, float) / np.linalg.norm(d)
    return 2 * np.outer(d, d) - np.eye(3)


def ties(n, seams, way, carry=None):
    """Node c is the electrons' axis at corner c, node n + c the positrons'. A tie: (node, node, how the first axis has to be turned to fit the second)."""
    out = []
    for e, (a, b) in enumerate(seams):
        R = half_turn(way[e])
        for_e, for_p = (R, R) if carry is None else (carry[e] @ R, carry[e] @ R)
        out += [(a, n + b, for_e), (n + a, b, for_p)]
    return out


def loss(n, links, starts, seed=0, rounds=3000):
    """Least mean of the sine squared over all ties, times 4 ties a corner over 4: in 1/x^3 for a corner."""
    i, j, R = np.array([x[0] for x in links]), np.array([x[1] for x in links]), np.array([x[2] for x in links])
    rng, best = np.random.default_rng([157, 23, seed]), (9., None, None)
    by = [[] for _ in range(2 * n)]
    for k, (a, b) in enumerate(zip(i, j)):
        by[a].append((b, R[k].T)), by[b].append((a, R[k]))
    by = [([x for x, _ in v], np.array([y for _, y in v])) for v in by]
    all_ = []
    for _ in range(starts):
        v = rng.normal(size=(2 * n, 3))
        v /= np.linalg.norm(v, axis=1)[:, None]
        last = 9.
        for _ in range(rounds):
            for c in rng.permutation(2 * n):
                w = np.einsum("kab,kb->ka", by[c][1], v[by[c][0]])
                v[c] = np.linalg.eigh(w.T @ w)[1][:, -1]
            now = float((1 - np.einsum("ka,kab,kb->k", v[j], R, v[i]) ** 2).sum() / n / 4)
            if last - now < 1e-9:
                break
            last = now
        all_.append(now)
        if now < best[0]:
            best = (now, v[:n].copy(), v[n:].copy())
    return best, all_


def bound(n, links):
    """No choice of axes can lose less than this: the axes as five numbers each, their length held on the mean only."""
    B = np.array([[[1, 0, 0], [0, -1, 0], [0, 0, 0]], [[-1, 0, 0], [0, -1, 0], [0, 0, 2]], [[0, 1, 0], [1, 0, 0], [0, 0, 0]], [[0, 0, 1], [0, 0, 0], [1, 0, 0]], [[0, 0, 0], [0, 0, 1], [0, 1, 0]]], float)
    B /= np.linalg.norm(B, axis=(1, 2))[:, None, None]
    K = np.zeros((10 * n, 10 * n))
    for a, b, R in links:
        D = np.einsum("pab,ac,qcd,bd->pq", B, R, B, R)
        K[5 * b:5 * b + 5, 5 * a:5 * a + 5] += D
        K[5 * a:5 * a + 5, 5 * b:5 * b + 5] += D.T
    return 2 / 3 * (1 - np.linalg.eigvalsh(K)[-1] / 4)


def foam(name):
    if name in ("kelvin", "wp", "wp2"):                 # wp2: two cubes each way, so that axes need not repeat with the cube
        P, seams = cell(name[:2] if name != "kelvin" else name)
        L = 1 if name == "wp" else 2
        go = lambda i, c: int(i + len(P) * np.dot([x % L for x in c], (L * L, L, 1)))
        many = [(go(i, c), go(j, np.add(c, d)), v) for c in itertools.product(range(L), repeat=3) for i, j, d, v in seams]
        return len(P) * L ** 3, [(a, b) for a, b, _ in many], [v for _, _, v in many]
    from co_uneven import foam as uneven
    net, _, _ = uneven(name.rstrip("0123456789"), 96, int(name.lstrip("evndflsa")), "area")
    return net.n, net.seams, net.way


# ---------------------------------------------------------------- nets that are closed, and the foam with five-sided walls

def closed(name):
    net = kelvin() if name == "kelvin" else whole()
    if name == "kelvin":
        return net, None
    half = np.arccos(-.25) / 2
    return net, [np.cos(half) * np.eye(2) + 1j * np.sin(half) * np.tensordot(np.array(v) / np.linalg.norm(v), SIGMA, 1) for v in net.way]


def flip_rule(net, straight, price):
    """Level of the flip rule for its best set of signs, positrons with the electrons' sign."""
    T = [np.eye(2)] * len(net.seams) if straight is None else straight
    sets = [np.array(s) for s in net.choices()]
    got = [free(net.n, [(a, b, v, U, g) for (a, b), v, U, g in zip(net.seams, net.way, T, s)], .75, price) for s in sets]
    return min(got), sets[int(np.argmin(got))], got, sets


def carried_axes(net, start):
    """Kelvin's voxel: this axis at the first corner, carried on by half turns about the seams, as far as it goes."""
    n, at = net.n, {0: np.array(start, float)}
    todo = [0]
    while todo:
        c = todo.pop(0)
        for (a, b), d in zip(net.seams, net.way):
            for x, y in ((a, n + b), (n + b, a), (n + a, b), (b, n + a)):
                if x == c and y not in at:
                    at[y] = half_turn(d) @ at[x]
                    todo.append(y)
    return along(np.array([at.get(k, start) for k in range(n)])), along(np.array([at.get(n + k, start) for k in range(n)]))


# ---------------------------------------------------------------- the foam with five-sided walls, as a sum over pieces

def foam_pieces(name="wp"):
    """All connected pieces of up to three seams, the walls with five sides (Kelvin's foam: with four), and those walls less one seam."""
    pieces, walls = Pieces(name, 3), []
    if name == "kelvin":                                    # a row of three whose ends are neighbors closes to a wall with four sides
        for x in pieces.known:
            many = collections.Counter(c for s in x for c in s)
            loose = [c for c, k in many.items() if k == 1]
            if len(x) == 3 and len(loose) == 2:
                (i, p), (j, q) = sorted(loose)
                if (j, tuple(int(b - a) for a, b in zip(p, q))) in pieces.touch[i]:
                    walls.append(Pieces.home(x + (((i, p), (j, q)),)))
        return pieces, sorted(pieces.known, key=len), [], sorted(set(walls))
    _, seams, faces = weaire_phelan()
    for w in faces:
        if len(w) == 5:                                 # the wall as a piece: go round it from its first corner
            at, x = np.zeros(3, int), []
            for e, d in w:
                i, j, over, _ = seams[e]
                a, b = ((i, at), (j, at + over)) if d > 0 else ((j, at), (i, at - over))
                x.append(tuple(sorted(((a[0], tuple(int(y) for y in a[1])), (b[0], tuple(int(y) for y in b[1]))))))
                at = b[1]
            assert not at.any()
            walls.append(Pieces.home(x))
    rows_of_four = sorted({Pieces.home(q) for x in walls for q in itertools.combinations(x, 4)})      # taken off the wall, but not counted by themselves
    return pieces, sorted(pieces.known, key=len), rows_of_four, walls


def least_loss():
    axes = min((r for f in ("switch_loss_wp_12.json", "switch_loss_wp_60.json") for r in load(f)), key=lambda r: r["least"])
    return [along(np.array(axes[k])) for k in ("electrons", "positrons")]


@functools.lru_cache(256)
def table_of(n, seams, way=PLAIN, pairs=4):
    """Pieces that are joined alike share one table."""
    return Switches(n, list(seams), pairs, way=way)


class Piece:
    def __init__(self, pieces, x, price, loose):
        at = sorted({c for y in x for c in y})
        X, now = pieces.drawn(x)
        self.name, self.net, self.own, self.ring = x, Net(len(at), now, [X[b] - X[a] for a, b in now]), [i for i, _ in at], ring_of(len(at), now)
        self.price = price + loose * (4 - np.bincount(np.ravel(now), minlength=len(at)))
        self.signs = [np.ones(len(now))] + ([np.r_[-1, np.ones(len(now) - 1)]] if self.ring else [])


def weights(trees, rows_of_four, walls):
    """The sum over what each piece adds beyond the pieces inside it, written as a sum over levels: how often each piece's level counts."""
    w = {x: 1. for x in trees} | {x: 0. for x in rows_of_four} | {x: 1. for x in walls}
    for x in walls + rows_of_four + trees[::-1]:
        for m in range(1, len(x)):
            for y in {q: Pieces.home(q) for q in itertools.combinations(x, m)}.values():
                if y in w:
                    w[y] -= w[x]
    return w


def pieces_seen(job):
    """What some of the pieces give for these axes: the sum of their levels, and how much of each move on each seam of the cell there is in them."""
    k, of, U, V, m, quarter = job
    total, out, lower = 0., np.zeros((len(FOAM["seams"]), 4, 2, 2), complex), 0
    for x, w in FOAM["todo"][k::of]:
        q = Piece(FOAM["pieces"], x, FOAM["price"], FOAM["loose"])
        table, best = table_of(q.net.n, tuple(q.net.seams), PLAIN, FOAM["pairs"]), None
        for i, g in enumerate(q.signs):                 # a wall takes the better of its two signs, whether or not all walls can have theirs at once
            E, v = table.ground(strengths(table.seams, U[q.own], V[q.own], *tables(q.net.way), g, .75, m, quarter), q.price, FOAM["last"].get((x, i)))
            FOAM["last"][x, i] = v
            if best is None or E < best[0]:
                best = (E, v, g)
        total += w * best[0]
        for (a, b), M, g in zip(x, table.seen(best[1]), best[2]):
            out[FOAM["which"][a[0], b[0], tuple(int(r - t) for r, t in zip(b[1], a[1]))]] += w * g * M
    return total, out


FOAM = {}


def best_axes_of_the_foam(name, price, loose, m, quarter, asks, workers, pairs=4, start=None):
    """Axes sought anew at this price, for the endless foam. The start is the axes of least loss, or the best ones in a file."""
    pieces, trees, rows_of_four, walls = foam_pieces(name)
    P, seams = cell(name)
    n = len(P)
    both = [(i, j, tuple(d), v) for i, j, d, v in seams] + [(j, i, tuple(-y for y in d), -np.array(v)) for i, j, d, v in seams]      # each seam seen from both sides
    w = weights(trees, rows_of_four, walls)
    FOAM.update(pieces=pieces, todo=[(x, w[x]) for x in trees + rows_of_four + walls if w[x]], price=price, loose=loose, pairs=pairs, last={}, seams=both, which={(i, j, d): e for e, (i, j, d, _) in enumerate(both)})
    flip = sum(k * min(exclude(q.net, g, np.full(len(x), .75), np.ones(len(x)), q.price, 1)[0] for g in q.signs) * q.net.n for x, k in FOAM["todo"] for q in [Piece(pieces, x, price, loose)]) / n
    if start is None and name == "wp":
        U, V = least_loss()
    elif start is None:
        (least, *axes), _ = loss(n, ties(n, [(i, j) for i, j, _, _ in seams], [v for *_, v in seams]), 6)
        print(f"{name}: {n} corners, {len(trees)} open pieces, {len(walls)} walls; axes that lose {least:.6f} in 1/x^3 a corner", flush=True)
        U, V = map(along, axes)
    elif start.startswith("lot"):
        rng = np.random.default_rng([157, 30, int(start[3:])])
        U, V = by_lot(rng, n), by_lot(rng, n)
    else:
        U, V = [along(np.array(min(load(start), key=lambda r: r["level"])[k])) for k in ("electrons", "positrons")]
    rows, ways, some = [], tables([v for *_, v in both]), [(i, j) for i, j, _, _ in both]

    def level(U, V):
        got = [x.get() for x in [pool.apply_async(pieces_seen, ((i, workers, U, V, m, quarter),)) for i, pool in enumerate(pools)]]
        E = sum(x for x, _ in got) / n
        rows.append(dict(net=name, ask=len(rows), price=price, loose=loose, mirror=m, quarter=quarter, level=E, flip=flip, over=E - flip, electrons=axis(U), positrons=axis(V)))
        print(f"  {name}, price {price:g}, loose {loose:g}, {word(m, quarter)}, axes {len(rows)}: {E:.5f}, over the flip rule {E - flip:+.5f}", flush=True)
        save(f"switch_{'_'.join(sys.argv[1:])}.json", rows)
        return n * E, slopes(some, sum(x for _, x in got), U, V, *ways, np.ones(len(both)), .75, m, quarter)
    pools = [multiprocessing.get_context("fork").Pool(1) for _ in range(workers)]              # each keeps its pieces, and starts from their last states
    downhill(level, U, V, asks)
    for pool in pools:
        pool.terminate()
    return rows


def rest_of_the_foam(name, price, loose, size, many, part, of, start=None):
    """Pieces one size larger than the sum above goes: what they add for a corner, plain switches less flip rule, from a sample drawn by lot."""
    pieces, axes = Pieces(name, size), least_loss() if start is None else [along(np.array(min(load(start), key=lambda r: r["level"])[k])) for k in ("electrons", "positrons")]
    all_, memo, rows = sorted(x for x in pieces.known if len(x) == size), {}, []
    draw = np.random.default_rng([157, 31, size]).permutation(len(all_))[:many][part::of]

    def adds(x):
        if x not in memo:
            q = Piece(pieces, x, price, loose)
            if q.ring:                                      # walls are counted by themselves
                return None
            table, U, V = table_of(q.net.n, tuple(q.net.seams)), axes[0][q.own], axes[1][q.own]
            E = [table.ground(strengths(table.seams, U, V, *tables(q.net.way), q.signs[0], .75, m, True), q.price)[0] for m in (1, -1)] + [exclude(q.net, q.signs[0], np.full(len(x), .75), np.ones(len(x)), q.price, 1)[0] * q.net.n]
            memo[x] = np.array(E) - sum(adds(y) for k in range(1, len(x)) for y in {Pieces.home(z): 0 for z in itertools.combinations(x, k)} if y in pieces.known)
        return memo[x]
    for k in draw:
        got = adds(all_[k])
        if got is not None:
            rows.append(got.tolist())
    share = len(all_) / len(pieces.P)
    mean, off = np.mean(rows, 0) * share, np.std([(a - c, b - c) for a, b, c in rows], 0) / np.sqrt(len(rows)) * share
    print(f"{name}, price {price:g}, loose {loose:g}: {share:.1f} pieces of {size} seams for a corner, {len(rows)} of them worked: the flip rule {mean[2]:.5f}, plain switches with a quarter, positrons +1 {mean[0]:.5f}, -1 {mean[1]:.5f}; "
          f"they add to the flip rule's lead {mean[0] - mean[2]:+.5f} +- {off[0]:.5f} and {mean[1] - mean[2]:+.5f} +- {off[1]:.5f}", flush=True)
    return dict(share=share, adds=rows)


def closings(net, s):
    """The sets of signs that differ from this one only in how the voxel is closed on itself."""
    walls = net.wall_signs(np.asarray(s), 1)
    return [np.array(x) for x in net.choices() if net.wall_signs(x, 1) == walls]


def flip_rule_endless(s, waves, price=3., step=.75):
    """The flip rule on Kelvin's endless foam: the voxel's level for every wave number of a grid, taken along the seams."""
    net, n = kelvin(), 6
    grid = np.array(list(itertools.product((np.arange(waves) + .5) / waves * 2 * np.pi, repeat=3))) @ np.linalg.inv(np.array([(2, 2, 2), (4, 0, 0), (0, 4, 0)], float)).T
    E = []
    for k in grid:
        h = np.diag(np.r_[np.full(2 * n, price), np.full(2 * n, -price)]).astype(complex)
        for (a, b), v, X, g in zip(net.seams, net.way, net.turn, s):
            A, B, C, D = (slice(2 * x, 2 * x + 2) for x in (a, b, n + a, n + b))
            for i, j, m in ((B, A, -step * np.eye(2)), (D, C, step * np.eye(2)), (D, A, X.conj().T), (B, C, -X)):
                m = m * g * np.exp(1j * np.dot(k, v))
                h[i, j] += m
                h[j, i] += m.conj().T
        w = np.linalg.eigvalsh(h)
        E.append((w[w < 0].sum() + 2 * n * price) / n)
    return float(np.mean(E))


if __name__ == "__main__":
    what, arg, rows = sys.argv[1], sys.argv[2:], []
    if what == "check":
        rng = np.random.default_rng(157)
        net = whole()
        old, table, step, pair = Share(net), Switches(5, net.seams, *([] if arg else [3])), np.full(10, .75), np.ones(10)      # check all: no state left out
        one = np.array([np.eye(2) + 0j] * 5)
        for m in (1, -1):
            s = rng.choice([1, -1], 10)
            X1, X2, T = tables(net.way)
            a, b = old.energy(s, step, pair, np.full(5, 3.), m), table.ground(strengths(table.seams, one, one, X1, X2, T, s, .75, m, True), np.full(5, 3.))[0] / 5
            print(f"five corners, one axis for all, positrons {m:+d}: {b:.8f}{'' if arg else ' with at most 3 pairs'}, co_settle.py has {a:.8f}", flush=True)
            Q = np.linalg.qr(rng.normal(size=(3, 3)))[0]
            Q *= np.linalg.det(Q)
            U, V = by_lot(rng, 5), by_lot(rng, 5)
            for quarter in (True, False):
                E = [table.ground(strengths(table.seams, along(axis(U) @ q.T), along(axis(V) @ q.T), *tables([q @ np.array(w) for w in net.way]), s, .75, m, quarter), np.full(5, 3.))[0] / 5 for q in (np.eye(3), Q)]
                print(f"  axes by lot, {word(m, quarter)}: {E[0]:.8f}, all turned together {E[1]:.8f}", flush=True)
        full, p = Switches(5, net.seams, way=ALL_FLIP), 3 + rng.normal(size=5) / 4
        for m in (1, -1):
            s = rng.choice([1., -1.], 10)
            E = full.ground(strengths(net.seams, by_lot(rng, 5), by_lot(rng, 5), *tables(net.way), s, .75, m, False), p)[0] / 5
            print(f"all flip, axes by lot, positrons {m:+d}: {E:.8f}; free ends that exclude: {exclude(net, s, step, pair, p, m)[0]:.8f}", flush=True)
        x = np.random.default_rng(3).normal(size=len(table.state)) + 0j
        x /= np.linalg.norm(x)
        amp = strengths(table.seams, U, V, X1, X2, T, s, .75, -1, True)
        a = np.stack([amp.ravel(), amp.ravel().conj()], 1).ravel()
        H = sp.csr_matrix((a[table.kind] * table.sign, table.col, table.start), shape=(len(x),) * 2)
        print(f"energy of a state by its matrix {np.vdot(x, H @ x).real:.8f}, by its moves {2 * (amp * table.seen(x)).sum().real:.8f}", flush=True)
    elif what == "dear":
        net, straight = closed("whole")
        table, price, s = Switches(5, net.seams, 3), float((arg + [24])[1]), np.ones(10)
        carry = [np.real(np.einsum("iab,bc,jcd,ad->ij", SIGMA, U, SIGMA, U.conj()) / 2) for U in straight]          # the turn that goes with what a spin goes through
        links = ties(5, net.seams, net.way, carry)
        for m, quarter in RULES:
            E, L = [], []
            for k in range(int(arg[0])):
                rng = np.random.default_rng([157, 27, k])
                U, V = by_lot(rng, 5), by_lot(rng, 5)
                E.append(table.ground(strengths(table.seams, U, V, *tables(net.way, straight), s, .75, m, quarter), np.full(5, price), close=1e-13)[0] / 5)
                n = np.concatenate([axis(U), axis(V)])
                L.append(sum(1 - (n[j] @ R @ n[i]) ** 2 for i, j, R in links) / 5 / 4 / price ** 3)
            fit = np.polyfit(L, E, 1)
            off = np.std(np.array(E) - fit[1] - np.array(L)) / np.std(L)
            rows.append(dict(rule=word(m, quarter), levels=E, formula=L, slope=float(fit[0]), off=float(off)))
            print(f"{word(m, quarter)}: slope of the levels over the formula {fit[0]:.4f}, left over {off:.3f} of the spread", flush=True)
    elif what == "loss":
        n, seams, way = foam(arg[0])
        links = ties(n, seams, way)
        (least, up_e, up_p), all_ = loss(n, links, int(arg[1]))
        same = min(float(np.mean([1 - (v @ R @ v) ** 2 for _, _, R in links])) for v in np.random.default_rng(1).normal(size=(3000, 3)) for v in [v / np.linalg.norm(v)])
        rows.append(dict(foam=arg[0], corners=n, least=least, starts=all_, bound=bound(n, links), one_axis=same, electrons=up_e, positrons=up_p))
        print(f"{arg[0]}: {n} corners; least loss {least:.6f} in 1/x^3 a corner, from {len(all_)} starts {np.round(np.sort(all_)[:6], 5).tolist()}; no axes can lose less than {rows[-1]['bound']:.4f}; one axis for all {same:.4f}", flush=True)
    elif what == "best":
        name, price, pairs, first, last = arg[0], float(arg[1]), int(arg[2]), int(arg[3]), int(arg[4])
        net, straight = closed(name)
        flip, _, _, _ = flip_rule(net, straight, price)
        step, way = float(arg[5]) if len(arg) > 5 else .75, signs_of(arg[6]) if len(arg) > 6 else PLAIN
        table = Switches(net.n, net.seams, pairs, way=way)
        print(f"{name}, price {price:g}: the flip rule {flip:.5f}; {len(table.state)} states", flush=True)
        for (m, quarter), k in itertools.product(RULES, range(first, last)):
            rng = np.random.default_rng([157, 29, k % 1000])
            s = rng.choice([1., -1.], len(net.seams))
            if k < 0:                                      # one axis for all, as in co_settle.py
                U = V = np.array([np.eye(2) + 0j] * net.n)
            elif name == "kelvin" and k < 3:                # the three axes of the cube, carried from the first corner
                U, V = carried_axes(net, np.eye(3)[k])
            else:
                U, V = by_lot(rng, net.n), by_lot(rng, net.n)
            E, U, V, s = search(table, net.way, price, m, quarter, U, V, s, straight, step)
            rows.append(dict(net=name, price=price, step=step, way=way, mirror=m, quarter=quarter, start=k, level=E, over=E - flip, signs=s, electrons=axis(U), positrons=axis(V), flip=flip))
            print(f"  {word(m, quarter, way)}, start {k}: {E:.5f}, over the flip rule {E - flip:+.5f}", flush=True)
            save(f"switch_{'_'.join(sys.argv[1:])}.json", rows)
    elif what in ("wp", "wp-sum"):
        price, loose, (part, of), others = float(arg[0]), float(arg[1]), (int(arg[2]), int(arg[3])) if what == "wp" else (0, int(arg[2])), arg[-1] == "others"
        pieces, trees, rows_of_four, walls = foam_pieces()
        todo = trees + rows_of_four + walls
        if what == "wp":
            up = least_loss()
            for x in todo[part::of]:
                q = Piece(pieces, x, price, loose)
                net, now, own, ring, p, signs, got = q.net, q.net.seams, q.own, q.ring, q.price, q.signs, {}
                for way in (WAYS[1:] if others else WAYS[:1]):
                    table = table_of(net.n, tuple(now), way)
                    for m, quarter in RULES[:4 if ring else 2]:
                        levels = [table.ground(strengths(table.seams, up[0][own], up[1][own], *tables(net.way), g, .75, m, quarter), p)[0] for g in signs[:1 if quarter else 2]]
                        for k in (0, 1):                # with the quarter an odd wall's two signs are each other's mirror image in time
                            got[f"{word(m, quarter, way)}, {'+-'[k]}"] = levels[0 if quarter or not ring else k]
                    if not ring:                        # without a ring a plain crossing is a quarter of a cycle with the positrons' other sign
                        got.update({f"{word(m, False, way)}, {g}": got[f"{word(-m, True, way)}, {g}"] for m in (1, -1) for g in "+-"})
                for k, g in enumerate(signs if ring else signs * 2):       # what a round counts
                    got[f"the flip rule, {'+-'[k]}"] = float(exclude(net, g, np.full(len(now), .75), np.ones(len(now)), p, 1)[0] * net.n)
                rows.append(dict(piece=x, ring=len(ring), energy=got))
            print(f"part {part} of {of}: {len(rows)} pieces", flush=True)
        else:
            got = {tuple(tuple((i, tuple(d)) for i, d in s) for s in r["piece"]): (r["ring"], r["energy"]) for k in range(of) for r in load(f"switch_wp_{arg[0]}_{arg[1]}_{k}_{of}{'_others' * others}.json")}
            adds, names = {}, list(got[todo[0]][1])
            for x in todo:
                adds[x] = dict(got[x][1])
                for m in range(1, len(x)):
                    for y in {q: Pieces.home(q) for q in itertools.combinations(x, m)}.values():
                        if y in adds:                   # connected ones only are in the list
                            for k in names:
                                adds[x][k] -= adds[y][k]
            by = {k: [sum(v[k] for x, v in adds.items() if len(x) == size) / 46 for size in (1, 2, 3, 5)] for k in names}
            rows = [dict(price=price, loose=loose, rule=k[:-3], sign=k[-1], by_size=v, level=sum(v)) for k, v in by.items()]
            best = {r["rule"]: r for r in sorted(rows, key=lambda r: -r["level"])}
            for k, r in best.items():
                print(f"price {price:g}, loose {loose:g}, {k}: {r['level']:.5f} (1, 2, 3 seams and the walls {np.round(r['by_size'], 5).tolist()}), over the flip rule {r['level'] - best['the flip rule']['level']:+.5f}", flush=True)
    elif what == "foam-best":
        rows = best_axes_of_the_foam(arg[0], float(arg[1]), float(arg[2]), int(arg[3]), arg[4] == "quarter", int(arg[5]), int(arg[6]), *map(int, arg[7:8]), *arg[8:9])
    elif what == "foam-rest":
        rows = rest_of_the_foam(arg[0], float(arg[1]), float(arg[2]), *map(int, arg[3:7]), *arg[7:8])
    elif what == "signs":
        name, price, pairs = arg[0], float(arg[1]), int(arg[2])
        net, straight = closed(name)
        flip, table = flip_rule(net, straight, price)[0], Switches(net.n, net.seams, pairs)
        one, X = np.array([np.eye(2) + 0j] * net.n), tables(net.way, straight)
        for k in map(int, arg[3:]):
            m, quarter = RULES[k]
            for s in net.choices():
                E = table.ground(strengths(net.seams, one, one, *X, s, .75, m, quarter), np.full(net.n, price))[0] / net.n
                rows.append(dict(net=name, price=price, step=.75, way=PLAIN, mirror=m, quarter=quarter, start="one axis", level=E, over=E - flip, signs=s, electrons=axis(one), positrons=axis(one), flip=flip))
            best = sorted(r["level"] for r in rows if (r["mirror"], r["quarter"]) == (m, quarter))
            print(f"{name}, price {price:g}, {word(m, quarter)}, one axis, {len(best)} sets of signs: {np.round(best[:8], 5).tolist()}", flush=True)
    elif what == "final":
        old, shake = [r for f in arg[6:] for r in load(f)], float(arg[5])
        net, straight = closed(old[0]["net"])
        way, pairs = tuple(old[0].get("way", PLAIN)), int(arg[4])
        table = Switches(net.n, net.seams, pairs or None, way=way)
        for m, quarter in RULES if arg[1] == "all" else [RULES[int(arg[1])]]:
            for r in sorted((r for r in old if (r["mirror"], r["quarter"]) == (m, quarter)), key=lambda r: r["level"])[int(arg[2]):int(arg[3])]:
                y = np.array([r["electrons"], r["positrons"]]) + shake * np.random.default_rng([157, 32, len(rows)]).normal(size=(2, net.n, 3))
                E, U, V, s = search(table, net.way, r["price"], m, quarter, *(along(x / np.linalg.norm(x, axis=1)[:, None]) for x in y), np.array(r["signs"]), straight, r["step"], signs=False, most=1, asks=int(arg[0]))
                rows.append(dict(r, level=E, over=E - r["flip"], signs=s, electrons=axis(U), positrons=axis(V), searched=r["level"], pairs=pairs))
                print(f"{r['net']}, price {r['price']:g}, step {r['step']:g}, {word(m, quarter, way)}: {E:.5f} with {'all states' if not pairs else f'at most {pairs} pairs'} ({r['level']:.5f} before), over the flip rule {E - r['flip']:+.5f}", flush=True)
    elif what == "closings":
        m, quarter = RULES[int(arg[1])]
        r, (net, _), one = min((r for r in load(arg[0]) if (r["mirror"], r["quarter"]) == (m, quarter)), key=lambda r: r["level"]), closed("kelvin"), {}
        U, V, small = along(np.array(r["electrons"])), along(np.array(r["positrons"])), Switches(6, net.seams, 3)
        amp = [strengths(net.seams, U, V, *tables(net.way), s, r["step"], m, quarter) for s in closings(net, r["signs"])]
        E = [small.ground(a, np.full(6, r["price"]), close=1e-6)[0] / 6 for a in amp]
        if arg[2] != "3":                                   # ways to close it that lie alike are worked once
            table = Switches(6, net.seams, int(arg[2]) or None)
            for a, e in zip(amp, np.round(E, 4)):
                if e not in one:
                    one[e] = table.ground(a, np.full(6, r["price"]))[0] / 6
            E = [one[e] for e in np.round(E, 4)]
        rows.append(dict(mirror=m, quarter=quarter, pairs=int(arg[2]), levels=sorted(E), mean=float(np.mean(E))))
        print(f"kelvin, {word(m, quarter)}, {'all states' if arg[2] == '0' else 'at most ' + arg[2] + ' pairs'}: the eight ways to close it {np.round(sorted(E), 5).tolist()}, mean {np.mean(E):.5f}", flush=True)
    elif what == "nostep":
        (net, _), k, flip = closed("kelvin"), int(arg[0]), {}
        for s in net.choices():
            flip.setdefault(net.wall_signs(s, 1), []).append(free(6, [(a, b, v, np.eye(2), g) for (a, b), v, g in zip(net.seams, net.way, s)], 0., 3.))
        best = sorted(min(flip.values(), key=np.mean))
        U, V = carried_axes(net, np.eye(3)[k]) if k < 3 else [by_lot(np.random.default_rng([157, 46, k, i]), 6) for i in (0, 1)]
        E, U, V, s = search(Switches(6, net.seams, 3), net.way, 3., 1, True, U, V, np.random.default_rng([157, 46, k]).choice([1., -1.], 12), None, 0., most=3, asks=20)
        got = E if arg[1] == "3" else Switches(6, net.seams, int(arg[1]) or None).ground(strengths(net.seams, U, V, *tables(net.way), s, 0., 1, True), np.full(6, 3.))[0] / 6
        rows.append(dict(start=k, pairs=int(arg[1]), level=got, with_three_pairs=E, flip=best, signs=s, electrons=axis(U), positrons=axis(V)))
        print(f"kelvin, no steps: plain switches {got:.5f} ({E:.5f} with at most 3 pairs), the flip rule {best[0]:.5f}, mean over the ways to close it {np.mean(best):.5f}", flush=True)
    elif what == "lone":
        net, one, (m, quarter) = kelvin(), np.array([np.eye(2) + 0j] * 6), RULES[int(arg[0])]
        T, X = [Switches(6, net.seams, 3, more=k) for k in (0, 1)], tables(net.way)
        for x, signs in [(3., s) for s in net.choices()] if arg[1] == "all" else [(float(x), np.ones(12)) for x in arg[1:]]:
            E = [t.ground(strengths(net.seams, one, one, *X, signs, .75, m, quarter), np.full(6, x), close=1e-5 if arg[1] == "all" else 1e-10)[0] for t in T]
            rows.append(dict(mirror=m, quarter=quarter, price=x, signs=signs, vacuum=E[0] / 6, electron=E[1] - E[0]))
            if arg[1] != "all":
                print(f"kelvin, {word(m, quarter)}, price {x:g}: one more electron costs {E[1] - E[0]:.5f}; beyond the price less four steps, times the price: {(E[1] - E[0] - x + 3) * x:.4f}", flush=True)
        if arg[1] == "all":
            r = min(rows, key=lambda r: r["electron"])
            print(f"kelvin, {word(m, quarter)}, price 3, {len(rows)} sets of signs: one more electron costs at least {r['electron']:.4f}", flush=True)
    elif what == "exact":
        net, by = kelvin(), {}
        for s in net.choices():
            by.setdefault(net.wall_signs(s, 1), []).append((float(exclude(net, s, np.full(12, .75), np.ones(12), np.full(6, 3.))[0]), s))
        best = min(by.values(), key=lambda v: np.mean([e for e, _ in v]))
        rows = [dict(closed=sorted(e for e, _ in best), mean=float(np.mean([e for e, _ in best])), endless={m: flip_rule_endless(best[0][1], m) for m in (4, 6, 8)})]
        print(f"the flip rule on Kelvin's voxel, price 3: eight ways to close it {np.round(rows[0]['closed'], 5).tolist()}, mean {rows[0]['mean']:.5f}; endless foam {rows[0]['endless']}", flush=True)
    save(f"switch_{'_'.join(sys.argv[1:])}.json", rows)
