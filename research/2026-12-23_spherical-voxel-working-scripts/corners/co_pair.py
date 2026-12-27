"""What must a corner charge for two alike ends, if the vacuum is to pick exclusion? (question 157p, Q2471 on)

Two ends of the same charge at one corner bring two half units of turning. They can be closed, one state, or open, three states. "Never two alike at one corner", said for
whichever way is up, bars the open ones and nothing else. Here nothing is barred: a closed pair costs so much more than two single ends, an open pair so much more.

Usage: co_pair.py known                                 against what is known: free ends, ends that share, half units written out, a net that is turned
       co_pair.py inside                                what a corner with four ports has to hold inside, by numbers (question 157l)
       co_pair.py hand seams price ...                  one corner with two, three or four seams, dear ends: against the formula worked by hand
       co_pair.py pieces net seams most way mirror weight part of price:closed:open ...    all connected pieces of the endless net with so many seams (open: inf bars it)
       co_pair.py map seams                             what the stored pieces add up to on the two endless nets
       co_pair.py rim                                   from these sums: what an open pair has to cost before all flip lies as low as sharing
       co_pair.py closed net most way mirror weight part of price:closed:open ...          a small net closed on itself, every set of ring signs
       co_pair.py electron net most way mirror weight more signs price:closed:open ...     so many electrons more than positrons, for one set of ring signs, like ++- or all
way: two signs, for two ends that trade at two corners and for an electron with a positron at one corner. --: all flip, ++: share, +-, -+.
With - for the first an end counts a minus for every end that stands at an earlier corner, which is what half a unit at each corner does at a third of a turn (section 9CX).
mirror: 1, a positron steps with the electron's sign, -1 with the other one.
most: at most so many corners at once hold an open pair; no more than two alike at any corner. weight: how strongly an open pair is reached, as a square, beside a closed one;
1 if a crossing does not ask how the two half units stand.
One kind of particle and its opposite, step 0.75. Unit: a pair. Levels for one corner.
"""
import itertools
import json
import sys

import numpy as np
import scipy.sparse as sp

from co_angle import NETS
from co_common import OUT, save
from co_settle import FOUR, SIGMA, Net, as_net, connected, even, exclude, lowest, pieces, shape
from co_room import Ends
from co_signs import pieces_of_ports

NAMES = ("none", "up", "down", "closed", "open up", "open level", "open down")
MANY = np.array([0, 1, 1, 2, 2, 2, 2])                  # ends of one charge in each of these seven states of a corner


def put(weight):
    """How an end with its half unit up, or down, comes to a corner: from each of the seven states to each."""
    out, w = np.zeros((2, 7, 7)), np.sqrt(weight)
    out[0, 1, 0] = out[1, 2, 0] = 1
    out[0, 3, 2], out[1, 3, 1] = 1, -1                                          # closed: one of the two orders counts a minus
    out[0, 4, 1] = out[1, 6, 2] = np.sqrt(2) * w                                # open: none does
    out[0, 5, 2] = out[1, 5, 1] = w
    return out


def crossing(net, e, way, step, pair, mirror=1, weight=1.):
    """What can happen at one seam, as a table for the states of its two corners, without the ends that stand at corners between them."""
    trade, unlike = (-1 if x == "-" else 1 for x in way)
    a, b = net.seams[e]
    one, sign, come = np.eye(7), np.diag((-1.) ** MANY), put(weight)
    E = [np.kron(m, one) for m in come]                                                             # an electron comes, a positron comes
    P = [np.kron(sign if unlike < 0 else one, m) for m in come]
    odd = np.kron(sign, sign) if trade < 0 else np.eye(49)
    W, unit = sp.csr_matrix((2401, 2401), dtype=complex), 1 if trade < 0 else 1j                    # corner a by corner b

    def two(i, first, second):
        """First operator at corner a if i = 0, else at b; the second one, at the other corner, acts before it."""
        if i == 0:                                                                                  # the second one, further on, has counted the ends at a
            return sp.kron(first @ odd if a < b else odd @ first, second, "csr")
        return sp.kron(second, first @ odd, "csr") if b < a else sp.kron(odd @ second, first, "csr")
    for m, sort in ((E, 1), (P, mirror)):
        for k in (0, 1):
            W = W - sort * step * unit * two(1, m[k], m[k].T)                                       # a step from a to b
    for i in (0, 1):                                                                                # an electron at a (or b) and a positron at the other
        for k, l in itertools.product((0, 1), repeat=2):
            first = (1 if i == 0 else -1) if trade < 0 else 1
            W = W + pair * unit * first * net.turn[e][k, l] * two(i, E[k], P[l])
    W = sp.csr_matrix(W + W.conj().T)
    W.eliminate_zeros()
    return W


