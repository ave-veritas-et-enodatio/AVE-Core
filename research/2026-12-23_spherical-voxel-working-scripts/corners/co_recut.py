"""What a change of neighbors asks of the count at a corner (question 157r, Q2487 to Q2495)

Usage: co_recut.py signs                     all rules that hand the lit seams of an old place on to a new one without a trace (Q2487 to Q2489)
       co_recut.py weight                    what one new voxel weighs on an electron, if electrons exclude each other and if they share (Q2490)
       co_recut.py drift kind voxels seed swaps      a foam whose voxels drift along straight lines: the flicker right before and right after each swap,
                                             the chance to find it at rest if a swap happens at once, a new seam of the wrong sign (Q2491, Q2493, Q2494)
       co_recut.py born kind voxels seed corners     a new voxel opens at a corner (Q2492)
       co_recut.py alone kind voxels seed swaps      each swap by itself, the two voxels that come to share a wall moved along the line between them, with either law for the step
                                             (after the lines)
       co_recut.py film kind voxels seed     the level while all voxels drift, for the picture (after the lines)
       co_recut.py toss                      what a new seam of the wrong sign costs while it grows from nothing (after the lines)
       co_recut.py onerule                   the sign for two ends that meet in one place, seen from outside, when the place is cut finer (Q2495)
       co_recut.py both                      two different ends in the place at once: which rules let every order of coming and going count what it counted, and
                                             whether the second one may step the other way (after the lines)
       co_recut.py sums                      the lines on foams, put together from the outputs of drift and born
       co_recut.py check                     the overlap of two filled seas against a sum over all states; a foam's matrix with its seams in another row
kind: evened or fell, as in handoff/ho_net.py. Unit: a pair on an even foam of Kelvin's kind. Free ends as in co_uneven.py, tie by area.
drift and born also tell the jump if a step goes by the triangle over the length (after the lines).
A place: its corners, each with its seams in a fixed row, and the seams. Outer seams come first. eta: what two crossings of one corner count when they
trade places. zeta: what one seam counts when it is crossed twice the same way (-1: it keeps a tied pair of half units, 1: of whole ones).
"""
import itertools
import sys

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh

from co_uneven import free, matrix, strengths                  # sets the paths for the next line
import cl_net as cl
import fn_common as fn
import te_common as te
from co_common import load, save
from co_settle import FOUR, Net

STEP = .75
PAIR_J = 1769.                                                  # a pair in joules at a voxel distance of 3.5e-29 m (section 9CW)


# ---------------------------------------------------------------- signs at one place

class Place:
    """ports: for each corner its seams in their row. seams: (from corner, to corner), None for the world outside. The first `outer` seams lead out."""

    def __init__(self, seams, corners, outer, eta, zeta):
        self.seams, self.outer, self.zeta = seams, outer, zeta
        self.eta = [eta] * corners if np.isscalar(eta) else list(eta)
        self.row = [[e for e, s in enumerate(seams) if c in s] for c in range(corners)]
        n = len(seams)
        lit = np.arange(1 << n)[:, None] >> np.arange(n) & 1
        self.lit, self.n = lit, n
        self.empty = np.flatnonzero(np.all([lit[:, r].sum(1) % 2 == 0 for r in self.row], axis=0)) if corners else np.arange(1 << n)

    def cross(self, e, forward, v):
        """One end goes over seam e. v: amplitudes for all patterns of lit seams, one column for each state."""
        sign = np.ones(1 << self.n)
        for c in self.seams[e]:
            if c is not None and self.eta[c] < 0:
                sign *= (-1.) ** self.lit[:, self.row[c][:self.row[c].index(e)]].sum(1)
        out = np.zeros_like(v)
        to = np.arange(1 << self.n) ^ 1 << e
        if self.zeta < 0:
            sign = sign * np.where(self.lit[:, e] == 0, 1., -1.) * (1 if forward else -1)
        out[to] = sign[:, None] * v
        return out

    def ways(self, i, j):
        """All ways from outer seam i to outer seam j that pass no corner twice, as lists of (seam, forward)."""
        def inner(e):
            return next(c for c in self.seams[e] if c is not None)

        def go(c, seen, path):
            if c == inner(j):
                yield path
                return
            for e in range(self.outer, self.n):
                if c in self.seams[e]:
                    d = sum(self.seams[e]) - c
                    if d not in seen:
                        yield from go(d, seen | {d}, path + [(e, self.seams[e][0] == c)])
        for path in go(inner(i), {inner(i)}, []):
            yield [(i, self.seams[i][1] is not None)] + path + [(j, self.seams[j][0] is not None)]

    def walk(self, way):
        """The walk as a table between the states without ends."""
        v = np.zeros((1 << self.n, len(self.empty)), complex)
        v[self.empty, np.arange(len(self.empty))] = 1
        for e, forward in way:
            v = self.cross(e, forward, v)
        return v[self.empty]


def corner_place(ports, eta, zeta):
    return Place([(None, 0)] * ports, 1, ports, eta, zeta)


def two_corners(eta, zeta):
    return Place([(None, 0)] * 3 + [(None, 1)] * 3 + [(0, 1)], 2, 6, eta, zeta)


def three_corners(eta, zeta):
    return Place([(None, c) for c in (0, 1, 2)] * 2 + [(0, 1), (1, 2), (2, 0)], 3, 6, eta, zeta)


def four_corners(eta, zeta):
    return Place([(None, c) for c in range(4)] + list(itertools.combinations(range(4), 2)), 4, 4, eta, zeta)


def cut_seam(eta, zeta):
    """A seam with a new voxel on it: first half, second half, and the three seams round the new voxel."""
    return Place([(None, 0), (1, None)] + [(0, 1)] * 3, 2, 2, eta, zeta)


