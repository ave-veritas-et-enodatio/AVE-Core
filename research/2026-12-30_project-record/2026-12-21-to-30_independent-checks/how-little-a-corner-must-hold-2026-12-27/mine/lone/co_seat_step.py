"""How little must a corner hold to keep two electrons apart? One seat for everybody, one for each kind (question 157w, Q2820 to Q2826)

Usage: co_seat.py check                                   against section 9CX's levels with room for one, and a wall with five sides against the formula by hand
       co_seat.py seam                                    one seam, 1 to 4 kinds on one seat (Q2820)
       co_seat.py kinds K step price ...                  Kelvin's voxel closed on itself, K kinds on one seat: one electron more, over the price (Q2821)
       co_seat.py weakest K                               the weakest step with which one more electron still comes down to the vacuum's level (Q2822)
       co_seat.py pieces net most workers price=loose ... one seat for each kind: all connected pieces of an endless net, wp, kelvin or ports (Q2823, Q2824)
       co_seat.py box net price wave ...                  one seat: a slow electron in a closed box, as co_room.py runs (for Q2825's old numbers)
       co_seat.py fit                                    four standing waves that push each other, fitted to the slow electron in three boxes (Q2825)
A corner is empty or holds one end. Six ways to count: two ends at two corners that trade places count a minus (exclude) or a plus (share); positrons step
with the electrons' sign (+1) or with the other one (-1); when ends share, a crossing counts a quarter of a cycle, or it is plain.
loose: an end at a corner stops the flicker of all four seams there. In a piece some of them are missing, and with one seat a corner the sum over pieces then
swings and doesn't settle. So each missing seam puts this much on the corner's price, and each seam that is there takes it off again: in the endless net, where
every corner has its four, nothing is changed. 0 is the bare sum. What the sum settles on may not depend on it.
Unit: a pair. Vacuum: energy for one corner. Electron: in full.
"""
import collections
import itertools
import multiprocessing
import sys, os
STEP_ = float(os.environ["STEP"])

import numpy as np
import scipy.optimize
import scipy.sparse as sp

from co_common import save
from co_five import flat, weaire_phelan
from co_settle import STEPS, corner, kelvin, lowest, turned

RULES = {"exclude +": (True, 1, False), "exclude -": (True, -1, False), "share +": (False, 1, True), "share -": (False, -1, True),
         "share + plain": (False, 1, False), "share - plain": (False, -1, False)}


