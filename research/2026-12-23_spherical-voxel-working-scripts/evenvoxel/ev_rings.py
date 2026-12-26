"""Which ring signs does the sea of one light electron choose? (Q2146 to Q2148)

Usage: ev_rings.py repeats <alike|area> <steps> <cell>               every pattern that repeats after one or two voxels of Kelvin's foam
            cell    one, or three digits: which ways lead from one voxel of a pair to the other. Of the seven, 111 pairs the voxels of a cube up,
                    and the other six are one and the same but for a turn of the foam
       ev_rings.py cells <net> <alike|area> <steps> <cell>          the same for any net, with cells of two voxels (which hold those of one)
       ev_rings.py search <net> <foam> <size> <alike|area> <steps> <starts> [seed]
            net     walls (voxels and their walls), seams (corners and their seams, the half unit alone), along (the same, the charge going along);
                    ends, apart (added after: the same with the charges of a pair elsewhere, see there)
            foam    kelvin, or a number for a foam without order;  size: voxels in the box (16, 54)
A pattern is a sign for each link. Only rings count: a sheet of links turned over right round the box, or all links of one place, change none. (The sheet does shift the waves of the
box, and so its level by a little, the less the larger the box.)
The level of the sea bends down in each link's sign, taken as a number between -1 and +1. So it lies under each flat piece that touches it, and
turning over all links whose slope asks for it can only bring it down: each chance start slides down that way until no slope asks for more. Then
links are turned over one at a time, worked in full, until none brings it lower (along: many at once that don't touch, from what each brings). All energies in pairs on the mean link, for the whole box.
"""
import itertools
import sys

import numpy as np

from ev_common import SIGMA, Sea, foam, save


# ---------------------------------------------------------------- nets

class Walls(Sea):
    def __init__(self, which, size, by_area, r, mesh=2):
        super().__init__(foam(which, max(2, round((size / 2) ** (1 / 3)))), by_area, r, mesh)
        self.size = self.n
        d1 = self.f.d1.tocsr()
        self.rings = [d1.indices[d1.indptr[s]:d1.indptr[s + 1]] for s in range(self.f.ns)]
        self.price = self.light_price()

    def both(self, E, u):
        return self.level(E, u), self.pull(E, u)