def pairs(p):
    return list(itertools.permutations(range(p), 2))


def outer(place):
    return [tuple(place.lit[s, :place.outer]) for s in place.empty]


def hand_overs(old, new, old_walks, new_walks):
    """How many independent hand-overs leave the outer seams as they are and every walk as it counts. old_walks and new_walks: lists of tables, one to one."""
    A, B = outer(old) if isinstance(old, Place) else old, outer(new)
    free_ = [(b, a) for b, y in enumerate(B) for a, x in enumerate(A) if x == y]
    rows = []
    for P, Q in zip(old_walks, new_walks):
        for_all = np.zeros((len(free_), len(B), len(A)), complex)
        for k, (b, a) in enumerate(free_):
            for_all[k, :, a] += Q[:, b]                         # first the hand-over, then the walk in the new place
            for_all[k, b, :] -= P[a, :]                         # first the walk in the old one
        rows.append(for_all.reshape(len(free_), -1).T)
    s = np.linalg.svd(np.vstack(rows), compute_uv=False)
    return len(free_) - int((s > 1e-9).sum())


def compare(kind, eta, zeta, new_eta=None):
    """Old place and new place, and every walk through both by whichever inner way."""
    new_eta = eta if new_eta is None else new_eta
    if kind == "on a seam":
        old = [(0, 0), (1, 1)]
        new = cut_seam(new_eta, zeta)
        one = np.array([[0, zeta], [1, 0]], complex)            # from dark to lit with 1, from lit to dark with zeta: twice the same way counts zeta
        back = one.conj().T
        P, Q = [], []
        for e in (2, 3, 4):
            P += [one, back]
            Q += [new.walk([(0, True), (e, True), (1, True)]), new.walk([(1, False), (e, False), (0, False)])]
        return old, new, P, Q
    old, new = (two_corners(eta, zeta), three_corners(new_eta, zeta)) if kind == "swap" else (corner_place(4, eta, zeta), four_corners(new_eta, zeta))
    P, Q = [], []
    for i, j in pairs(old.outer):
        before = old.walk(next(old.ways(i, j)))
        for way in new.ways(i, j):
            P.append(before), Q.append(new.walk(way))
    return old, new, P, Q


def quarters(kind, eta, zeta):
    """With quarters of a cycle allowed: for each set of signs of the inner rings the hand-over that goes with it, and what each walk by its shortest way then counts."""
    old, new, _, _ = compare(kind, eta, zeta)
    p = old.outer
    A, B = outer(old), outer(new)
    short = {(i, j): min(new.ways(i, j), key=len) for i, j in pairs(p)}
    before = {ij: old.walk(next(old.ways(*ij))) for ij in short}
    after = {ij: new.walk(w) for ij, w in short.items()}
    dark = [b for b, y in enumerate(B) if not any(y)]           # inner patterns with all outer seams dark: rings only
    rings = []
    corners = len(new.row)
    for three in itertools.combinations(range(corners), 3):
        v = np.zeros((1 << new.n, len(dark)), complex)
        v[new.empty[dark], np.arange(len(dark))] = 1
        for a, b in zip(three, three[1:] + three[:1]):
            e = next(e for e in range(p, new.n) if set(new.seams[e]) == {a, b})
            v = new.cross(e, new.seams[e][0] == a, v)
        rings.append(v[new.empty[dark]])
    assert max((np.abs(x @ y - y @ x).max() for x, y in itertools.combinations(rings, 2)), default=0) < 1e-12
    mix = sum(r * (x + x.conj().T if eta == zeta else 1j * (x - x.conj().T)) for r, x in zip((1., np.sqrt(2), np.sqrt(3), np.sqrt(5)), rings))
    _, vec = np.linalg.eigh(mix)
    out = []
    for k in range(len(dark)):
        sign = [complex(np.round(np.vdot(vec[:, k], x @ vec[:, k]), 9)) for x in rings]
        H = np.zeros((len(B), len(A)), complex)
        a0 = A.index((0,) * p)
        H[dark, a0] = vec[:, k]
        unit = 1 if eta == zeta else 1j
        done, todo = {a0}, [a0]
        while todo:
            a = todo.pop()
            for j in range(1, p):                               # walks from the first outer seam to the others count 1, or a quarter of a cycle
                P, Q = before[0, j], after[0, j]
                to = int(np.flatnonzero(np.abs(P[:, a]) > .5)[0])
                if to not in done:
                    H[:, to] = (unit if grows(kind, 0, j) else 1) * Q @ H[:, a] / P[to, a]
                    done.add(to), todo.append(to)
        count = {}
        for ij in short:
            X, Y = H @ before[ij], after[ij] @ H
            c = np.vdot(Y, X) / np.vdot(Y, Y)
            assert np.abs(X - c * Y).max() < 1e-9, "a walk that has no one count"
            count[ij] = complex(np.round(c, 9))
        out.append((sign, count))
    return out


def grows(kind, i, j):
    """Does this walk pass one corner more or less than before?"""
    return True if kind == "at a corner" else i // 3 == j // 3 or i % 3 == j % 3


