"""Can a new corner come in without leaving a trace, and does it need a ground? (question 157j, Q2447 on)

A corner is a plain body that hangs on its four seams and remembers one full turn, see co_twist.py. There the far ends of its strings are held by the voxels, which do not
turn: the corner has a ground. Here it has none. Each string runs on to the next corner, so a seam is an axle between the two bodies at its ends, and only what the one is
turned against the other costs: nought if they sit alike, T for one full turn, in between by the cosine of half the angle (cos) or by the angle squared (square).
A full turn of one corner then counts against each of its neighbors, and the sorts of two neighbors can only change together: the number of corners that are home only after
two full turns stays even, or stays odd, for good. If all but one are, that one is left over.

Usage: co_ground.py none net                       nothing for a full turn: the lowest level with an even and with an odd number of corners of the second sort, against co_twist.py
       co_ground.py lot net T                      a state drawn by lot: how much of it the strings move between the even and the odd (Q2447)
       co_ground.py cost law net T ...             the vacuum with an even and with an odd number: levels, sorts, rings (Q2448, Q2450)
       co_ground.py trade law net T ...            the same with two electrons more, and what two that trade places count beside one alone (Q2449, Q2451)
       co_ground.py grow held law net T            the last corner comes in little by little: the crossings over its seams grow from nothing to full strength.
                                                   held by voxels: the lowest level and the next one all the way (Q2452); by each other: the lowest even and odd one (Q2453)
       co_ground.py weak law net T ground         the same way in with strings from corner to corner and a weak tie to the voxels as well (added after the lines)
       co_ground.py plain net T                    against sums that know nothing of sorts: each corner as the 2 by 2 matrix it is, turned by the clicks one by one
Unit: a pair, three quarters of hbar c over a seam. Step 0.75, price 3, one kind of particle and its opposite, two spins. Put in as in co_twist.py.
"""
import ctypes
import sys

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh

from co_angle import NETS
from co_common import save
from co_settle import even
from co_twist import THIRD, Wound, kernel, turn

# Two corners change their sorts together, one table of columns and one strength in each row for every seam.
STRINGS = """
void strings(int rows, int cols, int seams, const int *to, const double *half, const double *psi, double *out) {
    for (int r = 0; r < rows; r++) {
        const double *x = psi + 2L * cols * r;
        double *o = out + 2L * cols * r;
        for (int e = 0; e < seams; e++) {
            const double h = half[(long) rows * e + r];
            const int *t = to + (long) cols * e;
            if (h != 0) for (int q = 0; q < cols; q++) { o[2 * q] -= h * x[2 * t[q]]; o[2 * q + 1] -= h * x[2 * t[q] + 1]; }
        }
    }
}
"""


def cost(law, c):
    """0 for a string that is not wound, 1 for one wound by a full turn; c: the cosine of half its angle."""
    return (1 - c) / 2 if law == "cos" else (np.arccos(np.clip(c, -1, 1)) / np.pi) ** 2


class Axles(Wound):
    """The states of co_twist.py with strings from corner to corner. right: None for all, 0 or 1 for an even or an odd number of corners of the second sort."""

    def __init__(self, net, step, pair, price, more=0, right=None):
        super().__init__(net, step, pair, price, more)
        self.sorts = np.array([q for q in range(1 << self.n) if right is None or bin(q).count("1") % 2 == right])
        self.shape, self.sign = (len(self.states), len(self.sorts)), np.ascontiguousarray(self.sign[:, self.sorts])
        at = {q: k for k, q in enumerate(self.sorts)}
        self.to = np.array([[at[q ^ (1 << a | 1 << b)] for q in self.sorts] for a, b in net.seams], np.int32)
        self.pull = kernel(STRINGS, "strings")

    def wind(self, T, law):
        """What the strings cost: the mean of the two ways round for each of them, and half their difference, which is what changes two sorts together."""
        self.mean, half = np.zeros(self.shape[0]), []
        for a, b in self.net.seams:
            c = (self.body[a].sits[self.lit[a]] * self.body[b].sits[self.lit[b]]).sum(1)     # cosine of half the angle between the two bodies
            near, far = T * cost(law, c), T * cost(law, -c)
            self.mean += (near + far) / 2
            half.append((far - near) / 2)
        self.half = np.array(half)

    def times(self, psi):
        psi = np.ascontiguousarray(psi, complex).reshape(self.shape)
        out = (self.still + self.mean)[:, None] * psi
        far = lambda *xs: [x.ctypes.data_as(ctypes.c_void_p) for x in xs]
        self.fast(*map(ctypes.c_int, self.shape), *far(self.start, self.place, self.val, self.wound, self.sign, psi, out))
        if self.half.any():
            self.pull(*map(ctypes.c_int, self.shape + (len(self.half),)), *far(self.to, self.half, psi, out))
        if self.push is not None:
            out += self.push(psi)
        return out.ravel()