class Seams(Sea):
    """Larger tables, so the sums go by the squares of the levels, which is three times as quick. Half of the waves will do for the search."""

    def __init__(self, which, size, by_area, r, mesh=2):
        from co_common import net
        x = net(which, size)
        super().__init__(x, False, r, mesh)
        self.size = x.nv
        self.rings = [np.array([e for _, e in ring]) for ring in x.rings]
        self.price, self.places = 4 * r, self.n
        self.phase = self.phase[:2]

    def level(self, E, u=None):
        u = np.ones(self.nw) if u is None else u
        out = []
        for ph in self.phase:
            q = self.table(E, u, ph)
            out.append(np.sqrt(np.maximum(np.linalg.eigvalsh(q.conj().T @ q), 0)).sum())
        return 2 * self.places * E - np.mean(out)

    def ways(self, ph):
        """For each move over a link its share in the table: from, to, link, step and pair; the way back is step less pair, adjoint."""
        x = ph[:, None, None]
        return self.i, self.j, np.arange(self.nw), -self.ratio * x * np.eye(2), x * self.turn

    def both(self, E, u):
        """Level and slopes from one sum."""
        out, level, n = np.zeros(self.nw), 0., self.places
        for ph in self.phase:
            q = self.table(E, u, ph)
            v, V = np.linalg.eigh(q.conj().T @ q)
            level += np.sqrt(np.maximum(v, 0)).sum() / len(self.phase)
            g = (q @ (V / np.sqrt(v)) @ V.conj().T).conj().reshape(n, 2, n, 2)             # what is left of the table if all its levels are made one
            i, j, e, step, pair = self.ways(ph)
            d = np.einsum("wab,wab->w", g[j, :, i], step + pair).real + np.einsum("wab,wab->w", g[i, :, j], (step - pair).conj().transpose(0, 2, 1)).real
            out -= np.bincount(e, d, self.nw) / len(self.phase)
        return 2 * n * E - level, out

    def pull(self, E, u):
        return self.both(E, u)[1]

    def singles(self, E, u, some, nodes=20):
        """The level, and what it costs to turn over each of some links alone, all from one sum: the change of the sum of all levels as an
        integral over frequencies, for which only the few places round the link count."""
        level, cost = zip(*(self.singles_of(E, u, some, nodes, ph) for ph in self.phase))
        return np.mean(level), np.mean(cost, axis=0)

    def singles_of(self, E, u, some, nodes, ph):
        n, out = self.places, np.zeros(len(some))
        q = self.table(E, u, ph)
        v, V = np.linalg.eigh(q.conj().T @ q)
        v = np.maximum(v, 1e-14)
        W = q @ (V / np.sqrt(v))
        x, w = np.polynomial.legendre.leggauss(nodes)
        a = np.pi / 4 * (x + 1)
        om, dom = 1.5 * np.tan(a), np.pi / 4 * w * 1.5 / np.cos(a) ** 2
        f = 1 / (om[:, None] ** 2 + v)
        i, j, e, step, pair = self.ways(ph)
        for k, link in enumerate(some):
            m = np.flatnonzero(e == link)
            at = np.unique(np.r_[i[m], j[m]])
            z, where = len(at), {p: o for o, p in enumerate(at)}
            d = np.zeros((z, 2, z, 2), complex)
            for o in m:
                d[where[j[o]], :, where[i[o]]] += step[o] + pair[o]
                d[where[i[o]], :, where[j[o]]] += (step[o] - pair[o]).conj().T
            d = -2 * u[link] * d.reshape(2 * z, 2 * z)
            rows = (2 * at[:, None] + np.arange(2)).ravel()
            Vs, Ws = V[rows], W[rows]
            xx = -1j * om[:, None, None] * ((Vs[None] * f[:, None]) @ Vs.conj().T)
            yy = -1j * om[:, None, None] * ((Ws[None] * f[:, None]) @ Ws.conj().T)
            xy = -(Vs[None] * (f * np.sqrt(v))[:, None]) @ Ws.conj().T
            yx = -(Ws[None] * (f * np.sqrt(v))[:, None]) @ Vs.conj().T
            one = np.eye(2 * z)
            top, low = np.concatenate([one - xy @ d, -xx @ d.conj().T], 2), np.concatenate([-yy @ d, one - yx @ d.conj().T], 2)
            out[k] = -(dom * np.log(np.abs(np.linalg.det(np.concatenate([top, low], 1))))).sum() / np.pi
        return 2 * n * E - np.sqrt(v).sum(), out


class Along(Seams):
    """The electron along the seams: its half at a corner, its charge in one of the four voxels there. When the half steps along a seam the charge
    ends in any of the three voxels round that seam alike; a pair is made with both charges in one voxel (corners/co_electron.py, `along`)."""

    one, two, end, own = 1., 0., 0., 0.                             # a pair with both charges in one voxel, in two round its seam, with one at the seam's end; the charge's own step

    def __init__(self, which, size, by_area, r, mesh=2):
        super().__init__(which, size, by_area, r, mesh)
        from co_electron import seam_voxels
        x, sv = self.f, seam_voxels(self.f)
        place = {(int(v), c): i for i, (c, v) in enumerate((c, v) for c in range(x.n) for v in x.foam.voxels[c])}
        self.places = len(place)
        moves = [(place[u, a], place[v, b], e, 1., self.one if u == v else self.two) for e, (a, b) in enumerate(x.ends) for u in sv[e] for v in sv[e]]
        if self.end:
            off = lambda c, e: next(int(v) for v in x.foam.voxels[c] if int(v) not in sv[e])                # the voxel at the seam's end
            moves += [(place[off(a, e), a], place[v, b], e, 0., self.end) for e, (a, b) in enumerate(x.ends) for v in sv[e]]
            moves += [(place[u, a], place[off(b, e), b], e, 0., self.end) for e, (a, b) in enumerate(x.ends) for u in sv[e]]
        self.moves, self.steps, self.pairs = np.array([m[:3] for m in moves]), *np.array([m[3:] for m in moves]).T
        self.price = self.light(r)
        corner = np.array([c for _, c in place])
        self.round = np.kron((corner[:, None] == corner) & ~np.eye(len(place), dtype=bool), np.eye(2))

    def light(self, r):
        from co_electron import light_at
        return light_at(0., r, 1.)[0]

    def ways(self, ph):
        i, j, e = self.moves.T
        x = ph[e][:, None, None]
        return i, j, e, -self.ratio / 3 * x * self.steps[:, None, None] * np.eye(2), x * self.pairs[:, None, None] * self.turn[e]

    def table(self, E, u, ph):
        i, j, e, step, pair = self.ways(ph)
        q, n = np.zeros((self.places, 2, self.places, 2), complex), self.places
        x = u[e][:, None, None]
        np.add.at(q, (j, slice(None), i), x * (step + pair))
        np.add.at(q, (i, slice(None), j), x * (step - pair).conj().transpose(0, 2, 1))
        return q.reshape(2 * n, 2 * n) + E * np.eye(2 * n) - (self.own * self.round if self.own else 0)