def signs():
    out = {}
    print("Q2487: independent hand-overs without a trace, by whichever inner way")
    for kind in ("swap", "at a corner", "on a seam"):
        for eta, zeta in itertools.product((-1, 1), repeat=2):
            n = hand_overs(*compare(kind, eta, zeta))
            out[f"{kind} {eta:+d} {zeta:+d}"] = n
            print(f"  {kind:12s} corner {eta:+d}, seam {zeta:+d}: {n}")
    print("Q2488: quarters of a cycle, ways told apart up to a sign on each outer seam")
    for kind in ("swap", "at a corner"):
        p = 6 if kind == "swap" else 4

        def one(count):
            """The first of all patterns that signs on single outer seams make of this one."""
            return min(tuple((round((x * g[i] * g[j]).real), round((x * g[i] * g[j]).imag)) for (i, j), x in sorted(count.items()))
                       for g in itertools.product((1, -1), repeat=p))
        for eta, zeta in ((1, -1), (-1, 1), (-1, -1)):
            ways = quarters(kind, eta, zeta)
            sorts = {one(c) for _, c in ways}
            back = {k: one({ij: x.conjugate() for ij, x in c.items()}) for k, c in ((one(c), c) for _, c in ways)}
            plain = one({ij: 1 + 0j for ij in ways[0][1]}) in sorts
            quarter = all((abs(x.real) < 1e-9) == grows(kind, *ij) for _, c in ways for ij, x in c.items())
            out[f"quarters {kind} {eta:+d} {zeta:+d}"] = dict(sets=len(ways), ways=len(sorts), plain=plain, quarter=quarter,
                                                              opposite=all(x in sorts for x in back.values()), own_opposite=sum(k == x for k, x in back.items()),
                                                              rings=sorted(str([[round(x.real), round(x.imag)] for x in r]) for r, _ in ways))
            print(f"  {kind:12s} corner {eta:+d}, seam {zeta:+d}: {len(ways)} sets of ring signs, {len(sorts)} ways; one of them without a trace: {plain}; "
                  f"just the walks that gain or lose a corner count a quarter of a cycle: {quarter}; run backward each is one of the others: "
                  f"{all(x in sorts for x in back.values())}, its own opposite: {sum(k == x for k, x in back.items())}")
    print("Q2489: half units, each new corner with a sign of its own")
    for kind, k in (("swap", 3), ("at a corner", 4)):
        for eta in (1, -1):
            good = [e for e in itertools.product((-1, 1), repeat=k) if hand_overs(*compare(kind, eta, -1, e))]
            out[f"mixed {kind} {eta:+d}"] = [2 ** k, good]
            print(f"  {kind:12s} old corners {eta:+d}: {len(good)} of {2 ** k} choices leave no trace {good}")
    save("recut_signs.json", out)


def hand_over(old, new, P, Q):
    """The one hand-over without a trace, as a table from the states of the old place to those of the new one."""
    A, B = outer(old), outer(new)
    free_ = [(b, a) for b, y in enumerate(B) for a, x in enumerate(A) if x == y]
    M = np.zeros((len(free_), len(free_)), complex)
    for p, q in zip(P, Q):
        rows = np.zeros((len(free_), len(B), len(A)), complex)
        for k, (b, a) in enumerate(free_):
            rows[k, :, a] += q[:, b]
            rows[k, b, :] -= p[a, :]
        rows = rows.reshape(len(free_), -1)
        M += rows.conj() @ rows.T
    w, v = np.linalg.eigh(M)
    assert w[0] < 1e-9 < w[1]
    H = np.zeros((len(B), len(A)), complex)
    for k, (b, a) in enumerate(free_):
        H[b, a] = v[k, 0]
    return H


def word(place, moves, v):
    """Two different ends, 0 and 1, go their ways through the place, and only the seams count."""
    at = [None, None]
    full = np.zeros((1 << place.n, v.shape[1]), complex)
    full[place.empty] = v
    for who, e, forward in moves:
        full = place.cross(e, forward, full)
        start, end = place.seams[e] if forward else place.seams[e][::-1]
        assert at[who] == start
        at[who] = end
    assert at == [None, None]
    return full[place.empty]


def factor(place, same, mirror, moves):
    """What the two signs of a rule put on a word: one for two ends at one and the same corner, one for each step of end 1."""
    at, f = [None, None], 1.
    for who, e, forward in moves:
        start, end = place.seams[e] if forward else place.seams[e][::-1]
        if who == 1:                                            # end 0 stands before end 1 in a corner's row
            f *= mirror * np.prod([float(same) for c in (start, end) if c is not None and c == at[0]])
        at[who] = end
    return f


def both():
    out = {}
    for kind, zeta, eta in itertools.product(("swap", "at a corner"), (-1, 1), (-1, 1)):
        if eta != zeta:
            print(f"  {kind:12s} seam {zeta:+d}, two corners {eta:+d}: no hand-over even for one end")
            out[f"{kind} {zeta:+d} {eta:+d}"] = None
            continue
        old, new, P, Q = compare(kind, eta, zeta)
        H = hand_over(old, new, P, Q)
        ident = np.eye(len(old.empty))

        def way(place, i, k, last=False):
            """In by outer seam i, on to the corner behind k, out by k."""
            if i == k:
                return [(i, place.seams[i][0] is None)], [(i, place.seams[i][0] is not None)]
            w = list(place.ways(i, k))[-1 if last else 0]
            return w[:-1], w[-1:]
        rules = list(itertools.product((-1, 1), (1, -1)))
        bad, many = dict.fromkeys(rules, 0), 0
        for i, j, k, l in itertools.product(range(old.outer), repeat=4):
            for last in (False, True):
                e, p = [way(x, i, k, last and x is new) for x in (old, new)], [way(x, j, l, last and x is new) for x in (old, new)]
                for order in ("epEP", "epPE", "peEP", "pePE"):    # who comes in first, and who goes out first
                    W = []
                    for n, x in enumerate((old, new)):
                        part = {"e": [(0, *m) for m in e[n][0]], "E": [(0, *m) for m in e[n][1]], "p": [(1, *m) for m in p[n][0]], "P": [(1, *m) for m in p[n][1]]}
                        W.append([m for o in order for m in part[o]])
                    many += 1
                    x, y = H @ word(old, W[0], ident), word(new, W[1], H)
                    for same, mirror in rules:                  # these two signs are plain factors
                        f, g = (factor(place, same, mirror, w) for place, w in ((old, W[0]), (new, W[1])))
                        bad[same, mirror] += np.abs(f * x - g * y).max() > 1e-9
        for (same, mirror), n in bad.items():
            out[f"{kind} {zeta:+d} {eta:+d} {same:+d} {mirror:+d}"] = [n, many]
            print(f"  {kind:12s} seam {zeta:+d}, two corners {eta:+d}, one corner {same:+d}, the other end steps {'alike' if mirror > 0 else 'the other way'}: "
                  f"{n} of {many} ways for two different ends to come and go count otherwise than before", flush=True)
    save("recut_both.json", out)