class Corners:
    """All states with so many electrons more than positrons, listed once for a net and a way to count. Ring signs, prices and costs are filled in later."""

    def __init__(self, net, way, most, more=0, weight=1., step=None, pair=None, mirror=1):
        self.net, self.way, n = net, way, net.n
        st, pr, _ = even(net, .75)
        step, pair = st if step is None else step, pr if pair is None else pair
        state = [np.zeros(1, np.int64), np.zeros(1, np.int8), np.zeros(1, np.int8)]                 # name, charge, corners with an open pair
        for c in range(n):
            digit = np.arange(49)
            e, p = MANY[digit // 7], MANY[digit % 7]
            opened = (digit // 7 > 3).astype(np.int8) + (digit % 7 > 3)
            state = [np.add.outer(x, y).ravel() for x, y in zip(state, (digit * 64 ** c, (e - p).astype(np.int8), opened))]
            left = 2 * (n - 1 - c)
            keep = (state[2] <= most) & (abs(state[1] - more) <= left)
            state = [x[keep] for x in state]
        names = np.sort(state[0])
        self.names = names
        self.N = N = len(names)
        self.kind = np.complex64 if N > 3000000 else np.complex128
        self.digit = d = np.array([(names >> 6 * c & 63) for c in range(n)], np.int16)
        self.ends = (MANY[d // 7] + MANY[d % 7]).astype(np.int16)
        self.closed, self.open = ((d // 7 == 3) * 1 + (d % 7 == 3)).sum(0).astype(np.int16), ((d // 7 > 3) * 1 + (d % 7 > 3)).sum(0).astype(np.int16)
        parity, trade = self.ends % 2, -1 if way[0] == "-" else 1
        rows, cols, data, seam = [], [], [], []
        for e, (a, b) in enumerate(net.seams):
            W = sp.csc_matrix(crossing(net, e, way, step[e], pair[e], mirror, weight))
            lo, hi = min(a, b), max(a, b)
            between = parity[lo + 1:hi].sum(0) % 2 if trade < 0 else np.zeros(N, int)
            key = d[a].astype(np.int32) * 49 + d[b]
            order = np.argsort(key, kind="stable")
            cut = np.searchsorted(key[order], np.arange(2402))
            shift = (np.arange(49)[:, None] * 64 ** a + np.arange(49)[None] * 64 ** b).ravel()      # what the two corners add to the name
            for x in range(2401):
                here = order[cut[x]:cut[x + 1]]
                if not len(here) or W.indptr[x] == W.indptr[x + 1]:
                    continue
                to, amp = W.indices[W.indptr[x]:W.indptr[x + 1]], W.data[W.indptr[x]:W.indptr[x + 1]]
                new = names[here][None] + (shift[to] - shift[x])[:, None]
                at = np.searchsorted(names, new)
                ok = names[np.minimum(at, N - 1)] == new
                val = (amp[:, None] * (1 - 2 * between[here])[None])[ok]
                rows.append(at[ok].astype(np.int32)), cols.append(np.broadcast_to(here, new.shape)[ok].astype(np.int32)), data.append(val.astype(self.kind)), seam.append(np.full(ok.sum(), e, np.uint8))
        rows, cols, data, seam = (np.concatenate(x) for x in (rows, cols, data, seam))
        o = np.lexsort((cols, rows)) if N < 2000 else np.argsort(rows, kind="stable")
        self.start = np.r_[0, np.cumsum(np.bincount(rows, minlength=N))].astype(np.int64 if len(o) > 2 ** 31 - 1 else np.int32)
        del rows
        self.place, self.data, self.seam = cols[o], data[o], seam[o]

    def level(self, s, price, closed=0., open_=0., close=None):
        """Lowest level of the whole net for these ring signs."""
        N = len(self.names)
        H = sp.csr_matrix((self.data * np.asarray(s, np.float32)[self.seam], self.place, self.start), shape=(N, N)).astype(self.kind)
        still = (np.asarray(price, float) @ self.ends + closed * self.closed + open_ * self.open).astype(np.float32 if self.kind == np.complex64 else float)
        return lowest(H, still, self.kind, close=close or (1e-4 if N > 300000 else None))               # off by its square over the next gap, 1e-8


def written_out(net, step, pair, price, closed, open_, degrees=120.):
    """The same with half a unit at every corner written out: an end that crosses turns it about the seam, forward if the corner held an even number of ends, else back;
    a crossing counts a quarter of a cycle, forward one way and back the other. An electron and a positron at one corner count a minus. No open pair is left out."""
    n, x = net.n, np.radians(degrees) / 2
    one, sign, come = np.eye(7), np.diag((-1.) ** MANY), put(1.)
    half = (1 + np.diag(np.kron(sign, sign))) / 2                                                   # corners with an even number of ends

    def ends(m, positron):
        return np.kron(sign, m) if positron else np.kron(m, one)

    def port(way):
        return np.cos(x) * np.eye(2) - 1j * np.sin(x) * np.tensordot(way, SIGMA, 1)

    def across(op, way):
        """An end that comes or goes, with the turn of the half unit."""
        t = port(way)
        return sp.csr_matrix(np.kron(op @ np.diag(half), t) + np.kron(op @ np.diag(1 - half), t.conj().T))

    def at(ops):
        out = sp.identity(1)
        for c in range(n):
            out = sp.kron(out, ops.get(c, sp.identity(98)), "csr")
        return out
    H = sp.csr_matrix((98 ** n,) * 2, dtype=complex)
    for e, (a, b) in enumerate(net.seams):
        ta, tb = np.array(net.tips[e][0]), -np.array(net.tips[e][1])
        for positron in (False, True):
            for k in (0, 1):
                m = ends(come[k], positron)
                H = H - 1j * step[e] * at({a: across(m.T, ta), b: across(m, tb)})
        for (i, ti), (j, tj) in (((a, ta), (b, tb)), ((b, tb), (a, ta))):
            for k, l in itertools.product((0, 1), repeat=2):
                H = H + 1j * pair[e] * net.turn[e][k, l] * at({i: across(ends(come[k], False), ti), j: across(ends(come[l], True), tj)})
    H = H + H.conj().T
    d = np.arange(49)
    e, p = MANY[d // 7], MANY[d % 7]
    cost = [price[c] * (e + p) + closed * ((d // 7 == 3) * 1 + (d % 7 == 3)) + open_ * ((d // 7 > 3) * 1 + (d % 7 > 3)) for c in range(n)]
    still, charge = np.zeros(1), np.zeros(1)
    for c in range(n):
        still, charge = np.add.outer(still, np.repeat(cost[c], 2)).ravel(), np.add.outer(charge, np.repeat(e - p, 2)).ravel()
    keep = np.flatnonzero(charge == 0)
    return lowest(H[keep][:, keep], still[keep], np.complex128, close=1e-5)


def star(arms):
    """One corner with so many seams, open at their far ends."""
    return Net(arms + 1, [(0, k + 1) for k in range(arms)], [FOUR[k] for k in range(arms)])


def by_hand(way, price, closed, open_, weight=1.):
    """What two seams that meet at a corner win together from pairs on both, in the fourth order for dear ends, against the same without any sign (section 2 of the test note)."""
    trade, unlike = (-1 if x == "-" else 1 for x in way)
    d = 0 if trade < 0 else 1
    win = 16 * (1 - d) / (1 + closed / 4 / price) + 48 * weight * d / (1 + open_ / 4 / price) + 32 * (d if unlike > 0 else 1 - d)
    return -win / 16 / price ** 3


def read(net, seams, most, way, mirror, weight="1"):
    """Stored levels of all pieces with so many seams: shape -> (how often at each corner, case -> level)."""
    got = {}
    for f in sorted(OUT.glob(f"pair_pieces_{net}_{seams}_{most}_{way.replace('+', 'p').replace('-', 'm')}_{mirror}_{weight}_*.json")):
        x = json.loads(f.read_text())
        for row in x["rows"].values():
            key = tuple(tuple(tuple(p) for p in b) for b in row["shape"])
            got.setdefault(key, (row["often"], {}))[1].update({tuple(c): v for c, v in zip(x["cases"], row["level"])})
    return got


def endless(net, most, way, mirror, case, last=4, weight="1"):
    """The level at one corner of the endless net, from pieces of up to 1, 2, ... seams: what each piece brings beyond the pieces it is made of."""
    bring, sums, total = {}, [], 0.
    for size in range(1, last + 1):
        got = read(net, size, most, way, mirror, weight)
        if len(got) != len(PIECES[net][size - 1]) or any(case not in v for _, v in got.values()):
            return sums
        for key, (often, level) in got.items():
            less = sum(bring[shape(sorted(sub))] for k in range(1, size) for sub in itertools.combinations(key, k) if connected(list(sub)))
            bring[key] = level[case] - less
            total += often * bring[key]
        sums.append(total)
    return sums


LEAD = dict(kelvin={3.: .202, 6.: .034}, ports={3.: .161, 6.: .025})                               # of all flip without open pairs, section 9MC


def rim(net, price, closed, most, mirror, costs, last):
    """What sharing wins from open pairs beyond what all flip does, by the number of seams, and the cost at which that makes up for the lead. Between two costs the win is taken to
    run as one over a straight line, as by hand; the lead at another cost of a closed pair is what the pieces say, times what the pieces are off without it."""
    def over(c, o):
        a, b = (endless(net, most, way, m, (price, c, o), last) for way, m in (("++", mirror), ("--", 1)))
        return np.array(a) - np.array(b) if len(a) == len(b) == last else None
    bar, zero, wins = over(closed, np.inf), over(0., np.inf), [over(closed, o) for o in costs]
    if bar is None or zero is None or any(w is None for w in wins):
        return None
    lead = LEAD[net][price] * bar[-1] / zero[-1]
    wins = np.array([bar - w for w in wins])
    slope = (1 / wins[1, -1] - 1 / wins[0, -1]) / (costs[1] - costs[0])
    return dict(lead=lead, wins=wins.tolist(), level_at=costs[0] + (1 / lead - 1 / wins[0, -1]) / slope)


def many(net, way, most, mirror, weight, cases, choices, more=0):
    """Levels of the whole net for each case (price, closed, open) and each set of ring signs."""
    from co_pair_box import Box
    E = np.zeros((len(cases), len(choices)))
    for bar in (True, False):
        here = [k for k, c in enumerate(cases) if np.isinf(c[2]) == bar]
        if here:
            box = Box(net, way, 0 if bar else most, more, weight, mirror)
            for k, (i, s) in itertools.product(here, enumerate(choices)):
                E[k, i] = box.level(s, cases[k][0], cases[k][1], 0. if bar else cases[k][2])
    return E


if __name__ == "__main__":
    what, arg = sys.argv[1], sys.argv[2:]
    if what in ("pieces", "closed", "electron"):
        cases = [tuple(map(float, x.split(":"))) for x in arg if ":" in x]
        name, rest = arg[0], [x for x in arg[1:] if ":" not in x]
        save_as = f"pair_{what}_{'_'.join(arg)}.json".replace(":", "-").replace("+", "p").replace("_--_", "_mm_").replace("_-p_", "_mp_").replace("_p-_", "_pm_")
    if what == "pieces":
        seams, most, way, mirror, weight, part, of = int(rest[0]), int(rest[1]), rest[2], int(rest[3]), float(rest[4]), int(rest[5]), int(rest[6])
        shapes = sorted((pieces_of_ports if name == "ports" else pieces)(seams)[-1].items())
        rows = {}
        for i, (key, often) in list(enumerate(shapes))[part::of]:
            net = as_net(key)
            choices = [(1,) * len(net.seams)] if not net.free else list(net.choices())
            E = many(net, way, most, mirror, weight, cases, choices)
            rows[i] = dict(shape=key, often=often, level=E.min(1).tolist(), signs=E.argmin(1).tolist())
            print(name, seams, "seams", way, mirror, "piece", i, "of", len(shapes), f"{often:g} a corner,", net.n, "corners:", np.round(E.min(1), 6).tolist(), flush=True)
        save(save_as, dict(cases=cases, rows=rows))
    elif what == "map":
        last, PIECES = int(arg[0]), dict(kelvin=pieces(int(arg[0])), ports=pieces_of_ports(int(arg[0])))
        for net in PIECES:
            for x in (3., 6.):
                for most in (1, 8):
                    for way, mirror in (("--", 1), ("++", 1), ("++", -1), ("+-", 1), ("+-", -1)):
                        for closed, open_ in ((0., np.inf), (0., 12.), (0., 24.), (0., 36.), (0., 48.), (0., 72.), (6., np.inf), (6., 24.), (6., 48.), (6., 96.), (0., 0.), (.1, .1)):
                            got = endless(net, most, way, mirror, (x, closed, open_), last)
                            if len(got) > 1:
                                print(net, f"price {x:g}, {way} {mirror:+d}, at most {most} open, closed {closed:g}, open {open_:g}:", np.round(got, 5).tolist(), flush=True)
    elif what == "rim":
        PIECES = dict(kelvin=pieces(4), ports=pieces_of_ports(4))
        for net, (price, closed, costs), (most, last), mirror in itertools.product(PIECES, ((3., 0., (12., 24.)), (3., 6., (24., 48.)), (6., 0., (36., 72.))), ((1, 3), (8, 3), (1, 4)), (1, -1)):
            got = rim(net, price, closed, most, mirror, costs, last)
            if got:
                print(f"{net}, price {price:g}, closed {closed:g}, up to {last} seams, at most {most} open, positrons {mirror:+d}: sharing wins", "; ".join(
                    f"at {o:g} " + ", ".join(f"{x:.4f}" for x in w) for o, w in zip(costs, got["wins"])), f"against a lead of {got['lead']:.4f}: level at {got['level_at']:.1f} pairs", flush=True)
    elif what == "closed":
        most, way, mirror, weight, part, of = int(rest[0]), rest[1], int(rest[2]), float(rest[3]), int(rest[4]), int(rest[5])
        net = NETS[name]()
        choices = list(net.choices())[part::of]
        E = many(net, way, most, mirror, weight, cases, choices) / net.n
        for c, e in zip(cases, E):
            print(name, way, mirror, f"price {c[0]:g}, closed {c[1]:g}, open {c[2]:g}: lowest {e.min():.5f} with ring signs {choices[int(e.argmin())]}, of {len(choices)}", flush=True)
        save(save_as, dict(cases=cases, signs=choices, level=E.tolist()))
    elif what == "electron":
        most, way, mirror, weight, more, signs = int(rest[0]), rest[1], int(rest[2]), float(rest[3]), int(rest[4]), rest[5]
        net = NETS[name]()
        signs = (1,) * len(net.seams) if signs == "all" else tuple(1 if x == "+" else -1 for x in signs)
        E = [many(net, way, most, mirror, weight, cases, [signs], more=k)[:, 0] for k in (0, more)]
        for c, a, b in zip(cases, *E):
            print(name, way, mirror, f"price {c[0]:g}, closed {c[1]:g}, open {c[2]:g}: vacuum {a / net.n:.5f} a corner, {more} electron(s) more cost {b - a:.5f}", flush=True)
        save(save_as, dict(cases=cases, vacuum=E[0].tolist(), more=E[1].tolist()))
    elif what == "inside":
        V = [np.cos(np.pi / 3) * np.eye(2) - 1j * np.sin(np.pi / 3) * np.tensordot(v, SIGMA, 1) for v in FOUR]                # a third of a turn about each seam
        A = [V[0].conj().T @ v for v in V]                                                          # each port seen from the first one
        print("ports 2, 3, 4 seen from port 1: two in the other order add up to", max(abs(a @ b + b @ a).max() for a, b in itertools.combinations(A[1:], 2)))
        axes = np.array([[np.trace(1j * a @ x).real / 2 for x in SIGMA] for a in A[1:]])
        print("their axes against each other:", np.round(axes @ axes.T, 12).tolist())
        trades = [(A[j].conj().T @ A[k] @ A[i].conj().T @ A[j] @ A[k].conj().T @ A[i]) for i, j, k in itertools.permutations(range(4), 3)]
        print("a trade by any three ports counts -1, off by at most", max(abs(t + np.eye(2)).max() for t in trades))
        swaps = {}                                      # turns of the corner that swap its ports: what they do to the two states, up to a phase
        for g in itertools.permutations(range(4)):
            if sum(g[i] > g[j] for i, j in itertools.combinations(range(4), 2)) % 2 == 0:
                rows = np.concatenate([np.kron(np.eye(2), V[i].T) - np.kron(V[g[i]], np.eye(2)) for i in range(4)])            # R V_i = V_g(i) R
                w, v = np.linalg.eigh(rows.conj().T @ rows)
                R = v[:, 0].reshape(2, 2) * np.sqrt(2)
                swaps[g] = (w[0], w[1], R)
        print(f"turns of the corner: {len(swaps)}, each is one thing done to the two states, off by at most {max(x[0] for x in swaps.values()):.1e}, the next best by {min(x[1] for x in swaps.values()):.2f}")
        a, b = swaps[1, 0, 3, 2][2], swaps[2, 3, 0, 1][2]
        print("two of its half turns, one after the other and in the other order, differ by", np.round(np.trace(a @ b @ np.linalg.inv(a) @ np.linalg.inv(b)) / 2, 12))
    elif what == "known":
        rng = np.random.default_rng(1571)
        net = NETS["wall"]()
        step, pair, price = rng.uniform(.5, 1, 3), rng.uniform(.7, 1.3, 3), rng.uniform(1.5, 3, 3)
        flip, share, other = (Corners(net, way, 0, step=step, pair=pair, mirror=m) for way, m in (("--", 1), ("++", 1), ("++", -1)))
        old = Ends(net, "halves", turned=False)
        for s in net.choices():
            print(f"three corners, ring signs {s}, open pairs barred: all flip against free ends {flip.level(s, price) / 3 - exclude(net, s, step, pair, price)[0]:+.1e}, share against the older "
                  f"script {share.level(s, price) / 3 - old.lowest(s, step, pair, price) / 3:+.1e}, positrons the other way {other.level(s, price) / 3 - old.lowest(s, step, pair, price, -1) / 3:+.1e}", flush=True)
        full = {way: Corners(net, way, 6, step=step, pair=pair) for way in ("--", "++", "+-")}
        for closed, open_ in ((0., .7), (.4, 5.)):
            for way, deg in (("--", 120.), ("+-", 0.)):
                new = min(full[way].level(s, price, closed, open_) for s in net.choices()) / 3
                print(f"closed pairs cost {closed}, open ones {open_}: {way} {new:.7f}, half units written out, {deg:g} degrees, {written_out(net, step, pair, price, closed, open_, deg) / 3:.7f}", flush=True)
        askew = np.linalg.qr(rng.normal(size=(3, 3)))[0]
        askew *= np.linalg.det(askew)
        turned = Net(net.n, net.seams, [askew @ np.array(v) for v in net.way])
        for way in ("--", "++"):
            other = Corners(turned, way, 6, step=step, pair=pair)
            print(f"{way}, the net turned against up and down: levels move by at most {max(abs(other.level(s, price, .1, 1.) - full[way].level(s, price, .1, 1.)) for s in net.choices()):.1e}", flush=True)
    elif what == "hand":
        rows, arms = [], int(arg[0])
        net = star(arms)
        table = {(way, most): Corners(net, way, most) for way in ("--", "++", "+-", "-+") for most in (0, 2 if arms < 4 else 1)}
        for x in map(float, arg[1:]):
            for closed, open_ in ((0., np.inf), (0., 0.), (0., 8 * x), (4 * x, 4 * x), (4 * x, 20 * x)):
                E = {way: t.level((1,) * arms, np.full(net.n, x), closed, 0. if most == 0 else open_) for (way, most), t in table.items() if (most == 0) == np.isinf(open_)}
                many = arms * (arms - 1) / 2                    # two seams that meet, so many times
                rows.append(dict(arms=arms, price=x, closed=closed, open=open_, got={k: (v - E["--"]) / many * x ** 3 for k, v in E.items()},
                                 hand={k: (by_hand(k, x, closed, open_) - by_hand("--", x, closed, open_)) * x ** 3 for k in E}))
                print(f"{arms} seams, price {x:g}, closed {closed:g}, open {open_:g}: above all flip, for each two seams, times price cubed:",
                      ", ".join(f"{k} {rows[-1]['got'][k]:+.4f} (hand {rows[-1]['hand'][k]:+.4f})" for k in ("++", "+-", "-+")), flush=True)
        save(f"pair_hand_{arms}.json", rows)