class Ends(Along):
    """Two thirds of a pair with both charges in one voxel, a third for each way with one charge in the voxel at the seam's end. (Added after: a pair
    with both charges in one voxel is an electron and a positron only if each keeps a label, point C6 of the check of section 9CW. This way and the
    next are its point C7. Their price is 3(r + the charge's own step) on any foam.)"""

    one, end = 2 / 3, 1 / 3

    def light(self, r):
        return 3 * (r + self.own)


class Apart(Ends):
    """No pair with both charges in one voxel: a third for each of the twelve other ways. The charge steps a little by itself at its corner."""

    one, two, end, own = 0., 1 / 3, 1 / 3, .0446


NETS = dict(walls=Walls, seams=Seams, along=Along, ends=Ends, apart=Apart)


# ---------------------------------------------------------------- the search

def wrong(sea, s):
    return int(sum(s[r].prod() < 0 for r in sea.rings))


def slide(sea, s):
    """Down the slopes, all links at once, until none asks to be turned over."""
    at, g = sea.both(sea.price, s)
    for _ in range(200):
        new = np.where(np.abs(g) < 1e-12, s, -np.sign(g))
        lower, g = sea.both(sea.price, new)
        if not lower < at - 1e-10:
            break
        s, at = new, lower
    return s, at


def one_by_one(sea, s, at, first=None):
    """Links turned over singly, the most promising by the slope first, each kept if it brings the level down; ends when none of them does."""
    E = sea.price
    while True:
        order, before = np.argsort(-2 * s * sea.pull(E, s))[:first], at                    # by what turning over adds at the most
        for w in order:
            t = s.copy()
            t[w] = -t[w]
            lower = sea.level(E, t)
            if lower < at - 1e-10:
                s, at = t, lower
        if at == before:
            return s, at
        s, at = slide(sea, s)