# ---------------------------------------------------------------- what the place weighs on an electron

def ports_box(m):
    """Net of four ports, 8 m^3 corners in a box that repeats: seams from the first kind of corner to the second."""
    base = np.array([(0, 0, 0), (0, 2, 2), (2, 0, 2), (2, 2, 0)])
    way = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)])
    name = {}
    for cell in itertools.product(range(m), repeat=3):
        for b in base:
            for k in (0, 1):
                name[tuple((4 * np.array(cell) + b + k) % (4 * m))] = len(name)
    seams = [(i, name[tuple((np.array(p) + d) % (4 * m))]) for p, i in name.items() if (np.array(p) % 2 == 0).all() for d in way]
    return len(name), seams


def weight():
    """Lowest level of one electron, steps only, times the number of corners."""
    V = FOUR * np.sqrt(3)                                       # four middles of voxels round a corner; the new voxel's middle is the corner
    room = abs(np.linalg.det(V[1:] - V[0])) / 6
    face = np.linalg.norm(np.cross(V[1] - V[0], V[2] - V[0])) / 2
    leaf = np.linalg.norm(np.cross(V[0], V[1])) / 2
    inner = STEP * (leaf / face) * 4                            # rooms of a quarter on both sides
    out = dict(inner_step=inner, outer_step=2 * STEP)
    inside = list(itertools.combinations(range(4), 2))

    def lowest(m, turn, alike=False, swap=False, strong=1.):
        n, seams = ports_box(m)
        place = [0]
        if swap:                                                # two corners and the seam between them go, three corners in a ring come
            e0 = next(e for e in seams if e[0] == 0)
            place = [0, e0[1]]
        rows = []                                               # (corner, corner, step seen from the first, from the second, phase from first to second)
        new = {}
        for a, b in seams:
            if swap and (a, b) == e0:
                continue
            for x, y in ((a, b), (b, a)):
                if x in place:
                    new.setdefault(x, []).append(y)
                    break
            else:
                rows.append((a, b, STEP, STEP, 1))
        if swap:
            for k in range(3):                                  # each new corner has one seam from either old one, beside each other and not straight across;
                rows.append((n + k, new[place[0]][k], STEP, STEP, 1))
                rows.append((n + k, new[place[1]][(k + 1) % 3], STEP, STEP, turn[3 + k]))            # a way that passed both corners passes one now
            for k in range(3):
                rows.append((n + k, n + (k + 1) % 3, STEP, STEP, turn[k]))
            size = n + 3
        else:
            for k, y in enumerate(new[0]):
                rows.append((n + k, y, STEP * (1 if alike else 4), STEP, 1))                       # price: the step times the root of the rooms, 4 to 1
            for (k, l), t in zip(inside, turn):
                rows.append((n + k, n + l, *[strong * (STEP if alike else inner)] * 2, t))
            size = n + 4
        price = np.zeros(size)
        r, c, v = [], [], []
        for a, b, x, y, t in rows:
            price[a] += x
            price[b] += y
            s = np.sqrt(x * y)
            r += [b, a]
            c += [a, b]
            v += [-s * t, -s * np.conj(t)]
        keep = np.array([i for i in range(size) if i not in place])
        h = (sp.csr_matrix((v, (r, c)), shape=(size, size)) + sp.diags(price)).tocsr()[keep][:, keep]
        if len(keep) < 1200:
            return np.linalg.eigvalsh(h.toarray())[0] * n
        return eigsh(h, 1, sigma=-1e-3, which="LM", tol=1e-13, v0=np.ones(len(keep)))[0][0] * n

    def endless(turn, **how):
        m = np.arange(3, 9)
        y = np.array([lowest(k, turn, **how) for k in m])
        x = 1 / m
        return y, float(np.polyfit(x, y, 3)[-1])
    rows = {}
    for name, how in (("new voxel, by the pulls", {}), ("new voxel, all seams alike", dict(alike=True)), ("new voxel, new seams 1000 times as strong", dict(strong=1000.))):
        flat, _ = endless([1] * 6, **how)
        seen = {}
        for s in itertools.product((1, -1), repeat=6):
            score = tuple(sorted(sum((x if k == a else -x if k == b else 0) for (a, b), x in zip(inside, s)) for k in range(4)))
            seen.setdefault(score, []).append(s)
        res = {}
        for score, many in sorted(seen.items()):
            y, g = endless([1j * x for x in many[0]], **how)
            other = lowest(3, [1j * x for x in many[-1]], **how)
            assert abs(other - y[0]) < 1e-9
            res[str(score)] = dict(ways=len(many), boxes=y, endless=g)
            print(f"{name}: electrons share, outward less inward at the four corners {score}, {len(many)} of 64 ways: level times corners {np.round(y, 4)}, without end {g:.4f} pairs")
        rows[name] = dict(exclude=np.abs(flat).max(), share=res)
        print(f"{name}: with the flip rule at most {np.abs(flat).max():.1e} pairs in any box")
    flat, _ = endless([1] * 6, swap=True)
    seen = {}
    for s in itertools.product((1j, -1j), repeat=6):            # corrected 2026-12-27, 14Z: a quarter on each way that gained or lost a corner, and none on the others but for a sign
        seen.setdefault(round(lowest(3, s, swap=True), 6), s)
    found = [endless(s, swap=True) for _, s in sorted(seen.items())]
    rows["swap, all seams alike"] = dict(exclude=np.abs(flat).max(), share=[dict(boxes=y, endless=g) for y, g in found])
    print(f"swap, all seams alike: with the flip rule {np.abs(flat).max():.1e}, if electrons share {len(found)} weights without end, {min(g for _, g in found):.4f} to {max(g for _, g in found):.4f} pairs")
    out.update(rows)
    save("recut_weight.json", out)


