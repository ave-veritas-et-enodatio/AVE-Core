"""Grant's flip rule and the 90 degrees at a corner of a foam (26 December 2026, no line fixed beforehand)

Usage: co_flip.py rule four|ports4       one row of switches at each corner, against ends that exclude each other everywhere
       co_flip.py gearing                in by one seam and out by another: how far that turns a corner, and about which axis
       co_flip.py loops                  at which angle do the ring moves round all walls have definite signs at once?
       co_flip.py walls                  the same asked of whole walls: one axis for each wall, three different ones round each seam
       co_flip.py nohand                 a corner that is its own mirror image and clicks cleanly: half a unit with two states, one round, one that points
Question 157c, corners that come home after one full turn beside corners that need two: which vacuum lies lower?
       co_flip.py kinds four|whole step price own [so many ...]     so many corners of the first kind, the lowest over all footprint signs (Q2400 to Q2403);
                                                                    own: -1 or +1, what two different ends do at one corner, see co_angle.py
       co_flip.py drawn draw                                        four corners, uneven seams, all sixteen patterns (Q2404)
Question 157d, the flip rule as a plain gate: a bit at each corner that turns over with every minus of the rule, and counts a plus or a minus for it:
       co_flip.py gate four|ports4|whole step price [so many ...]   so many corners whose bit counts a plus (Q2405, Q2406)
       co_flip.py gate drawn draw                                   four corners, uneven seams, all sixteen patterns (Q2407)
Question 157e, what a crossing counts beside that: a further word "plain" at the end, a crossing counts nothing, as if it left no half units behind;
       "other", a positron steps with the other sign (Q2408 to Q2410 are the runs with "plain")
The rule: each corner has eight switches, its four seams (lit or dark) and the four states an end can be in (electron or positron, up or down). An even
number of them is on. A crossing flips two at each of its two corners, its seam and its state, and counts a minus for every switch that is on and stands
between the two in the row. Put otherwise: flip one, and all the others change their sign. Nothing else is at the corner. But a crossing also counts a
quarter of a cycle, forward one way over the seam and back the other way: the mark of a footprint of two half units, which has a front and a back.
Unit: a pair. One kind of particle and its opposite.
"""
import itertools
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg

from co_angle import NETS, Turning, ports
from co_common import FOAMS, net as foam, save
from co_settle import FOUR, SIGMA, even, exclude, kelvin, lowest


# ---------------------------------------------------------------- the rule, taken at its word