def by_sets(sea, s):
    """The same for large tables: what each link brings alone comes from one sum, and as many as don't touch each other are turned over at once,
    fewer if together they bring less than a third of what they promise."""
    E, every = sea.price, np.arange(sea.nw)
    at, c = sea.singles(E, s, every)
    while True:
        chosen, used = [], set()
        for w in np.argsort(c):
            if c[w] > -1e-8:
                break
            if not {sea.i[w], sea.j[w]} & used:
                chosen.append(w)
                used |= {sea.i[w], sea.j[w]}
        while chosen:
            t = s.copy()
            t[chosen] = -t[chosen]
            lower, new = sea.singles(E, t, every)
            if lower < at + c[chosen].sum() / 3:
                break
            chosen = chosen[: len(chosen) // 2]
        if not chosen:
            return s, at
        s, at, c = t, lower, new


def search(net, which, size, by_area, r, starts, seed=0):
    sea = NETS[net](which, size, by_area, r)
    if isinstance(sea, Along):                                                              # large tables: one wave
        sea.phase = sea.phase[:1]
    first = dict(walls=None, seams=40).get(net, 0)                                          # how many links are tried one by one, the likeliest first
    E, n = sea.price, sea.size
    right = np.ones(sea.nw)
    best = sea.level(E, right)
    singles = sea.singles(E, right, range(sea.nw))[1] if net != "walls" else np.array([sea.level(E, np.where(np.arange(sea.nw) == w, -1., 1.)) - best for w in range(sea.nw)])
    print("%s, foam %s, %d voxels, %d places, %d links, %d rings (%s), steps %.3f, price %.4f: level without a wrong ring %.5f a voxel; one link turned over costs %.4f to %.4f" % (
        net, which, n, sea.n, sea.nw, len(sea.rings), "by area" if by_area else "alike", r, E, best / n, singles.min(), singles.max()), flush=True)
    rng = np.random.default_rng(1000 + seed)
    ends, chance = [], []
    for k in range(starts):                                                                 # every second start: all signs at random; else from right, few or many turned over
        s = rng.choice((-1., 1.), sea.nw) if k % 2 else np.where(rng.random(sea.nw) < rng.uniform(.05, .5), -1., 1.)
        if k % 2:
            chance.append((sea.level(E, s) - best) / n)
        s, at = by_sets(sea, s) if isinstance(sea, Along) else one_by_one(sea, *slide(sea, s), first)
        ends.append((at, s))
    level, bad = np.array([(at - best) / n for at, _ in ends]), np.array([wrong(sea, s) for _, s in ends])
    low = int(np.argmin(np.where(bad > 0, level, np.inf))) if (bad > 0).any() else None
    out = dict(net=net, foam=which, voxels=n, places=sea.n, links=sea.nw, rings=len(sea.rings), by_area=by_area, steps=r, price=E, level=best / n, one_link=[singles.min(), singles.max()],
               starts=starts, seed=seed, ends_right=int((bad == 0).sum()), ends_wrong=int((bad > 0).sum()), lowest_wrong=None if low is None else float(level[low]),
               wrong_rings_there=None if low is None else int(bad[low]), right_spread=[float(level[bad == 0].min()), float(level[bad == 0].max())] if (bad == 0).any() else None,
               chance=[float(np.mean(chance)), float(np.min(chance))], all=[(float(x), int(y)) for x, y in zip(level, bad)])
    print("   %d starts: %d end without a wrong ring (%s), %d with some; the lowest of those lies %s; random signs lie %.4f higher a voxel, at least %.4f" % (
        starts, out["ends_right"], "level the same to %.0e" % np.abs(out["right_spread"]).max() if out["right_spread"] else "-", out["ends_wrong"],
        "nowhere" if low is None else "%.4f higher a voxel (%d wrong rings)" % (level[low], bad[low]), *out["chance"]), flush=True)
    return out


# ---------------------------------------------------------------- patterns that repeat

def kelvin_ways():
    """The seven walls that a voxel starts, in units of half the cube's edge, and their strengths alike or by area."""
    ways = [w for w in itertools.product((1, -1), repeat=3) if w[0] > 0] + [(2, 0, 0), (0, 2, 0), (0, 0, 2)]
    f = foam("kelvin", 2)
    corners = np.diff(f.d1.tocsc().indptr)
    mean = {k: f.area[corners == k].mean() / f.area.mean() for k in (4, 6)}
    return np.array(ways), np.array([mean[6]] * 4 + [mean[4]] * 3)


def repeats(by_area, r, cell, mesh=8):
    """Kelvin's foam with cells of one voxel or of two. Levels a voxel, over mesh^3 waves of the zone."""
    ways, area = kelvin_ways()
    t = area if by_area else np.ones(7)
    E = 2 * r * t.sum()
    turn = np.tensordot(ways / np.linalg.norm(ways, axis=1)[:, None], SIGMA, 1)
    base = np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]])                                 # steps that lead from voxel to voxel
    out = []
    for h in [None if cell == "one" else tuple(int(x) for x in cell)]:
        # the two voxels of a cell differ by a step whose count along h is odd
        g = (np.arange(mesh) + .5) / mesh
        k = 2 * np.pi * np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3) @ np.linalg.inv(base).T
        ph = np.exp(-1j * k @ ways.T)                                                        # waves, ways
        steps = np.round(ways @ np.linalg.inv(base)).astype(int)
        if h is None:
            signs = np.array(list(itertools.product((1., -1.), repeat=7)))
            level = np.zeros(len(signs))
            for a in range(len(signs)):
                x = signs[a] * t * ph
                q = (E - 2 * r * x.real.sum(1))[:, None, None] * np.eye(2) + np.einsum("kw,wab->kab", x, turn) - np.einsum("kw,wba->kab", x.conj(), turn.conj())
                level[a] = 2 * E - np.linalg.svd(q, compute_uv=False).sum(1).mean()
            bad = [wrong_cell(ways, None, s) for s in signs]
        else:
            odd = steps @ np.array(h) % 2 == 1                                               # this way leads to the other voxel
            signs = np.array(list(itertools.product((1., -1.), repeat=14)))
            signs = signs[signs[:, np.flatnonzero(odd)[0]] > 0]                               # one voxel turned over all round changes nothing
            level = np.zeros(len(signs))
            half = ph[: len(ph) // 2]
            for a in range(0, len(signs)):
                x0, x1 = signs[a, :7] * t * half, signs[a, 7:] * t * half
                q = np.zeros((len(half), 4, 4), complex)
                q += E * np.eye(4)
                for w in range(7):
                    for v, x in ((0, x0[:, w]), (1, x1[:, w])):
                        to = 1 - v if odd[w] else v
                        fwd = x[:, None, None] * (turn[w] - r * np.eye(2))
                        q[:, 2 * to:2 * to + 2, 2 * v:2 * v + 2] += fwd
                        q[:, 2 * v:2 * v + 2, 2 * to:2 * to + 2] += (x[:, None, None] * (-turn[w] - r * np.eye(2))).conj().transpose(0, 2, 1)
                level[a] = (4 * E - np.linalg.svd(q, compute_uv=False).sum(1).mean()) / 2
            bad = [wrong_cell(ways, odd, s) for s in signs]
        bad = np.array(bad)
        even = level[bad == 0]
        o = np.argsort(level)
        low = [(float(level[i] - even.min()), int(bad[i])) for i in o if bad[i] > 0][:3]
        each = (level - even.min())[bad > 0] * (1 if h is None else 2) / bad[bad > 0]           # what a wrong seam costs in each pattern
        out.append(dict(cell=h, patterns=len(signs), right=int((bad == 0).sum()), level=float(even.min()), spread_of_right=float(np.ptp(even)), lowest_wrong=low, highest=float(level.max() - even.min()), each=[float(each.min()), float(each.max())]))
        print("  cell %-10s %5d patterns, %d without a wrong seam (level %.5f, apart by %.0e); the lowest others lie higher by %s a voxel (wrong seams a cell), the highest by %.3f; a wrong seam costs %.4f to %.4f" % (
            "one voxel" if h is None else h, len(signs), out[-1]["right"], even.min(), out[-1]["spread_of_right"], ", ".join("%.4f (%d)" % x for x in low), out[-1]["highest"], *out[-1]["each"]), flush=True)
    return dict(by_area=by_area, steps=r, price=E, mesh=mesh, cells=out)


def wrong_cell(ways, odd, s):
    """Wrong seams in one cell: three walls whose ways add up to nought, each seam once."""
    if not hasattr(wrong_cell, "threes"):
        full = np.vstack([ways, -ways])
        wrong_cell.threes = [(a, b) for a in range(14) for b in range(14) if a < b and any((full[a] - full[b] == x).all() for x in full)]
    n = 1 if odd is None else 2
    sign = lambda v, a: s[(0 if odd is None else (v if a < 7 else (1 - v if odd[a - 7] else v))) * 7 + a % 7]
    to = lambda v, a: v if odd is None else (1 - v if odd[a % 7] else v)
    full = np.vstack([ways, -ways])
    count = 0
    for v in range(n):
        for a, b in wrong_cell.threes:                                                       # from v over a and over b; the third wall joins the two
            c = next(i for i, x in enumerate(full) if (full[b] - full[a] == x).all())
            count += sign(v, a) * sign(v, b) * sign(to(v, a), c) < 0
    return count // 3


def shifts(sea):
    """Kelvin's foam, 16 voxels: the 16 steps from voxel to voxel, as numbers of the three ways that lead there and as what they do to places and links."""
    f = sea.f
    x = getattr(f, "foam", f)
    side = np.broadcast_to(np.asarray(f.side, float), (3,))
    cube = side[0] / 2
    base = np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]]) * cube / 2
    at = np.array(f.pts)                                                                    # places of a wall net are voxels, of a seam net corners
    key = lambda p: tuple(np.round((np.asarray(p) / side % 1 + 1e-6) % 1 * 48).astype(int) % 48)
    where = {key(p): i for i, p in enumerate(at)}
    assert len(where) == len(at)
    middle = {(key(at[i] + w / 2), tuple(np.round(np.abs(w), 3))): e for e, (i, w) in enumerate(zip(sea.i, f.way))}
    assert len(middle) == sea.nw
    out, seen = [], set()
    for n in itertools.product(range(4), repeat=3):
        step = np.array(n) @ base
        if key(step + at[0]) in seen:
            continue
        seen.add(key(step + at[0]))
        place = np.array([where[key(p + step)] for p in at])
        link = np.array([middle[key(at[i] + w / 2 + step), tuple(np.round(np.abs(w), 3))] for i, w in zip(sea.i, f.way)])
        out.append((np.array(n), step, place, link))
    assert len(out) == 16
    return out