# ---------------------------------------------------------------- real foams

def cut(pts, side):
    """A foam from its middles, as in co_uneven.foam, with a name for each corner: its four voxels and how their images lie."""
    raw = fn.blocks(pts, side)
    f = cl.make(len(pts), 0, "ports", net=raw)
    out = np.zeros((f["N"], 3))
    np.add.at(out, f["a"], f["dir"] * f["area"][:, None])
    np.add.at(out, f["b"], -f["dir"] * f["area"][:, None])
    assert np.abs(out).max() < 1e-9 and abs(f["room"].sum() / side ** 3 - 1) < 1e-9     # the triangles round every corner close, the rooms fill the box
    shift = np.rint((raw["x"] - pts[raw["t"]]) / side).astype(int)
    names = [tuple(sorted((int(v), *map(int, s - sh[0])) for v, s in zip(t, sh))) for t, sh in zip(raw["t"], shift)]
    names = [tuple((v, *(np.array(s) - x[0][1:])) for v, *s in x) for x in names]
    names = [tuple(tuple(int(z) for z in y) for y in x) for x in names]
    assert len(set(names)) == len(names)
    return f, names


def level(f, times=1., tie="area"):
    net = Net(f["N"], [(int(x), int(y)) for x, y in zip(f["a"], f["b"])], list(f["dir"]))
    s = strengths(net, f["area"], f["gap"], f["room"], tie, times)
    return net, s


def total(net, s, sign=None):
    return free(net, np.ones(len(net.seams)) if sign is None else sign, *s)[0] * net.n


def points(kind, voxels, seed):
    return te.evened(voxels, 5000 + seed) if kind == "evened" else fn.throw(voxels, 91000 + 1000 * voxels + seed, .8)


def swaps_on_the_way(pts, side, way, far, step=.004):
    """All changes of neighbors while the middles go from pts to pts + far * way: (just before, just after)."""
    def names(x):
        return frozenset(cut(pts + x * way, side)[1])

    def look(a, A, b, B):
        if A == B:
            return
        if b - a < 1e-9:
            yield a, b, A - B, B - A
            return
        m = (a + b) / 2
        M = names(m)
        yield from look(a, A, m, M)
        yield from look(m, M, b, B)
    x, X = 0., names(0.)
    while x < far:
        y = x + step
        Y = names(y)
        yield from look(x, X, y, Y)
        x, X = y, Y


def sea(net, s):
    """The filled levels, as columns; rows: electrons at each corner up and down, then the places that positrons leave."""
    w, v = np.linalg.eigh(matrix(net, np.ones(len(net.seams)), *s))
    k = 2 * net.n
    assert w[k - 1] < 0 < w[k]
    return v[:, :k]


def rows_of(corners, n):
    c = np.asarray(corners, int)
    e = np.stack([2 * c, 2 * c + 1], 1).ravel()
    return e, 2 * n + e


def overlap(FA, FB, rest_a, rest_b, down_a, down_b):
    """Size of <B| with the places down_b filled again | what is alike | down_a taken out of A>."""
    top = np.hstack([FB[rest_b].conj().T @ FA[rest_a], FB[down_b].conj().T])
    low = np.hstack([FA[down_a], np.zeros((len(down_a), len(down_b)))])
    return abs(np.linalg.det(np.vstack([top, low])))


def empty_chance(F, up, down):
    who = np.r_[up, down]
    C = F[who] @ F[who].conj().T
    n = np.r_[np.zeros(len(up)), np.ones(len(down))]
    return abs(np.linalg.det((1 - n)[:, None] * np.eye(len(who)) + (2 * n - 1)[:, None] * C))


def at_once(fa, na, fb, nb, times=1.0001):
    """Chance that the flicker of foam a, found with no end at the corners that go, is that of foam b at rest, with none at those that come."""
    (A, sa), (B, sb) = level(fa, times), level(fb, times)
    FA, FB = sea(A, sa), sea(B, sb)
    both = [x for x in na if x in set(nb)]
    ia, ib = [na.index(x) for x in both], [nb.index(x) for x in both]
    ga, gb = [i for i in range(A.n) if na[i] not in set(nb)], [i for i in range(B.n) if nb[i] not in set(na)]
    ra, rb = np.concatenate(rows_of(ia, A.n)), np.concatenate(rows_of(ib, B.n))
    up, down = rows_of(ga, A.n)
    amp = overlap(FA, FB, ra, rb, down, rows_of(gb, B.n)[1])
    room = empty_chance(FA, up, down)
    return amp ** 2 / room, room