class Grounded(Axles):
    """Strings from corner to corner, and each corner tied to the voxels as well: a full turn against them costs so much more."""

    def wind(self, T, law, ground=0.):
        super().wind(T, law)
        self.own = []
        for c in range(self.n):
            near, far = ground * self.body[c].cost(law)[self.lit[c]].T
            self.mean += (near + far) / 2
            self.own.append((far - near) / 2)

    def times(self, psi):
        out = super().times(psi).reshape(self.shape)
        psi = np.asarray(psi).reshape(self.shape)
        for c, half in enumerate(self.own):
            if half.any():
                x, o = (y.reshape(len(y), -1, 2, 1 << c) for y in (psi, out))
                o -= half[:, None, None, None] * x[:, :, ::-1]
        return out.ravel()


def matrices(net, step, pair, price, T, law):
    """The lowest level by sums that know nothing of sorts: a state is which ends are there, which seams are lit, and the matrix of each corner."""
    w = Wound(net, step, pair, price)
    way = [[net.tips[e][0] if net.seams[e][0] == a else -net.tips[e][1] for e in w.at[a]] for a in range(net.n)]
    clicks = [[turn(v, THIRD) for v in way[a]] for a in range(net.n)]
    places, rows, cols, vals, level = {}, [], [], [], []
    todo = [(int(x), (np.eye(2, dtype=complex),) * net.n) for x in w.states if x >> 4 * net.n == 0]

    def name(x, qs):
        key = x, *(tuple(np.round([q[0, 0].real, q[0, 0].imag, q[1, 0].real, q[1, 0].imag], 6) + 0.) for q in qs)
        if key not in places:
            places[key] = len(places)
            todo.append((x, qs))
            level.append(sum(price[a] * bin(x >> 4 * a & 15).count("1") for a in range(net.n))
                         + sum(T * cost(law, np.trace(qs[a].conj().T @ qs[b]).real / 2) for a, b in net.seams))
        return places[key]

    fresh, todo = todo, []
    for x, qs in fresh:
        name(x, qs)
    while todo:
        x, qs = todo.pop()
        here = name(x, qs)
        for e, (a, b) in enumerate(net.seams):
            moves = [((a, s), (b, s), (1, 0), 1j * step[e]) for s in range(4)]
            moves += [((i, k), (j, 2 + l), (0, 0), -1j * pair[e] * net.turn[e][k, l]) for i, j in ((a, b), (b, a)) for k in (0, 1) for l in (0, 1) if abs(net.turn[e][k, l]) > 1e-12]
            for p, q, before, amp in moves:
                for back in (0, 1):
                    want = tuple(1 - v for v in before) if back else before
                    if (x >> 4 * p[0] + p[1] & 1, x >> 4 * q[0] + q[1] & 1) != want:
                        continue
                    new, minus = list(qs), 0
                    for c, s in (p, q):
                        k = w.at[c].index(e)
                        many = bin(x >> 4 * c & 15).count("1")                              # forward if the number of ends at the corner was even, else back
                        new[c] = (clicks[c][k] if many % 2 == 0 else clicks[c][k].conj().T) @ new[c]
                        minus ^= bin(x >> 4 * c + s + 1 & (1 << 3 - s) - 1).count("1") & 1
                    there = name(x ^ (1 << 4 * p[0] + p[1] | 1 << 4 * q[0] + q[1] | 1 << 4 * net.n + e), tuple(new))
                    rows.append(there), cols.append(here), vals.append((np.conj(amp) if back else amp) * (1 - 2 * minus))
    H = sp.csr_matrix((vals, (rows, cols)), shape=(len(places),) * 2) + sp.diags(level)
    assert abs(H - H.getH()).max() < 1e-9
    return len(places), eigsh(H, k=1, which="SA", tol=1e-10)[0][0]