def cells(net, by_area, r, cell):
    """Kelvin's foam: every pattern that repeats after two voxels, worked on a box of 16, wave by wave."""
    sea = NETS[net]("kelvin", 16, by_area, r)
    if isinstance(sea, Along):
        sea.phase = sea.phase[:1]
    E, n = sea.price, sea.size
    h = np.array([int(x) for x in cell])
    some = [x for x in shifts(sea) if x[0] @ h % 2 == 0]
    assert len(some) == 8
    size = getattr(sea, "places", sea.n)
    if isinstance(sea, Along):                                                              # a place is a corner with one of its voxels
        x = sea.f
        pairs = [(int(v), c) for c in range(x.n) for v in x.foam.voxels[c]]
        where, round_ = {p: i for i, p in enumerate(pairs)}, [set() for _ in range(x.nv)]
        for v, c in pairs:
            round_[v].add(c)
        voxel = {frozenset(c): v for v, c in enumerate(round_)}
        moved = [np.array([where[voxel[frozenset(int(pl[c]) for c in round_[v])], int(pl[c])] for v, c in pairs]) for _, _, pl, _ in some]
    else:
        moved = [pl for _, _, pl, _ in some]
    first, group = [], np.full(size, -1)
    for a in range(size):
        if group[a] < 0:
            group[[m[a] for m in moved]] = len(first)
            first.append(a)
    links, orbit = [], np.full(sea.nw, -1)
    for e in range(sea.nw):
        if orbit[e] < 0:
            orbit[[l[e] for _, _, _, l in some]] = len(links)
            links.append(e)
    # the waves of the box that differ on these steps
    back, waves, seen = 2 * np.pi / np.broadcast_to(np.asarray(sea.f.side, float), (3,)), [], set()
    for m in itertools.product(range(4), repeat=3):
        ph = np.array([np.exp(1j * (np.array(m) * back) @ st) for _, st, _, _ in some])
        k = tuple(np.round(ph, 6) + 0.)
        if k not in seen and len(waves) < 8:
            seen.add(k)
            waves.append(ph)
    assert len(waves) == 8 and len(first) == size // 8 and len(links) == sea.nw // 8
    blocks, fixed = [], []
    for ph in sea.phase:
        for w in waves:
            P = np.zeros((size, len(first)), complex)
            for m, z in zip(moved, w):
                P[m[first], np.arange(len(first))] = z / np.sqrt(8)
            P2 = np.kron(P, np.eye(2))
            assert np.allclose(P2.conj().T @ P2, np.eye(2 * len(first)))
            base = sea.table(0., np.zeros(sea.nw), ph)                                      # what no link carries: the charge's own step
            parts = [sea.table(0., (orbit == o).astype(float), ph) - base for o in range(len(links))]
            assert np.allclose(parts[0] @ P2, P2 @ (P2.conj().T @ parts[0] @ P2))            # the wave stays a wave
            blocks.append([P2.conj().T @ q @ P2 for q in parts])
            fixed.append(P2.conj().T @ base @ P2)
    blocks, fixed = np.array(blocks), np.array(fixed)                                       # waves, links, table
    # one link for each place but one can be given a plus by turning places over: a tree
    small = [(group_of(sea, sea.i[e], some, sea.n), group_of(sea, sea.j[e], some, sea.n)) for e in links]
    root, tree = {x: x for ij in small for x in ij}, []

    def top(x):
        while root[x] != x:
            x = root[x]
        return x

    for o, (i, j) in enumerate(small):
        if top(i) != top(j):
            root[top(i)] = top(j)
            tree.append(o)
    rest = [o for o in range(len(links)) if o not in tree]
    signs = np.ones((1 << len(rest), len(links)))
    signs[:, rest] = 1. - 2 * (np.arange(1 << len(rest))[:, None] >> np.arange(len(rest)) & 1)
    d, level = blocks.shape[-1], np.zeros(len(signs))
    for a in range(0, len(signs), 64):
        q = np.einsum("po,wokl->pwkl", signs[a:a + 64], blocks) + E * np.eye(d) + fixed
        v = np.linalg.eigvalsh(np.einsum("pwji,pwjk->pwik", q.conj(), q))
        level[a:a + 64] = (2 * size * E - np.sqrt(np.maximum(v, 0)).sum((1, 2)) / len(sea.phase)) / n
    bad = np.array([wrong(sea, s[orbit]) for s in signs]) // 8                               # wrong rings a cell of two voxels
    even = level[bad == 0]
    o = [i for i in np.argsort(level) if bad[i] > 0][:3]
    each = (level - even.max())[bad > 0] * 2 / bad[bad > 0]                                  # what a wrong ring costs in each pattern
    out = dict(net=net, by_area=by_area, steps=r, price=E, cell=cell, links=len(links), patterns=len(signs), right=int((bad == 0).sum()), level=float(even.min()), spread_of_right=float(np.ptp(even)),
               check=float(sea.level(E, np.ones(sea.nw)) / n), lowest_wrong=[(float(level[i] - even.max()), int(bad[i])) for i in o], highest=float(level.max() - even.min()), each=[float(each.min()), float(each.max())])
    print("  %-6s steps %.3f, cell %s: %d patterns of %d links, %d without a wrong ring (level %.5f a voxel, apart by %.0e; %.5f on the whole box); the lowest others lie higher by %s a voxel (wrong rings a cell), the highest by %.3f; a wrong ring costs %.4f to %.4f" % (
        net, r, cell, len(signs), len(links), out["right"], even.min(), out["spread_of_right"], out["check"], ", ".join("%.4f (%d)" % x for x in out["lowest_wrong"]), out["highest"], *out["each"]), flush=True)
    return out


def group_of(sea, place, some, n):
    return min(int(pl[place]) for _, _, pl, _ in some)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "repeats":
        save("repeats_%s_%s_%s.json" % (a[1], a[2], a[3]), repeats(a[1] == "area", float(a[2]), a[3]))
    elif a[0] == "cells":
        save("cells_%s_%s_%s_%s.json" % tuple(a[1:5]), cells(a[1], a[2] == "area", float(a[3]), a[4]))
    else:
        net, which, size, kind, r, starts = a[1], a[2] if a[2] == "kelvin" else int(a[2]), int(a[3]), a[4], float(a[5]), int(a[6])
        seed = int(a[7]) if len(a) > 7 else 0
        save("search_%s_%s_%d_%s_%s_%d.json" % (net, which, size, kind, a[5], seed), search(net, which, size, kind == "area", r, starts, seed))