def drift(kind, voxels, seed, many):
    pts, side = points(kind, voxels, seed)
    way = np.random.default_rng([157, 18, seed]).normal(size=pts.shape)
    rows, skipped = [], 0
    for a, b, gone, come in swaps_on_the_way(pts, side, way, 10.):
        if sorted((len(gone), len(come))) != [2, 3]:
            skipped += 1
            continue
        (fa, na), (fb, nb) = cut(pts + a * way, side), cut(pts + b * way, side)
        opens = len(come) == 3
        if not opens:
            fa, na, fb, nb, gone, come = fb, nb, fa, na, come, gone
        (A, sa), (B, sb) = level(fa), level(fb)
        ea, eb = total(A, sa), total(B, sb)
        chance, empty = at_once(fa, na, fb, nb)
        new = [i for i in range(B.n) if nb[i] in come]
        ring = [e for e, (x, y) in enumerate(B.seams) if x in new and y in new]
        old = [i for i in range(A.n) if na[i] in gone]
        seam = [e for e, (x, y) in enumerate(A.seams) if x in old and y in old]
        wrong = []
        for e in ring:
            s = np.ones(len(B.seams))
            s[e] = -1
            wrong.append(total(B, sb, s) - eb)
        over = total(*level(fa, tie="length")) - total(*level(fb, tie="length"))              # steps by the triangle over the length: after the lines
        rows.append(dict(at=a, opens=opens, corners=A.n, before=ea, after=eb, lower=ea - eb, over_length=over, chance=chance, empty=empty, wrong=wrong,
                         rooms=[(fa["room"][old] * fa["N"] / fa["room"].sum()).tolist(), (fb["room"][new] * fb["N"] / fb["room"].sum()).tolist()],
                         pulls=[sa[1][seam].tolist(), sb[1][ring].tolist()], length=float(fa["gap"][seam].max()), side=float(fb["gap"][ring].max())))
        r = rows[-1]
        print(f"{kind} {seed}, swap {len(rows)} at {a:.4f} ({'opens' if opens else 'shuts'}, looked at as opening): flicker {ea:.3f} -> {eb:.3f}, lower by {ea - eb:.3f} pairs; "
              f"at once {chance:.3f} (no end there {empty:.3f}); a wrong new seam {np.round(wrong, 3)}; pulls {np.round(r['pulls'][0], 2)} -> {np.round(r['pulls'][1], 2)}", flush=True)
        save(f"recut_drift_{kind}_{voxels}_{seed}.json", dict(rows=rows, skipped=skipped))
        if len(rows) == many:
            break


def split(f, c):
    """The foam with a new voxel that just opens at corner c. None if the corner lies too near the rim of its block."""
    raw = f["raw"]
    x, mid = raw["x"][c], raw["cen"][c]
    room = np.array([abs(np.linalg.det(np.delete(x, k, 0) - mid)) / 6 for k in range(4)])          # of the corner that no longer has voxel k
    if abs(room.sum() / f["room"][c] - 1) > 1e-6 or room.min() < .08 * room.sum():
        return None
    n = f["N"]
    a, b, d, area, gap = (np.array(f[k]) for k in ("a", "b", "dir", "area", "gap"))
    for k in range(4):                                          # the old seam that lies across from voxel k goes to the new corner without k
        e = raw["f_of_t"][c][[t for t, tri in enumerate(raw["ftrip"]) if k not in tri][0]]
        if a[e] == c:
            a[e] = n + k
        else:
            assert b[e] == c
            b[e] = n + k
    more = []
    for k, l in itertools.combinations(range(4), 2):
        i, j = (y for y in range(4) if y not in (k, l))
        s = np.cross(x[i] - mid, x[j] - mid) / 2
        size = np.linalg.norm(s)
        s = s / size * np.sign(s @ (x[k] - mid))                # from the corner without k, where l is, to the one without l
        more.append((n + k, n + l, s, size))
    a, b = np.r_[a, [m[0] for m in more]], np.r_[b, [m[1] for m in more]]
    old = lambda y: y - (y > c)                                 # corner c is gone
    return dict(f, N=n + 3, a=old(a), b=old(b), dir=np.vstack([d, [m[2] for m in more]]), area=np.r_[area, [m[3] for m in more]],
                gap=np.r_[gap, np.full(6, 1e-9)], room=np.r_[np.delete(f["room"], c), room])


def born(kind, voxels, seed, many):
    pts, side = points(kind, voxels, seed)
    f, _ = cut(pts, side)
    net, s = level(f)
    here, over = total(net, s), total(*level(f, tie="length"))
    rows = []
    for c in np.random.default_rng([157, 18, 1, seed]).permutation(f["N"]):
        g = split(f, int(c))
        if g is None:
            continue
        new, t = level(g)
        out = np.zeros((new.n, 3))
        for (x, y), d, z in zip(new.seams, g["dir"], g["area"]):
            out[x] += d * z
            out[y] -= d * z
        assert np.abs(out).max() < 1e-9                         # the triangles round every corner close
        rows.append(dict(corner=int(c), lower=here - total(new, t), over_length=over - total(*level(g, tie="length")), rooms=(g["room"][-4:] / g["room"][-4:].sum()).tolist(), pulls=t[1][-6:].tolist()))
        print(f"{kind} {seed}, a new voxel at corner {c}: the flicker lies lower by {rows[-1]['lower']:.3f} pairs; rooms {np.round(rows[-1]['rooms'], 2)}, pulls of the new seams {np.round(rows[-1]['pulls'], 2)}", flush=True)
        if len(rows) == many:
            break
    save(f"recut_born_{kind}_{voxels}_{seed}.json", dict(rows=rows, level=here, corners=f["N"]))