class Seats:
    """All states with as many electrons as positrons of each kind, and `more` electrons of the first. What stands at a corner: 0 nothing, else 1 + 4 k + j,
    k the kind, j = 0, 1 an electron up or down, 2, 3 a positron. The moves are listed once; strengths and signs are filled in."""

    def __init__(self, n, seams, kinds=1, more=0):
        self.n, self.seams, base = n, seams, 4 * kinds + 1
        st, off = np.zeros((1, n), np.int8), np.zeros((1, kinds), np.int8)
        off[0, 0] = -more
        for c in range(n):                                      # corner by corner; a charge still open needs a corner of its own
            a, b = [], []
            for v in range(base):
                x, y = st.copy(), off.copy()
                x[:, c] = v
                if v:
                    y[:, (v - 1) // 4] += 1 if (v - 1) % 4 < 2 else -1
                ok = np.abs(y).sum(1) <= n - c - 1
                a.append(x[ok]), b.append(y[ok])
            st, off = np.concatenate(a), np.concatenate(b)
        code = st.astype(np.int64) @ base ** np.arange(n)
        o = np.argsort(code)
        self.state, code = st[o], code[o]
        st, full = self.state, self.state > 0
        self.many = full.sum(1)
        row, col, kind = [], [], []
        for e, (a, b) in enumerate(seams):
            odd = full[:, min(a, b) + 1:max(a, b)].sum(1) % 2       # ends that stand between the two
            A, B = st[:, a].astype(np.int64), st[:, b].astype(np.int64)

            def note(who, to, what, sign):
                at = np.searchsorted(code, to)
                assert (code[at] == to).all()
                q = 2 * (2 * (10 * e + what) + (odd[who] + sign) % 2)
                row.extend((at, who)), col.extend((who, at)), kind.extend((q, q + 1))      # there, and back as the conjugate
            who = np.flatnonzero((A > 0) & (B == 0))
            note(who, code[who] + A[who] * (base ** b - base ** a), ((A[who] - 1) % 4 >= 2).astype(np.int64), 0)
            who = np.flatnonzero((A == 0) & (B == 0))
            for k, i, j in itertools.product(range(kinds), (0, 1), (0, 1)):
                e_, p_ = 1 + 4 * k + i, 3 + 4 * k + j
                note(who, code[who] + e_ * base ** a + p_ * base ** b, 2 + 2 * i + j, int(b < a))       # electron at the seam's first corner
                note(who, code[who] + e_ * base ** b + p_ * base ** a, 6 + 2 * i + j, int(a < b))       # and at its second
        row, col, kind = np.concatenate(row), np.concatenate(col), np.concatenate(kind)
        o = np.argsort(row, kind="stable")
        self.place, self.kind, self.start = col[o].astype(np.int32), kind[o].astype(np.int32), np.r_[0, np.cumsum(np.bincount(row, minlength=len(st)))]

    def matrix(self, turn, s, step, rule, run=None):
        """turn: how each seam makes its pair. run: the phase that an electron takes up along each seam."""
        minus, mirror, quarter = RULES[rule]
        amp = np.zeros((len(self.seams), 10), complex)
        for e in range(len(self.seams)):
            unit, x = s[e] * (1j if quarter else 1), np.ravel(turn[e])
            amp[e] = np.r_[-step * unit, -mirror * step * unit, x * unit, x * unit * (1 if quarter else -1)]
            if run is not None:
                amp[e] *= np.exp(1j * run[e] * np.r_[1, -1, -np.ones(4), np.ones(4)])
        amp = np.ravel(amp)
        amp = np.stack([amp, amp.conj(), -amp if minus else amp, (-amp if minus else amp).conj()], 1).ravel()
        return sp.csr_matrix((amp[self.kind], self.place, self.start), shape=(len(self.state),) * 2)

    def level(self, H, price):
        return lowest(H, np.broadcast_to(np.asarray(price, float), (self.n,)) @ (self.state > 0).T.astype(float), np.complex128)


# ---------------------------------------------------------------- endless nets, piece by piece

def cell(name):
    """Places of the corners in one cell, and seams as (from, to, cells across, way)."""
    if name == "wp":
        P, seams, _ = weaire_phelan()
        return P, [(i, j, tuple(int(x) for x in d), v) for i, j, d, v in seams]
    if name == "kelvin":
        at, steps = [p for p in itertools.product(range(4), repeat=3) if corner(p)], {p: STEPS for p in itertools.product(range(4), repeat=3)}
    else:
        half = [(0, 0, 0), (0, 2, 2), (2, 0, 2), (2, 2, 0)]
        at, four = half + [tuple(np.add(p, 1)) for p in half], np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)])
        steps = {**{p: four for p in half}, **{tuple(int(x) for x in np.add(p, 1)): -four for p in half}}
        at = [tuple(int(x) for x in p) for p in at]
    out = []
    for i, p in enumerate(at):
        for d in steps[p]:
            q = tuple(int(x) % 4 for x in np.add(p, d))
            if q in at and (name != "kelvin" or corner(np.add(p, d))):
                j, over = at.index(q), tuple(int(x) for x in (np.add(p, d) - q) // 4)
                if (i, (0, 0, 0)) < (j, over) if i != j else over > (0, 0, 0):
                    out.append((i, j, over, np.array(d) / 4))
    assert len(out) == 2 * len(at)
    return np.array(at) / 4, out


class Pieces:
    """Every connected piece once for each cell, sorted by shape. Two pieces that are alike up to a turn or a mirror have one shape."""

    def __init__(self, name, most):
        self.P, seams = cell(name)
        self.touch = collections.defaultdict(list)
        for i, j, d, _ in seams:
            self.touch[i].append((j, d)), self.touch[j].append((i, tuple(-x for x in d)))
        self.shapes, self.known = [], {}                        # shape: (one piece, seams, how many for a corner)
        now = {self.home([((i, (0, 0, 0)), (j, d))]) for i, j, d, _ in seams}
        for size in range(1, most + 1):
            todo = sorted(now)
            names = self.names(todo)
            many, first = collections.Counter(names), {}
            for x, k in zip(todo, names):
                first.setdefault(k, x)
            number = {k: len(self.shapes) + q for q, k in enumerate(first)}
            self.shapes += [(first[k], size, many[k] / len(self.P)) for k in first]
            self.known.update((x, number[k]) for x, k in zip(todo, names))
            if size < most:
                now = {self.home(x + (t,)) for x in now for c in {c for s in x for c in s} for j, d in self.touch[c[0]]
                       for t in [tuple(sorted((c, (j, tuple(a + b for a, b in zip(c[1], d))))))] if t not in x}

    @staticmethod
    def home(piece):
        by = min(c for s in piece for c in s)[1]
        return tuple(sorted(tuple(sorted((i, (d[0] - by[0], d[1] - by[1], d[2] - by[2])) for i, d in s)) for s in piece))

    def drawn(self, piece):
        at = sorted({c for s in piece for c in s})
        return np.array([self.P[i] + d for i, d in at]), [(at.index(a), at.index(b)) for a, b in piece]

    def names(self, todo):
        by, out = collections.defaultdict(list), [None] * len(todo)
        for k, x in enumerate(todo):
            X, seams = self.drawn(x)
            A = np.zeros((len(X),) * 2)
            for a, b in seams:
                A[a, b] = A[b, a] = 1
            by[len(X)].append((k, X, A))
        for n, v in by.items():
            X, A = np.array([x for _, x, _ in v]), np.array([a for _, _, a in v])
            D = np.linalg.norm(X[:, :, None] - X[:, None], axis=3)
            w = np.concatenate([np.linalg.eigvalsh(np.exp(-3 * D ** 2) + 2 * A), np.linalg.eigvalsh(np.cos(2 * D) + A * (1 + D))], 1)
            for (k, _, _), x in zip(v, np.round(w, 5) + 0.):
                out[k] = (n, *x.tolist())
        return out

    def smaller(self, piece):
        """The connected pieces inside it, by shape."""
        out = collections.Counter()
        for m in range(1, len(piece)):
            for q in itertools.combinations(piece, m):
                todo, seen = [q[0]], {q[0]}
                while todo:
                    x = todo.pop()
                    for y in q:
                        if y not in seen and set(x) & set(y):
                            seen.add(y), todo.append(y)
                if len(seen) == m:
                    out[self.known[self.home(q)]] += 1
        return out


def ring_of(n, seams):
    """The seams of the one ring in it with the way each is crossed, or nothing."""
    if len(seams) < n:
        return []
    left = list(range(len(seams)))
    while True:
        many = np.bincount([c for e in left for c in seams[e]], minlength=n)
        keep = [e for e in left if min(many[c] for c in seams[e]) > 1]
        if keep == left:
            break
        left = keep
    at, out = seams[left[0]][0], []
    while left:
        e = next(e for e in left if at in seams[e])
        out.append((e, 1 if seams[e][0] == at else -1))
        at = sum(seams[e]) - at
        left.remove(e)
    return out


def levels(job):
    """All six ways to count, both signs of the ring if there is one, all prices."""
    X, seams, prices = job                                      # prices: (price, what a missing seam adds)
    n, turn = len(X), turned([X[b] - X[a] for a, b in seams])
    missing = 4 - np.bincount(np.ravel(seams), minlength=n)
    table, ring, out = Seats(n, seams), ring_of(n, seams), {}
    for rule, (minus, mirror, quarter) in RULES.items():
        if not ring and rule.endswith("plain"):                 # without a ring a plain crossing is a quarter of a cycle with the positrons' other sign
            for x, g in itertools.product(prices, (1, -1)):
                out[rule, g, x] = out["share -" if mirror > 0 else "share +", g, x]
            continue
        for g in (1, -1):
            if g < 0 and not ring:
                for x in prices:
                    out[rule, g, x] = out[rule, 1, x]
                continue
            s = np.ones(len(seams))
            if ring:                                            # what a round counts: g, or a quarter of a cycle one way or the other
                got = np.prod([(1j if quarter else 1.) if d > 0 else np.conj(1j if quarter else 1.) for _, d in ring])
                want = g * (1j if quarter and len(ring) % 2 else 1)
                s[ring[0][0]] = np.real(want / got)
            H = table.matrix(turn, s, STEP_, rule)
            for x in prices:
                out[rule, g, x] = table.level(H, x[0] + x[1] * missing)
    return len(ring), out


def endless(name, most, workers, prices):
    pieces = Pieces(name, most)
    with multiprocessing.get_context("fork").Pool(workers) as pool:
        got = pool.map(levels, [(*pieces.drawn(x), prices) for x, _, _ in pieces.shapes], chunksize=4)
    adds, sums = [], collections.defaultdict(float)             # what a piece adds beyond the pieces inside it; summed by its size and its ring
    for (x, size, many), (ring, E) in zip(pieces.shapes, got):
        inside = pieces.smaller(x)
        adds.append({k: v - sum(m * adds[q][k] for q, m in inside.items()) for k, v in E.items()})
        for (rule, g, price), v in adds[-1].items():
            sums[rule, price, size, ring, g] += many * v
    rings, rows = sorted({ring for ring, _ in got if ring}), []
    print(f"{name}: {len(pieces.shapes)} shapes, for a corner {[round(sum(m for _, s, m in pieces.shapes if s == k), 3) for k in range(1, most + 1)]} pieces, "
          f"rings {[(r, round(sum(m for (x, s, m), (q, _) in zip(pieces.shapes, got) if q == r == s), 4)) for r in rings]}", flush=True)
    for price, rule in itertools.product(prices, RULES):
        by = [sum(sums[rule, price, k, 0, 1] for k in range(1, upto + 1)) + sum(min(sum(sums[rule, price, k, r, g] for k in range(1, upto + 1)) for g in (1, -1)) for r in rings) for upto in range(1, most + 1)]
        sign = [min((1, -1), key=lambda g: sum(sums[rule, price, k, r, g] for k in range(1, most + 1))) for r in rings]
        rows.append(dict(net=name, price=price[0], loose=price[1], rule=rule, level=by[-1], by_size=by, rings={r: dict(sign=g, brings=sum(sums[rule, price, k, r, g] for k in range(1, most + 1))) for r, g in zip(rings, sign)}))
    for price in prices:
        mine = [r for r in rows if (r["price"], r["loose"]) == price]
        for r in mine:
            r["over"] = [a - b for a, b in zip(r["by_size"], mine[0]["by_size"])]
            print(f"  price {price[0]:g}, loose {price[1]:g}, {r['rule']:14s} {r['level']:.5f} {[round(x, 3) for x in r['by_size']]}, over the flip rule {r['over'][-1]:+.5f} {[round(x, 4) for x in r['over'][1:]]}; rings bring "
                  f"{ {k: (v['sign'], round(v['brings'], 4)) for k, v in r['rings'].items()} }", flush=True)
    return rows


# ---------------------------------------------------------------- several kinds on one seat

def cost(tables, H, price):
    return tables[1].level(H[1], price) - tables[0].level(H[0], price)


def least(tables, turn, step, low=-4., high=12.):
    """The least that one more electron costs, over all prices."""
    H, ones = [t.matrix(turn, np.ones(len(turn)), step, "exclude +") for t in tables], np.linspace(low, high, 9)
    got = [cost(tables, H, x) for x in ones]
    k = int(np.argmin(got))
    r = scipy.optimize.minimize_scalar(lambda x: cost(tables, H, x), bounds=(ones[max(k - 1, 0)], ones[min(k + 1, 8)]), method="bounded", options=dict(xatol=1e-3))
    return (float(r.fun), float(r.x)) if r.fun < got[k] else (float(got[k]), float(ones[k]))


if __name__ == "__main__":
    what, arg, rows = sys.argv[1], sys.argv[2:], []
    if what == "check":
        net = kelvin()
        for x, more, want in ((1.377, 0, 6 * -1.06746), (1.377, 1, 6 * -1.06746 - .00055)):
            table = Seats(6, net.seams, 1, more)
            E = table.level(table.matrix(net.turn, np.ones(12), .75, "exclude +"), x)
            rows.append(dict(price=x, more=more, level=E, section_9CX=want))
            print(f"Kelvin's voxel, price {x}, {more} electrons more: {E:.5f}, section 9CX has {want:.5f}", flush=True)
        ring, gold = flat(5), (1 + 5 ** .5) / 2
        table = Seats(5, ring.seams)
        for rule, s in itertools.product(RULES, (1, -1)):       # what a round brings for a dear end, by five moves one after the other
            H = table.matrix(ring.turn, np.r_[1, 1, 1, 1, s], .75, rule)
            over, empty = np.where(table.many > 0, 1 / np.maximum(table.many, 1), 0.), (table.many == 0) * 1.
            two = over * (H @ (over * (H @ empty)))
            rows.append(dict(rule=rule, sign=s, five=float(np.vdot(two, H @ two).real), formula=-1.25 * (3 * gold * .75 + gold ** 3 * .75 ** 3)))
            print(f"a wall with five sides, {rule}, sign {s:+d}: {rows[-1]['five']:+.8f}, the formula {rows[-1]['formula']:.8f}", flush=True)
    elif what == "seam":
        for K, x, t in itertools.product((1, 2, 3, 4), (0., .7, 3.), (.75, .2)):
            turn, E = turned([(1, 2, 3)]), []
            for more in (0, 1):
                table = Seats(2, [(0, 1)], K, more)
                E.append(table.level(table.matrix(turn, [1], t, "exclude +"), x))
            rows.append(dict(kinds=K, price=x, step=t, cost=E[1] - E[0], formula=float(np.sqrt(x * x + 4 * K) - t)))
        print("one seam, largest miss of the formula:", max(abs(r["cost"] - r["formula"]) for r in rows), "of", len(rows), flush=True)
    elif what in ("kinds", "weakest"):
        net, K = kelvin(), int(arg[0])
        tables = [Seats(6, net.seams, K, more) for more in (0, 1)]
        print(f"{K} kinds on one seat: {[len(t.state) for t in tables]} states", flush=True)
        if what == "kinds":
            step, ones = float(arg[1]), np.ones(12)
            H = [t.matrix(net.turn, ones, step, "exclude +") for t in tables]
            for x in map(float, arg[2:]):
                E = [t.level(h, x) for t, h in zip(tables, H)]
                rows.append(dict(kinds=K, step=step, price=x, vacuum=E[0] / 6, electron=E[1] - E[0]))
                print({k: round(v, 5) for k, v in rows[-1].items()}, flush=True)
            best = least(tables, net.turn, step)
            rows.append(dict(kinds=K, step=step, least=best[0], at=best[1]))
            print(f"  least: {best[0]:.4f} at price {best[1]:.3f}", flush=True)
        else:
            lo, hi = 0., .5
            while least(tables, net.turn, hi)[0] > 0:
                lo, hi = hi, hi + .5
            while hi - lo > .01:
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if least(tables, net.turn, mid)[0] <= 0 else (mid, hi)
            rows.append(dict(kinds=K, weakest=hi, least=least(tables, net.turn, hi)))
            print(rows[-1], flush=True)
    elif what == "pieces":
        rows = endless(arg[0], int(arg[1]), int(arg[2]), [tuple(map(float, (x + "=0").split("=")[:2])) for x in arg[3:]])
    elif what == "box":
        from co_angle import NETS
        net, price, waves = NETS[arg[0]](), float(arg[1]), list(map(float, arg[2:]))
        tables, unit = [Seats(net.n, net.seams, 1, more) for more in (0, 1)], np.linalg.norm(net.way[0])
        for w, d in itertools.product(waves, ((1, 0, 0), (1, 1, 1))):
            run = [w * np.dot(d, v) / np.linalg.norm(d) / unit for v in net.way]
            E = [t.level(t.matrix(net.turn, np.ones(len(net.seams)), .75, "exclude +", run), price) for t in tables]
            rows.append(dict(net=arg[0], price=price, wave=w, way=d, vacuum=E[0] / net.n, electron=E[1] - E[0]))
            print({k: round(v, 5) if isinstance(v, float) else v for k, v in rows[-1].items()}, flush=True)
    elif what == "fit":
        def cost(k, c, u, M):
            """One electron in the box's lowest waves, two that run into each other at every step; none: a pair and two pairs more. u: what two pairs in the same waves pay."""
            r = 2 ** .5 * c * k
            none, one = np.array([[0, r, 0], [r, 2 * M + u, r], [0, r, 4 * M + 6 * u]]), np.array([[M, c * k], [c * k, 3 * M + 3 * u]])
            return np.linalg.eigvalsh(one)[0] - np.linalg.eigvalsh(none)[0]
        waves = (.1, .2, .4)
        for box, rest, found in (("Kelvin's, 6 corners", -.00055, (.0346, .129, .41461)), ("four ports, 8 corners", -.00079, (.03414, .12493, .38553)), ("Kelvin's, 12 corners", .00015, (.052271, .16735, .4402))):
            c, u = scipy.optimize.least_squares(lambda p: [cost(k, *p, rest) / x - 1 for k, x in zip(waves, found)], [1.2, .8]).x
            rows.append(dict(box=box, c=c, u=u, off=[cost(k, c, u, rest) / x - 1 for k, x in zip(waves, found)]))
            print(f"{box}: c {c:.3f}, u {u:.3f}, off by {max(abs(x) for x in rows[-1]['off']) * 100:.2f} in 100 at the most", flush=True)
    save(f"seat_{'_'.join(sys.argv[1:])}.json", rows)