class Row:
    """All states with so many electrons more than positrons: which switches are on. The bits: four ends at each corner, then the seams.
    rule: all switches in one row; seams: only the seams count; none: plain flips. Or three signs, as in co_signs.py: whether the seams count, the other
    end of the same charge, the ends of the other charge. One rule, or one for each corner.
    plain: a crossing counts nothing beside that, else a quarter of a cycle. mirror -1: a positron steps with the other sign."""

    def __init__(self, net, step, pair, price, more=0, rule="all", kind=np.complex128, plain=False, mirror=1):
        n, S = net.n, len(net.seams)
        self.n, self.kind = n, kind
        rule = [dict(all="---", seams="-++", none="+++").get(r, r) for r in ([rule] * n if isinstance(rule, str) else rule)]
        at = [[e for e, x in enumerate(net.seams) if a in x] for a in range(n)]
        ends = np.arange(1 << 4 * n, dtype=np.int64)
        ends = ends[sum((1 if s < 2 else -1) * (ends >> 4 * a + s & 1) for a in range(n) for s in range(4)) == more]
        lit = np.arange(1 << S, dtype=np.int64)
        odd = lambda x, bits: sum(x >> k & 1 for k in bits) % 2
        need = sum(odd(ends, [4 * a + s for s in range(4)]) << a for a in range(n))         # corners with an odd number of ends have an odd number of lit seams
        have = sum(odd(lit, at[a]) << a for a in range(n))
        self.states = st = np.sort(np.concatenate([(ends[need == k][:, None] | lit[have == k][None] << 4 * n).ravel() for k in np.unique(have)]))
        self.still = sum(price[a] * sum(st >> 4 * a + s & 1 for s in range(4)) for a in range(n)).astype(np.float32 if kind == np.complex64 else float)
        self.over = []
        for e, (a, b) in enumerate(net.seams if len(st) else ()):
            r, c, v = [], [], []

            def crossing(p, q, before, amp):
                """State p[1] at corner p[0] and state q[1] at corner q[0] go or come; before: on or off, as they are at first. And the way back."""
                i = np.flatnonzero((st >> 4 * p[0] + p[1] & 1 == before[0]) & (st >> 4 * q[0] + q[1] & 1 == before[1])).astype(np.int32)
                x, minus = st[i], np.zeros(len(i), np.int8)
                for k, s in (p, q):
                    if rule[k][0] == "-":
                        for f in at[k][:at[k].index(e)]:
                            minus ^= (x >> 4 * n + f & 1).astype(np.int8)
                    for u in range(s + 1, 4):
                        if rule[k][1 if u // 2 == s // 2 else 2] == "-":
                            minus ^= (x >> 4 * k + u & 1).astype(np.int8)
                j = np.searchsorted(st, x ^ (1 << 4 * p[0] + p[1] | 1 << 4 * q[0] + q[1] | 1 << 4 * n + e)).astype(np.int32)
                val = (amp * (1 - 2. * minus)).astype(kind)
                r.extend([j, i]), c.extend([i, j]), v.extend([val, val.conj()])
            for s in range(4):
                crossing((a, s), (b, s), (1, 0), (1 if plain else 1j) * (1 if s < 2 else mirror) * step[e])
            for i, j, way in ((a, b, 1), (b, a, -1)):
                for k, l in itertools.product((0, 1), repeat=2):
                    if abs(net.turn[e][k, l]) > 1e-12:
                        crossing((i, k), (j, 2 + l), (0, 0), (way if plain else -1j) * pair[e] * net.turn[e][k, l])      # either way a pair looks alike from both ends of the seam
            self.over.append(sp.csr_matrix((np.concatenate(v), (np.concatenate(r), np.concatenate(c))), shape=(len(st),) * 2))

    def lowest(self):
        return lowest(self, self.still, self.kind) / self.n

    shape = property(lambda self: (len(self.states),) * 2)

    def __matmul__(self, psi):
        return sum(H @ psi for H in self.over)


def switches(net, step, pair, price, more, rule, many=6):
    """The lowest levels with so many electrons more than positrons."""
    row = Row(net, step, pair, price, more, rule)
    if not len(row.states):
        return np.array([]), 0
    H = sum(row.over) + sp.diags(row.still)
    assert abs(H - H.getH()).max() < 1e-12
    return np.sort(sp.linalg.eigsh(H, k=many, which="SA", tol=1e-9)[0]), len(row.states)


def free(net, step, pair, price, more, many=6):
    """The same levels for ends that exclude each other wherever they stand, over all sets of ring signs."""
    n, out = net.n, []
    for s in net.choices():
        h = np.diag(np.r_[np.repeat(price, 2), -np.repeat(price, 2)]).astype(complex)
        for e, (a, b) in enumerate(net.seams):
            for f, t in ((0, -step[e]), (2 * n, step[e])):
                for i, j in ((a, b), (b, a)):
                    h[f + 2 * j:f + 2 * j + 2, f + 2 * i:f + 2 * i + 2] += t * s[e] * np.eye(2)
            for i, j, sign in ((a, b, 1), (b, a, -1)):
                x = sign * s[e] * pair[e] * net.turn[e]
                h[2 * i:2 * i + 2, 2 * n + 2 * j:2 * n + 2 * j + 2] += x
                h[2 * n + 2 * j:2 * n + 2 * j + 2, 2 * i:2 * i + 2] += x.conj().T
        w, m = np.linalg.eigvalsh(h), 2 * n + more      # so many of the 4 n places are filled
        ground = w[:m].sum() + 2 * np.sum(price)
        above = [w[j] - w[i] for i, j in itertools.product(range(max(0, m - 5), m), range(m, min(4 * n, m + 5)))]
        two = [w[j] + w[l] - w[i] - w[k] for (i, k), (j, l) in itertools.product(itertools.combinations(range(max(0, m - 4), m), 2), itertools.combinations(range(m, min(4 * n, m + 4)), 2))]
        out += [ground] + [ground + x for x in above + two]
    return np.sort(out)[:many]


# ---------------------------------------------------------------- the turns

def turn(v, angle):
    return np.cos(angle / 2) * np.eye(2) - 1j * np.sin(angle / 2) * np.tensordot(np.asarray(v, float), SIGMA, 1)


def read(m):
    """Which turn is this? Angle from 0 to 360 degrees and axis."""
    c, s = np.trace(m).real / 2, np.array([(1j * np.trace(x @ m)).real / 2 for x in SIGMA])
    a = 2 * np.arctan2(np.linalg.norm(s), c)
    return float(np.degrees(a)), (s / np.linalg.norm(s) if np.linalg.norm(s) > 1e-9 else s)


def rings(net):
    """Round each wall: corner -> (the seam it comes by, the seam it leaves by), as ways out of that corner."""
    out = []
    for w in net.walls:
        here, e, d = {}, *w[-1]
        for f, g in w:
            c = net.seams[f][0 if g > 0 else 1]
            way = [net.tips[x][0] if net.seams[x][0] == c and first else -net.tips[x][1] for x, first in ((e, d < 0), (f, g > 0))]
            assert c not in here
            here[c], e, d = way, f, g
        out.append(here)
    return out


def misfit(walls, angle):
    """Two ring moves in one order and in the other: the largest difference over all pairs of walls. Nought: all have definite signs at once."""
    worst = 0.
    done = [{c: turn(g, angle).conj().T @ turn(e, angle) for c, (e, g) in w.items()} for w in walls]
    for p, q in itertools.combinations(done, 2):
        one = two = np.eye(1)
        for c in p.keys() & q.keys():
            one, two = np.kron(one, p[c] @ q[c]), np.kron(two, q[c] @ p[c])
        worst = max(worst, float(np.linalg.norm(one - two, 2)))
    return worst


def whole_walls(x):
    """One axis of three for each wall, the same at all its corners, three different ones round each seam. At a corner opposite walls then share theirs."""
    at = [{} for _ in range(x.n)]
    round_seam = [[] for _ in range(x.nw)]
    for w, ring in enumerate(x.rings):
        for (c, e), (_, before) in zip(ring, ring[-1:] + ring[:-1]):
            at[c][frozenset((e, before))] = w
            round_seam[e].append(w)
    head = list(range(x.ns))

    def top(w):
        while head[w] != w:
            w = head[w]
        return w
    for c in range(x.n):
        seams = {e for k in at[c] for e in k}
        for k, w in at[c].items():
            head[top(w)] = top(at[c][frozenset(seams - k)])
    clash = sum(len({top(w) for w in r}) < 3 for r in round_seam)
    groups = sorted({top(w) for w in range(x.ns)})
    if clash == 0:                                      # groups that meet at a seam differ: give out three axes
        meet = {frozenset(p) for r in round_seam for p in itertools.combinations({top(w) for w in r}, 2)}
        clash = 0 if any(all(len({got[g] for g in p}) == 2 for p in meet) for got in (dict(zip(groups, k)) for k in itertools.product(range(3), repeat=len(groups)))) else -1
    return dict(walls=x.ns, odd=sum(len(r) % 2 for r in x.rings), groups=len(groups), seams=x.nw, clash=clash)


def same(net, s, home):
    """One name for all footprint signs that give the same levels if the corners in home come home after one full turn and the others after two.
    There two signs can be turned over at once, so that of all seams that touch such a corner only the product counts. At any corner all signs at once."""
    among = [e for e, x in enumerate(net.seams) if set(x) <= set(home)]
    rest = [e for e in range(len(net.seams)) if e not in among]
    three = all(sum(c in x for x in net.seams) < 4 for c in range(net.n) if c not in home)      # a fourth direction is free there, and then not even the product counts
    out = []
    for flip in itertools.product((1, -1), repeat=len(home)):
        f = np.ones(net.n, int)
        f[list(home)] = flip
        t = [s[e] * f[a] * f[b] for e, (a, b) in enumerate(net.seams)]
        out.append((tuple(int(t[e]) for e in among), 1 if three or not rest else int(np.prod([t[e] for e in rest]))))
    return min(out)


def mixed(table, home, step, pair, price):
    """The levels with these corners of the first kind, one for each set of footprint signs that differs."""
    net, got, angle = table.net, {}, np.full(table.net.n, 120.)
    angle[list(home)] = 0
    for s in net.choices():
        name = same(net, s, home)
        if name not in got:
            table.ready(s, step, pair, price)
            got[name] = table.level(angle)
    return sorted(got.values())


if __name__ == "__main__":
    what, arg = sys.argv[1], [a for a in sys.argv[2:] if a not in ("plain", "other")]
    rows, foot = [], dict(plain="plain" in sys.argv, mirror=-1 if "other" in sys.argv else 1)
    said = (", a crossing counts nothing beside that" if foot["plain"] else "") + (", positrons step with the other sign" if foot["mirror"] < 0 else "")
    if what == "rule":
        net, rng = NETS[arg[0]](), np.random.default_rng(1726)
        S = len(net.seams)
        step, pair, price = .75 * rng.uniform(.7, 1.3, S), rng.uniform(.7, 1.3, S), rng.uniform(1.5, 2.6, net.n)
        for rule, more in itertools.product(("all", "seams", "none"), (0, 2, 4)):
            E, many = switches(net, step, pair, price, more, rule)
            want = free(net, step, pair, price, more)
            rows.append(dict(rule=rule, more=more, states=many, levels=E, exclude=want))
            print(f"{arg[0]}, {more} electrons more, {many} states, switches that count: {rule}:", np.round(E, 6), "; ends that exclude:", np.round(want, 6), f"; apart {max(abs(E - want)):.0e}", flush=True)
    elif what == "gearing":
        for x in (30, 60, 90, 110, 120, 130, 150, 180):
            got = {(i, j): read(turn(FOUR[j], np.radians(x)).conj().T @ turn(FOUR[i], np.radians(x))) for i, j in itertools.permutations(range(4), 2)}
            axes = np.array([got[p][1] for p in ((0, 1), (0, 2), (0, 3))])
            rows.append(dict(angle=x, turned=[got[p][0] for p in sorted(got)], axes=axes))
            print(f"{x} degrees for each crossing: in by one seam and out by another turns the corner by {min(rows[-1]['turned']):.2f} to {max(rows[-1]['turned']):.2f} degrees; between two such axes",
                  sorted({round(float(np.degrees(np.arccos(np.clip(abs(axes[i] @ axes[j]), 0, 1)))), 1) for i, j in ((0, 1), (0, 2), (1, 2))}), "degrees", flush=True)
        a, b = (turn(FOUR[j], 2 * np.pi / 3).conj().T @ turn(FOUR[0], 2 * np.pi / 3) for j in (1, 2))
        rows.append(dict(other_order=read(np.linalg.inv(b @ a) @ a @ b)[0], wall_and_axis=float(np.degrees(np.arccos(abs(read(a)[1] @ np.cross(FOUR[0], FOUR[1]) / np.linalg.norm(np.cross(FOUR[0], FOUR[1]))))))))
        print(f"two of them in the other order: {rows[-1]['other_order']:.1f} degrees apart; the axis stands {rows[-1]['wall_and_axis']:.1f} degrees off the wall's own")
    elif what == "nohand":
        round_, points, spin = np.kron(SIGMA[0], np.eye(2)), [np.kron(SIGMA[1], s) for s in SIGMA], np.kron(np.eye(2), 1j * SIGMA[1])
        push = lambda v: round_ / 2 + np.sqrt(3) / 2 * np.tensordot(v, points, 1)                               # a crossing along v
        G, same = [push(v) for v in FOUR], lambda a, b: float(np.abs(a - b).max())
        rows.append(dict(swapped=max(same(a @ b, -b @ a) for a, b in itertools.combinations(G, 2)), twice=max(same(g @ g, np.eye(4)) for g in G),
                         mirror=max(same(round_ @ g @ round_, push(-v)) for v, g in zip(FOUR, G)), backward=max(same(spin @ g.conj() @ np.linalg.inv(spin), g) for g in G),
                         third=max(same(g[2:, :2], turn(-v, 2 * np.pi / 3)) for v, g in zip(FOUR, G))))
        print("half round, root three quarters pushed along the seam: two crossings in the other order count a minus, off by", rows[0]["swapped"], "; the same one twice is nothing,", rows[0]["twice"],
              "; the mirror image is the crossing the other way,", rows[0]["mirror"], "; time run backward changes nothing,", rows[0]["backward"], "; from the one hand to the other it is a third of a turn,", rows[0]["third"])
    elif what == "loops":
        for name, net in (("kelvin", kelvin()), ("ports", ports(8))):
            walls = rings(net)
            got = {x: misfit(walls, np.radians(x)) for x in [*range(0, 361), 109.4712206]}
            rows.append(dict(net=name, walls=len(walls), misfit=got))
            print(name, len(walls), "walls or rings; all fit together at", [x for x, y in got.items() if y < 1e-9], "degrees; near by:", {x: round(got[x], 3) for x in (1, 60, 109.4712206, 119, 121, 180)}, flush=True)
    elif what == "walls":
        for which, voxels in [("kelvin", 16), *((w, 54) for w in FOAMS[1:])]:
            rows.append(dict(foam=which, voxels=voxels, **whole_walls(foam(which, voxels))))
            x = rows[-1]
            print(f"{which}, {voxels} voxels, {x['walls']} walls, {x['odd']} with an odd number of sides:", "three axes are enough" if x["clash"] == 0 else f"it can't be done, {x['clash']} of {x['seams']} seams have two walls that would have to share one", flush=True)
    elif what == "kinds":
        net, t, x, own = NETS[arg[0]](), float(arg[1]), float(arg[2]), int(arg[3])
        step, pair, _ = even(net, t)
        price, table = np.full(net.n, x), Turning(net, own)
        best = min(exclude(net, s, step, pair, price)[0] for s in net.choices())
        for k in map(int, arg[4:]) if arg[4:] else range(net.n + 1):
            got = mixed(table, tuple(range(k)), step, pair, price)
            rows.append(dict(piece=arg[0], step=t, price=x, own=own, one_turn=k, levels=got, exclude=float(best)))
            print(f"{arg[0]}, step {t:g}, price {x:g}, two at one corner {own:+d}: {k} corners of {net.n} come home after one full turn, the others after two: lowest {got[0]:.4f} of {len(got)} sets of signs (up to {got[-1]:.4f});",
                  f"ends that exclude {best:.4f}", flush=True)
    elif what == "drawn":
        net, rng = NETS["four"](), np.random.default_rng([157, 24, int(arg[0])])
        step, pair = .75 * rng.uniform(.7, 1.3, 6), rng.uniform(.7, 1.3, 6)
        price, table = rng.uniform(1.8, 2.7, 4), Turning(net, -1)
        for home in (h for k in range(5) for h in itertools.combinations(range(4), k)):
            rows.append(dict(home=home, level=mixed(table, home, step, pair, price)[0]))
            print(f"draw {arg[0]}, corners that come home after one full turn: {home or 'none'}: {rows[-1]['level']:.4f}", flush=True)
    elif what == "gate" and arg[0] == "drawn":
        net, rng = NETS["four"](), np.random.default_rng([157, 24, int(arg[1])])
        step, pair = .75 * rng.uniform(.7, 1.3, 6), rng.uniform(.7, 1.3, 6)
        price = rng.uniform(1.8, 2.7, 4)
        for home in (h for k in range(5) for h in itertools.combinations(range(4), k)):
            rows.append(dict(home=home, level=Row(net, step, pair, price, rule=["none" if c in home else "all" for c in range(4)], **foot).lowest(), **foot))
            print(f"gate, draw {arg[1]}{said}, corners whose bit counts a plus: {home or 'none'}: {rows[-1]['level']:.4f}", flush=True)
    elif what == "gate":
        net, t, x = NETS[arg[0]](), float(arg[1]), float(arg[2])
        step, pair, _ = even(net, t)
        best = min(exclude(net, s, step, pair, np.full(net.n, x))[0] for s in net.choices())
        for k in map(int, arg[3:]) if arg[3:] else range(net.n + 1):
            row = Row(net, step, pair, np.full(net.n, x), rule=["none"] * k + ["all"] * (net.n - k), kind=np.complex64 if net.n > 4 else np.complex128, **foot)
            rows.append(dict(piece=arg[0], step=t, price=x, **foot, plus=k, states=len(row.states), level=row.lowest(), exclude=float(best)))
            print(f"gate on {arg[0]}, step {t:g}, price {x:g}{said}: the bit counts a plus at {k} corners of {net.n}, a minus at the others: {rows[-1]['level']:.4f} ({len(row.states)} states); ends that exclude {best:.4f}", flush=True)
            del row
    save(f"flip_{'_'.join(sys.argv[1:])}.json", rows)