def pieces(name, scale=None):
    net = NETS[name]()
    step, pair, _ = even(net, .75)
    if scale is not None:                                                                   # the last corner's seams are there with this share of their strength
        s = np.array([scale if net.n - 1 in x else 1. for x in net.seams])
        step, pair = step * s, pair * s
    return net, step, pair, np.full(net.n, 3.)


if __name__ == "__main__":
    what, arg = sys.argv[1], sys.argv[2:]
    if what == "none":
        parts = pieces(arg[0])
        for right in (parts[0].n % 2, 1 - parts[0].n % 2):
            w = Axles(*parts, right=right)
            w.wind(0, "cos")
            print(f"{arg[0]}, nothing for a full turn, an {'odd' if right else 'even'} number of corners of the second sort: {w.lowest(level_only=True):.6f} for the piece", flush=True)
    elif what == "lot":
        net, *rest = pieces(arg[0])
        w = Axles(net, *rest)
        odd, out = np.array([bin(q).count("1") % 2 == 1 for q in w.sorts]), {}
        for law in ("cos", "square"):
            w.wind(float(arg[1]), law)
            v = np.random.default_rng(2447).normal(size=w.shape) + 0j
            v /= np.linalg.norm(v)
            a, b = (w.times(np.where(want, v, 0)).reshape(w.shape) for want in (odd, ~odd))
            print(f"{arg[0]}, {law}, {arg[1]} a string: from the odd to the even at the most {abs(a[:, ~odd]).max():.0e}, from the even to the odd {abs(b[:, odd]).max():.0e};"
                  f" the strings themselves are up to {abs(w.half).max():.3f}", flush=True)
            out[law] = max(abs(a[:, ~odd]).max(), abs(b[:, odd]).max()), abs(w.half).max()
        save(f"ground_lot_{arg[0]}_{arg[1]}.json", out)
    elif what in ("cost", "trade"):
        law, name, costs = arg[0], arg[1], [float(x) for x in arg[2:]]
        net, *rest = pieces(name)
        rows, psi = [], {}
        both = {right: Axles(net, *rest, 2 if what == "trade" else 0, right) for right in (net.n % 2, 1 - net.n % 2)}
        for T in costs:
            row = dict(what=what, law=law, net=name, cost=T, level={}, two={}, rings={}, miss={}, trades={})
            for right, w in both.items():
                key = "all" if right == net.n % 2 else "one over"
                w.wind(T, law)
                E, psi[right], miss = w.lowest(psi.get(right))
                row["level"][key], row["miss"][key], row["two"][key] = E, miss, [w.two(psi[right], c) for c in range(net.n)]
                row["rings"][key] = [float(abs(np.vdot(psi[right], w.ring(t, psi[right])))) for t in w.rings()]
                text = (f"{name}, {law}, {T:g} a string, {'all can be right' if key == 'all' else 'one is left over'}: level {E:.6f} for the piece (misses by {miss:.0e}); of the second sort "
                        f"{np.round(row['two'][key], 4)}; rings definite {np.round(row['rings'][key], 4)}")
                if w.walls():
                    row["trades"][key] = w.trades(psi[right][None])
                    lone, two = np.array([r[3:] for r in row["trades"][key]]).T
                    text += f"; two electrons {'more' if what == 'trade' else 'of the flicker itself (added after the lines)'}, all {len(two)} ways: one alone definite {lone.min():.4f} to {lone.max():.4f}, two that trade {two.min():.4f} to {two.max():.4f}, mean {two.mean():.4f}"
                print(text, flush=True)
            print(f"   the one left over costs {row['level']['one over'] - row['level']['all']:.6f}", flush=True)
            rows.append(row)
            save(f"ground_{what}_{law}_{name}.json", rows)
    elif what == "grow":
        held, law, name, T = arg[0], arg[1], arg[2], float(arg[3])
        rows, psi = [], None
        for share in np.linspace(0, 1, 9):
            net, *rest = pieces(name, share)
            if held == "voxels":
                w = Wound(net, *rest)
                w.wind(T, law)
                E, psi, miss = w.lowest(psi, close=1e-9)
                w.push = lambda v: 9 * psi * np.vdot(psi, v)                                # the lowest state out of the way
                nxt = w.lowest(level_only=True, close=1e-7)
                rows.append(dict(share=share, level=E, miss=miss, next=nxt, two=[w.two(psi, c) for c in range(net.n)]))
                text = f"level {E:.6f} (misses by {miss:.0e}), the next one lies {nxt - E:.5f} higher; of the second sort {np.round(rows[-1]['two'], 4)}"
            else:
                E = {}
                for right in (net.n % 2, 1 - net.n % 2):
                    w = Axles(net, *rest, right=right)
                    w.wind(T, law)
                    E["all" if right == net.n % 2 else "one over"] = w.lowest(level_only=True, close=1e-8)
                rows.append(dict(share=share, levels=E))
                text = f"all can be right {E['all']:.6f}, one is left over {E['one over']:.6f}, apart by {E['one over'] - E['all']:.6f}"
            print(f"{name}, held by {held}, {law}, {T:g}, the last corner's seams at {share:g} of their strength: {text}", flush=True)
            save(f"ground_grow_{held}_{law}_{name}_{T:g}.json", rows)
    elif what == "weak":
        law, name, T, ground = arg[0], arg[1], float(arg[2]), float(arg[3])
        rows, psi = [], None
        for share in np.linspace(0, 1, 9)[[0, 1, 2, 4, 6, 8]]:
            net, *rest = pieces(name, share)
            w = Grounded(net, *rest)
            w.wind(T, law, ground)
            E, psi, miss = w.lowest(psi, close=1e-10, most=6000)
            w.push = lambda v: 9 * psi * np.vdot(psi, v)
            nxt = w.lowest(level_only=True, close=1e-9, most=6000)
            odd = np.array([bin(q).count("1") % 2 != net.n % 2 for q in w.sorts])
            rows.append(dict(share=share, level=E, miss=miss, next=nxt, two=[w.two(psi, c) for c in range(net.n)], over=float((abs(psi[:, odd]) ** 2).sum())))
            print(f"{name}, {law}, {T:g} a string, {ground:g} to the voxels, the last corner's seams at {share:g} of their strength: level {E:.6f} (misses by {miss:.0e}), the next one lies {nxt - E:.6f} higher;"
                  f" with one over {rows[-1]['over']:.4f}; of the second sort {np.round(rows[-1]['two'], 4)}", flush=True)
            save(f"ground_weak_{law}_{name}_{T:g}_{ground:g}.json", rows)
    elif what == "plain":
        parts, T = pieces(arg[0]), float(arg[1])
        for law in ("cos", "square"):
            size, E = matrices(*parts, T, law)
            w = Axles(*parts)
            w.wind(T, law)
            print(f"{arg[0]}, {law}, {T:g} a string: by matrices, {size} states, {E:.8f}; by sorts, {w.shape[0]} by {w.shape[1]} states, {w.low(1)[0][0]:.8f}", flush=True)