def alone(kind, voxels, seed, many):
    """Each swap by itself: the two voxels that come to share a wall move towards each other along the line between them, all others stand still."""
    pts, side = points(kind, voxels, seed)
    way = np.random.default_rng([157, 18, seed]).normal(size=pts.shape)
    closer = [-.1, -.06, -.03, -.01, -1e-7, 1e-7, .01, .03, .06, .1]
    rows = []
    for a, b, gone, come in swaps_on_the_way(pts, side, way, 10.):
        if sorted((len(gone), len(come))) != [2, 3]:
            continue
        at, three = pts + a * way, come if len(come) == 3 else gone
        u, v = [x for x in {x[0] for c in three for x in c} if all(any(y[0] == x for y in c) for c in three)]
        d = at[v] - at[u]
        d -= side * np.round(d / side)
        d /= np.linalg.norm(d)
        res = {"area": [], "length": []}
        for x in closer:
            q = at.copy()
            q[u] += d * x / 2
            q[v] -= d * x / 2
            f, _ = cut(q, side)
            for tie in res:
                res[tie].append(total(*level(f, tie=tie)))
        rows.append(dict(at=a, voxels=[int(u), int(v)], closer=closer, **res))
        y = res["length"]
        print(f"{kind} {seed}, swap {len(rows)}: over the length {np.round(np.array(y) - y[4], 3)}; by the triangle {np.round(np.array(res['area']) - res['area'][4], 3)}", flush=True)
        save(f"recut_alone_{kind}_{voxels}_{seed}.json", rows)
        if len(rows) == many:
            break


def film(kind, voxels, seed):
    """The flicker's level while all voxels drift, with either law for the step, for the picture."""
    pts, side = points(kind, voxels, seed)
    way = np.random.default_rng([157, 18, seed]).normal(size=pts.shape)
    rows = []
    for t in np.linspace(0, .03, 121):
        f, _ = cut(pts + t * way, side)
        rows.append([t, f["N"], total(*level(f)), total(*level(f, tie="length"))])
    save(f"recut_film_{kind}_{voxels}_{seed}.json", rows)
    print(f"{kind} {seed}: largest step from one picture to the next {np.abs(np.diff(np.array(rows)[:, 2])).max():.3f} pairs by the triangle, {np.abs(np.diff(np.array(rows)[:, 3])).max():.3f} over the length")


def toss():
    """A new voxel whose six new seams grow from nothing (triangles held, lengths alone): what one of them with the wrong sign costs, with either law for the step,
    and where the level goes if the pulls go over the length as well."""
    pts, side = points("evened", 24, 1)
    f, _ = cut(pts, side)
    longs, out = (.3, .1, .03, .01, .003, .001), []
    pull_too = lambda net, s: total(net, (s[0], s[0] / STEP, s[2]))
    old = pull_too(*level(f, tie="length"))
    print("new seams", *longs, "voxel distances long")
    for c in np.random.default_rng([157, 18, 1, 1]).permutation(f["N"]):
        g = split(f, int(c))
        if g is None:
            continue
        for tie, name in (("area", "by the triangle"), ("length", "over the length")):
            res, off = [], []
            for long in longs:
                g["gap"][-6:] = long
                net, s = level(g, tie=tie)
                right, sign = total(net, s), np.ones(len(net.seams))
                sign[-1] = -1
                res.append(total(net, s, sign) - right)
                off.append(pull_too(net, s) - old)
            out.append(dict(corner=int(c), tie=tie, long=longs, cost=res))
            print(f"corner {c}, step {name}: one new seam of the wrong sign costs {np.round(res, 3)} pairs", flush=True)
            if tie == "length":
                out[-1]["pull_too"] = off
                print(f"corner {c}, step and pull over the length: the level lies {np.round(off, 1)} pairs from the old one", flush=True)
        if len(out) == 6:
            break
    save("recut_toss.json", out)


# ---------------------------------------------------------------- one rule for all

def nested(depth):
    """One corner, and then a new voxel at every corner, `depth` times over: number of corners, seams, and the corner behind each of the four outer seams."""
    ends = [[("door", k) for k in range(4)]]                    # what the four ports of each corner lead to
    for d in range(depth):
        ends = [[("in", d, c, *sorted((p, o))) for o in range(4) if o != p] + [qs[p]] for c, qs in enumerate(ends) for p in range(4)]
    who = {}
    for c, qs in enumerate(ends):
        for q in qs:
            who.setdefault(q, []).append(c)
    seams = [tuple(v) for q, v in who.items() if q[0] == "in"]
    assert all(len(s) == 2 for s in seams) and len(seams) == (4 * len(ends) - 4) // 2
    return len(ends), seams, [who["door", k][0] for k in range(4)]


def met(depth, a, c, step=1.):
    """An electron and a positron that come in by two outer seams, one after the other: what the other order counts, in the lowest state of the two."""
    n, seams, doors = nested(depth)
    hop = np.zeros((n, n))
    for x, y in seams:
        hop[x, y] = hop[y, x] = -step
    later = lambda k, l, first: (a if l > k else c if l == k and first else 1)         # an end at k counts the other one, at l, if that comes after it in the row; electron first at a corner
    h = np.zeros((n * n, n * n))
    for l in range(n):                                          # the electron goes, the positron stays at l
        s = np.array([later(k, l, True) for k in range(n)], float)
        h[np.ix_(np.arange(n) * n + l, np.arange(n) * n + l)] += hop * np.outer(s, s)
    for k in range(n):
        s = np.array([later(l, k, False) for l in range(n)], float)
        h[np.ix_(k * n + np.arange(n), k * n + np.arange(n))] += hop * np.outer(s, s)
    w, v = np.linalg.eigh(h)
    one = np.abs(np.linalg.eigh(hop)[1][:, 0]) if n > 1 else np.ones(1)
    low = v[:, w < w[0] + 1e-9]
    got = []
    for i, j in itertools.permutations(doors if n > 1 else [0, 0], 2):
        first = np.zeros(n * n)                                 # the electron is spread out, then the positron comes in at j
        for k in range(n):
            first[k * n + j] = one[k] * later(j, k, False)
        second = np.zeros(n * n)                                # the positron is spread out, then the electron comes in at i
        for l in range(n):
            second[i * n + l] = one[l] * later(i, l, True)
        A, B = low.T @ first * one[i], low.T @ second * one[j]
        got.append(float(A @ B / (A @ A)))
    return n, got, low.shape[1], float(w[0])


def onerule():
    out = {}
    for name, a, c in (("---", -1, -1), ("--+", -1, 1), ("+-+", 1, 1), ("+--", 1, -1)):
        for depth in (0, 1, 2):
            n, got, many, e = met(depth, a, c)
            out[f"{name} {n}"] = dict(sign=got, states=many, level=e)
            print(f"way ({name}), {n} corners for one: the other order counts {np.min(got):+.4f} to {np.max(got):+.4f}; {many} lowest state(s) at {e:.4f} steps")
    save("recut_onerule.json", out)


def sums():
    """What the lines Q2491 to Q2494 ask for, from both foams."""
    drifts, births = ([r for kind in ("evened", "fell") for r in load(f"recut_{what}_{kind}_24_1.json")["rows"]] for what in ("drift", "born"))
    said = lambda x, unit="", d=3: f"{np.min(x):.{d}f} to {np.max(x):.{d}f}{unit}, {np.median(x):.{d}f} in the middle"
    low, chance, room, wrong = ([r[k] for r in drifts] for k in ("lower", "chance", "empty", "wrong"))
    new = [r["lower"] for r in births]
    print(f"{len(low)} swaps, the flicker lies lower once the wall is open, by {said(low, ' pairs')}; within 0.8 to 3: {np.mean([.8 <= x <= 3 for x in low]):.2f}")
    print(f"{len(new)} new voxels at corners: lower by {said(new, ' pairs')}; within 3 to 10: {np.mean([3 <= x <= 10 for x in new]):.2f}")
    print(f"with steps by the triangle over the length, at the swap itself the level jumps by {np.abs([r['over_length'] for r in drifts]).max():.1e} pairs at the most, "
          f"at a new voxel by {np.abs([r['over_length'] for r in births]).max():.1e}")
    alone_ = [r for kind in ("evened", "fell") for r in load(f"recut_alone_{kind}_24_1.json")]
    k = 5                                                       # the first half of the points: before the wall opens
    rise, fall = [r["length"][k] - min(r["length"][:k]) for r in alone_], [r["length"][k - 1] - min(r["length"][k:]) for r in alone_]
    print(f"{len(alone_)} swaps, each by itself, the two voxels up to 0.1 closer or farther: on the way to the swap the level climbs by {said(rise, ' pairs')}; once the wall is open it falls by "
          f"{said(fall, ' pairs')}")
    print(f"swaps at once, no end in the place: one kind's flicker is found at rest with a chance of {said(chance)}, that of 24 kinds with {np.median(chance) ** 24:.1e}; "
          f"chance that no end of one kind is in the place {said(room)}")
    print(f"one new seam of the wrong sign costs {said(wrong, ' pairs')}")
    print(f"joules, one kind, voxels 3.5e-29 m apart, a pair {PAIR_J:.0f} J: swap {said(np.array(low) * PAIR_J, d=0)}; new voxel {said(np.array(new) * PAIR_J, d=0)}; wrong seam {said(np.array(wrong) * PAIR_J, d=0)}")


def check():
    """Two filled seas drawn by lot, five and six of ten and twelve levels: the overlap against a sum over all states."""
    rng = np.random.default_rng(7)
    worst = 0
    for _ in range(20):
        # a: 6 outside rows, 2 "down" rows filled, 1 "up" row empty; b: 6 outside, 3 down, 1 up
        fa, fb = 5, 6
        A = np.linalg.qr(rng.normal(size=(9, fa)) + 1j * rng.normal(size=(9, fa)))[0]
        B = np.linalg.qr(rng.normal(size=(10, fb)) + 1j * rng.normal(size=(10, fb)))[0]
        fast = overlap(A, B, np.arange(6), np.arange(6), np.array([6, 7]), np.array([6, 7, 8]))
        slow = sum(np.linalg.det(A[list(k) + [6, 7]]) * np.linalg.det(B[list(k) + [6, 7, 8]]).conj() for k in itertools.combinations(range(6), 3))
        chance = sum(abs(np.linalg.det(A[list(k) + [6, 7]])) ** 2 for k in itertools.combinations(range(6), 3))
        worst = max(worst, abs(fast - abs(slow)), abs(chance - empty_chance(A, np.array([8]), np.array([6, 7]))))
    f, _ = cut(*points("fell", 24, 1))
    turn, row = rng.random(len(f["a"])) < .5, rng.permutation(len(f["a"]))
    g = dict(f, a=np.where(turn, f["b"], f["a"])[row], b=np.where(turn, f["a"], f["b"])[row], dir=(f["dir"] * np.where(turn, -1, 1)[:, None])[row], area=f["area"][row], gap=f["gap"][row])
    (A, sa), (B, sb) = level(f), level(g)
    off = np.abs(matrix(A, np.ones(len(turn)), *sa) - matrix(B, np.ones(len(turn)), *sb)).max()
    print(f"seams in another row, half of them from their other end: the matrix is off by {off:.1e} at most")
    assert off < 1e-12
    print(f"overlap and chance of two seas drawn by lot, against sums over all states: off by {worst:.1e} at most")
    assert worst < 1e-10


if __name__ == "__main__":
    what, arg = sys.argv[1], sys.argv[2:]
    if what in ("signs", "weight", "onerule", "both", "toss", "sums", "check"):
        globals()[what]()
    else:
        globals()[what](arg[0], *map(int, arg[1:]))
