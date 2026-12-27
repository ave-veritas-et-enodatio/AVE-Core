"""Does the flip rule still cost the vacuum least at uneven corners, whose seams pull by their triangles? (question 157q, Q2477 to Q2486)

Usage: co_uneven.py hand                                  the table worked by hand against levels in the fourth order; pulls, steps and directions by lot (Q2477)
       co_uneven.py corners voxels                        how often a corner of a big foam breaks one of the two conditions of the table (Q2478)
       co_uneven.py signs kind voxels seed tie            the flip rule by itself, exact: the ring sign of one seam turned over, a positron's sign at one seam turned over,
                                                          and then all seams that gain by it, one after the other, until none does (Q2479, Q2480)
       co_uneven.py rivals kind voxels seed tie times part of      against the rivals (--+) and (+-+), all connected pieces of up to three seams (Q2481, Q2482)
       co_uneven.py net draw tie way mirror part of       the skewed voxel many times side by side, an endless net: against one rival, all pieces of up to four seams (after the lines)
       co_uneven.py swap step way mirror                  one seam of the even net of four ports passes an end on this much more strongly, as where two voxels are about to swap
                                                          neighbors: how far does the rival lie above the flip rule at its two corners? (after the lines)
       co_uneven.py gone step ...                         the same seam in closed nets of four ports: what the flip rule gains, exact, if positrons step the other way at it alone,
                                                          and that number in a net without end (after the lines)
       co_uneven.py rooms voxels                          why some corners break the first condition by the triangle, and the angles between a corner's seams (after the lines)
       co_uneven.py creep kind voxels seed tie            how an electron and a positron run if positrons step the other way at all seams that gain by it; asks for the outputs
                                                          of signs (after the lines)
       co_uneven.py box draw tie way mirror sets          one skewed Kelvin voxel closed on itself, in full (Q2483), the flip rule at all its 128 sets of ring signs. sets: every, for the even
                                                          voxel (one of each group that goes into each other when it is turned); low 12: the 12 of all 128 that lie lowest by a quick look, with
                                                          states of up to four pairs; none: the flip rule only. draw strong100: the even voxel, and one seam has a step of 100 (after the lines)
       co_uneven.py ports kind voxels seed tie draw       very many kinds, ports that can give way, and ports held at a third about their own crooked seams (Q2484, Q2485)
       co_uneven.py pack                                  the many parts of rivals and net put together: what each number of seams adds, for the foam and corner by corner
       co_uneven.py fog voxels boxes                      does a fast electron run as freely with either tie? Test 7's sum, handoff/ho_fog.py (after the lines)
kind: evened, fell (handoff/ho_net.py), kelvin (good order). seed: which foam. tie: area (a step is 0.75 of the pull) or length (0.75 of the pull on Kelvin's foam and
larger as the seam is shorter). times: 1, the price at which the longest wave costs nothing at all, or 2, twice that.
Pull of a seam: half the triangle's area over the root of the rooms of its two corners. Unit: a pair on an even foam of Kelvin's kind. Energies for one corner.
Two spins, one kind of particle and its opposite. Way and mirror as in co_signs.py.
"""
import ctypes
import itertools
import json
import os
import sys

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh

sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "handoff"))
import co_wind                                                                                                # noqa: E402
import ho_net                                                                                                 # noqa: E402
from co_common import OUT, load, save                                                                         # noqa: E402
from co_settle import Net, kelvin                                                                             # noqa: E402
from co_signs import PORTS, Ends, fourth                                                                      # noqa: E402
from co_twist import kernel                                                                                   # noqa: E402

LONG, AREA = 2 ** (1 / 3) * np.sqrt(2) / 4, 2 ** (2 / 3) * np.sqrt(2) / 4             # seam and triangle of Kelvin's foam, voxels of room 1
PAIR = .5 * AREA * 6                                                                  # its pull, in beats
STEP = .75
RIVALS = [("--+", 1), ("--+", -1), ("+-+", 1), ("+-+", -1)]


def strengths(net, area, length, room, tie, times=1.):
    """Pull and step of each seam, price of each corner."""
    a, b = np.array(net.seams).T
    pair = .5 * area / np.sqrt(room[a] * room[b]) / PAIR
    step = STEP * pair * (1 if tie == "area" else LONG / length)
    price = np.zeros(net.n)
    np.add.at(price, a, step * np.sqrt(room[b] / room[a]))
    np.add.at(price, b, step * np.sqrt(room[a] / room[b]))
    return step, pair, times * price


def foam(kind, voxels, seed, tie, times=1.):
    """A foam without order as a net: seams with their own directions, pulls by their triangles."""
    f = ho_net.foam(kind, voxels, seed)
    net = Net(f["N"], [(int(x), int(y)) for x, y in zip(f["a"], f["b"])], list(f["n"]))
    return net, strengths(net, f["w"], f["length"], f["room"], tie, times), f["length"]


def skewed(draw, tie, times=1., much=.2):
    """One Kelvin voxel closed on itself, its lattice stretched and sheared by lot: the same corners, seams and walls, and every corner has a sixth of the voxel."""
    net, rng = kelvin(), np.random.default_rng([157, 40, draw])
    lattice = [np.array(p) for p in itertools.product(range(-4, 9, 2), repeat=3) if len({x % 4 for x in p}) == 1]
    base = np.array([(-2, 2, 2), (2, -2, 2), (2, 2, -2), (-2, -2, -2)])
    while True:                                                                        # the walls stay the same as long as these four stand wider than a right angle
        A = np.eye(3) + much * rng.normal(size=(3, 3))
        A = A / abs(np.linalg.det(A)) ** (1 / 3)
        dots = (base @ A.T) @ (base @ A.T).T
        if (dots[np.triu_indices(4, 1)] < 0).all():
            break
    if draw == 0:
        A = np.eye(3)

    def middle(p):                                                                     # of the ball through a corner's four voxels, and these
        four = sorted(lattice, key=lambda q: ((q - p) ** 2).sum())[:4]
        assert np.ptp([((q - p) ** 2).sum() for q in four]) < 1e-9
        q = np.array(four) @ A.T
        return np.linalg.solve(2 * (q[1:] - q[0]), (q[1:] ** 2).sum(1) - (q[0] ** 2).sum()), {tuple(x) for x in four}
    places = sorted({min(tuple(int(x) % 4 for x in np.array(p) + t) for t in ((0, 0, 0), (2, 2, 2))) for p in itertools.product(range(4), repeat=3)
                     if sorted(x % 4 for x in p) in ([0, 1, 2], [0, 2, 3])})
    way, length, area, size = [], [], [], 32 ** (1 / 3)                                # a voxel has the room 32 in quarters of the cube
    for (i, j), d in zip(net.seams, net.way):
        (c, four), (e, other) = middle(np.array(places[i])), middle(np.array(places[i]) + d)
        three = [A @ np.array(x) for x in four & other]
        s = .5 * np.cross(three[1] - three[0], three[2] - three[0])
        s = s * np.sign(s @ (e - c))
        assert len(three) == 3 and abs(np.linalg.norm(np.cross(s, e - c))) < 1e-9
        way.append(s / np.linalg.norm(s)), length.append(np.linalg.norm(e - c) / size), area.append(np.linalg.norm(s) / size ** 2)
    out = Net(6, net.seams, way, net.walls)
    return out, strengths(out, np.array(area), np.array(length), np.full(6, 1 / 6), tie, times), np.array(length)


SIDE = 3                                                                              # voxels each way in the endless net: no piece of four seams reaches round


def endless(draw, tie):
    """The skewed voxel many times side by side: for each copy its 6 corners and 12 seams, in the same order."""
    net, (step, pair, price), length = skewed(draw, tie)
    places = sorted({min(tuple(int(x) % 4 for x in np.array(p) + t) for t in ((0, 0, 0), (2, 2, 2))) for p in itertools.product(range(4), repeat=3)
                     if sorted(x % 4 for x in p) in ([0, 1, 2], [0, 2, 3])})
    lattice, seams = np.linalg.inv(np.array([(-2, 2, 2), (2, -2, 2), (2, 2, -2)], float)), []
    for cell in itertools.product(range(SIDE), repeat=3):
        for (i, j), d in zip(net.seams, kelvin().way):
            over = np.rint((np.array(places[i]) + d - places[j]) @ lattice).astype(int)    # into which neighbor the seam runs
            other = (np.array(cell) + over) % SIDE
            seams.append((6 * int(np.dot(cell, (SIDE ** 2, SIDE, 1))) + i, 6 * int(np.dot(other, (SIDE ** 2, SIDE, 1))) + j))
    many = SIDE ** 3
    return Net(6 * many, seams, net.way * many), (np.tile(step, many), np.tile(pair, many), np.tile(price, many)), np.tile(length, many)


def home(piece):
    """One name for a piece of the endless net and all its copies."""
    voxel, out = np.array(np.unravel_index(np.array(piece) // 12, (SIDE,) * 3)).T, []
    for v in voxel:
        out.append(tuple(sorted((12 * ((voxel - v) % SIDE @ (SIDE ** 2, SIDE, 1)) + np.array(piece) % 12).tolist())))
    return min(out)


def matrix(net, s, step, pair, price, mirror=1, on=None):
    """Ends that exclude, as one matrix: electrons up and down at each corner, then positrons as holes. mirror: a positron's sign, for all seams or for each one.
    on: what a wave gains on its way along each seam."""
    n, (a, b), m = net.n, np.array(net.seams).T, np.arange(2)
    on = np.ones(len(a)) if on is None else on
    h = np.diag(np.r_[np.repeat(price, 2), -np.repeat(price, 2)]).astype(complex)
    x = (s * pair)[:, None, None] * np.array(net.turn)
    for k in m:
        for f, t in ((0, -s * step), (2 * n, mirror * s * step)):
            np.add.at(h, (f + 2 * b + k, f + 2 * a + k), t * on)
            np.add.at(h, (f + 2 * a + k, f + 2 * b + k), t * np.conj(on))
        for l in m:
            for i, j, sign, w in ((a, b, 1, np.conj(on)), (b, a, -1, on)):
                np.add.at(h, (2 * i + k, 2 * n + 2 * j + l), sign * x[:, k, l] * w)
                np.add.at(h, (2 * n + 2 * j + l, 2 * i + k), sign * x[:, k, l].conj() * np.conj(w))
    return h


def free(net, s, step, pair, price, mirror=1):
    """Lowest level of ends that exclude, and the least that one more costs."""
    w = np.linalg.eigvalsh(matrix(net, s, step, pair, price, mirror))
    return float((w[w < 0].sum() + 2 * np.sum(price)) / net.n), float(np.abs(w).min())


# ---------------------------------------------------------------- by hand

def table(net, step, pair):
    """For every corner the square P of its uneven pull and R and Q, and with them how far each way lies above the flip rule with positrons alike."""
    P, R, Q = np.zeros((net.n, 3)), np.zeros(net.n), np.zeros(net.n)
    many = [[] for _ in range(net.n)]
    for e, (a, b) in enumerate(net.seams):
        n = np.array(net.way[e]) / np.linalg.norm(net.way[e])
        P[a] += pair[e] * step[e] * n
        P[b] -= pair[e] * step[e] * n
        for c in (a, b):
            R[c] += (pair[e] * step[e]) ** 2
            many[c].append(pair[e] ** 2)
    for c, g in enumerate(many):
        Q[c] = (sum(g) ** 2 - sum(x * x for x in g)) / 2
    P = (P ** 2).sum(1)
    return P, R, Q, {("---", 1): 0 * R, ("---", -1): R - 2 * P, ("--+", 1): 2 * Q - P, ("--+", -1): 2 * Q + R - P, ("+--", 1): 3 * Q + R - P, ("+--", -1): 3 * Q - P,
                     ("+-+", 1): Q + R - 2 * P, ("+-+", -1): Q}


def dear(net, step, pair, way, mirror):
    """What stands before one over the price to the third power, all prices alike (co_signs.costly with uneven seams)."""
    t = Ends(net, way)
    V, ends = t.crossings(np.ones(len(net.seams)), step, pair, mirror), sum(t.at).astype(float)
    empty = np.zeros((1, len(ends), 1), complex)
    empty[0, np.flatnonzero(ends == 0)[0], 0] = 1
    return fourth(V.__matmul__, ends, empty)


# ---------------------------------------------------------------- piece by piece

FORMS = {1: [("one", [(0, 1)])], 2: [("two", [(0, 1), (1, 2)])], 3: [("path", [(0, 1), (1, 2), (2, 3)]), ("star", [(0, 1), (0, 2), (0, 3)]), ("ring", [(0, 1), (1, 2), (2, 0)])],
         4: [("long", [(0, 1), (1, 2), (2, 3), (3, 4)]), ("fork", [(0, 1), (0, 2), (0, 3), (3, 4)]), ("cross", [(0, 1), (0, 2), (0, 3), (0, 4)]), ("tail", [(0, 1), (1, 2), (2, 0), (0, 3)]), ("square", [(0, 1), (1, 2), (2, 3), (3, 0)])]}
HOW_MANY = {name: np.bincount(np.ravel(form)).tolist() for size in FORMS.values() for name, form in size}      # seams at each of a form's corners
MANY = {name: sorted(x) for name, x in HOW_MANY.items()}
CLOSED = {name for name, x in HOW_MANY.items() if 2 * len(x) == sum(x)}


def connected_pieces(net, most=3):
    """All connected sets of up to so many seams, each with the corners in the order in which its form names them, and for each seam its way round."""
    at = [[] for _ in range(net.n)]
    for e, (a, b) in enumerate(net.seams):
        at[a].append(e), at[b].append(e)
    now, out = {frozenset([e]) for e in range(len(net.seams))}, []
    for size in range(1, most + 1):
        for x in sorted(map(sorted, now)):
            out.append(tuple(x))
        now = {x | {f} for x in now for e in x for c in net.seams[e] for f in at[c] if f not in x}
    return out


def named(net, piece):
    """Which form a piece has: its name, its corners in order, its seams in order and whether each runs the way the form says."""
    seams = [set(net.seams[e]) for e in piece]
    corners = sorted(set().union(*seams))
    many = [sum(c in x for x in seams) for c in corners]
    for name, form in FORMS[len(piece)]:
        if MANY[name] != sorted(many):
            continue
        for order in itertools.permutations(corners):
            if [many[corners.index(c)] for c in order] == HOW_MANY[name] and all(set((order[i], order[j])) in seams for i, j in form):
                use = [piece[seams.index(set((order[i], order[j])))] for i, j in form]
                return name, order, use, np.array([1 if net.seams[e][0] == order[i] else -1 for (i, j), e in zip(form, use)])
    raise ValueError(piece)


class Pieces:
    """The states of each form are listed once for each way and used again for every piece of that form."""

    def __init__(self):
        rng = np.random.default_rng(1)
        self.form = {name: Net(1 + max(c for x in form for c in x), form, list(rng.normal(size=(len(form), 3)))) for size in FORMS.values() for name, form in size}
        self.ends = {}

    def level(self, name, order, use, sign, net, step, pair, price, way, mirror):
        """Level of one piece. A closed ring takes the better of its two signs."""
        small, at = self.form[name], list(order)
        small.turn = [g * net.turn[e] for g, e in zip(sign, use)]
        signs = [np.ones(len(use))] + [np.r_[-1., np.ones(len(use) - 1)]] * (name in CLOSED)
        if way == "---":
            return [free(small, s, step[use], pair[use], price[at], mirror)[0] * small.n for s in signs]
        if (name, way) not in self.ends:
            self.ends[name, way] = Ends(small, way)
        t = self.ends[name, way]
        if small.n != 3:
            return [t.energy(s, step[use], pair[use], price[at], mirror) * small.n for s in signs]
        still = sp.diags(sum(p * a for p, a in zip(price[at], t.at)).astype(float))    # 924 states: ten times as fast as all their levels at once
        return [float(eigsh(t.crossings(s, step[use], pair[use], mirror) + still, k=1, which="SA", return_eigenvectors=False)[0]) for s in signs]


def all_levels(net, step, pair, price, part, of, rivals=RIVALS, sizes=(1, 2, 3), pieces=None):
    """For every piece with so many seams the level of the flip rule and of the rivals."""
    P, out = Pieces(), []
    for k, piece in enumerate(pieces or [x for x in connected_pieces(net, max(sizes)) if len(x) in sizes]):
        if k % of == part:
            name, order, use, sign = named(net, piece)
            got = [P.level(name, order, use, sign, net, step, pair, price, way, mirror) for way, mirror in [("---", 1)] + list(rivals)]
            out.append(dict(seams=list(piece), form=name, corners=[int(c) for c in order], level=[min(w) for w in got], turned=[len(w) > 1 and w[1] < w[0] for w in got]))
    return out


def summed(rows, n, name=tuple):
    """What each number of seams adds, for one corner: [flip, rivals ...] for one, two, three seams and so on, and how that is shared out among the corners.
    In the endless net (n = 6, name = home) each piece stands for all its copies, and only the first is of use."""
    level, wide = {tuple(r["seams"]): np.array(r["level"]) for r in rows}, len(rows[0]["level"])
    most = max(len(x) for x in level)
    own, by, share = {}, np.zeros((most, wide)), np.zeros((most, wide, n))
    for r in sorted(rows, key=lambda r: len(r["seams"])):
        x = tuple(r["seams"])
        own[x] = level[x] - sum((own[name(y)] for size in range(1, len(x)) for y in itertools.combinations(x, size) if name(y) in own), np.zeros(wide))
        by[len(x) - 1] += own[x] / n
        share[len(x) - 1][:, np.array(r["corners"]) % n] += own[x][:, None] / len(r["corners"])
    return by, share


# ---------------------------------------------------------------- a seam that is all but gone (after the lines)

def two_corners(most=3, deep=4):
    """The net of four ports round one seam, number 0: its two corners, all that lies up to four seams away, all pieces that touch one of the two with up to so many
    other seams, and the twelve ways to turn and mirror the net that leave that seam in its place."""
    def round_about(p):
        return [tuple(int(x) for x in np.array(p) + (d if sum(p) % 2 == 0 else -d)) for d in PORTS]
    first, places = ((0, 0, 0), (1, 1, 1)), {(0, 0, 0): 0, (1, 1, 1): 1}
    edge = list(places)
    for _ in range(deep):
        edge = list(dict.fromkeys(q for p in edge for q in round_about(p) if q not in places))
        places.update({q: len(places) + k for k, q in enumerate(edge)})
    seams = [first] + sorted({(p, q) for p in places if sum(p) % 2 == 0 for q in round_about(p) if q in places} - {first})
    net = Net(len(places), [(places[p], places[q]) for p, q in seams], [np.subtract(q, p) / 3 ** .5 for p, q in seams])
    number, turns = {frozenset(x): e for e, x in enumerate(seams)}, []
    for order in itertools.permutations(range(3)):
        for over in (False, True):
            turns.append(np.array([number[frozenset(tuple(1 - p[k] if over else p[k] for k in order) for p in x)] for x in seams]))
    at = [[] for _ in range(net.n)]
    for e, (a, b) in enumerate(net.seams):
        at[a].append(e), at[b].append(e)
    now = {frozenset([e]) for e in at[0] + at[1]}
    pieces = set(now)
    while now:
        now = {y for x in now for e in x for c in net.seams[e] for f in at[c] if f not in x for y in [x | {f}] if len(y - {0}) <= most} - pieces
        pieces |= now
    return net, turns, pieces


def hangs_together(net, seams):
    reach, left = set(net.seams[seams[0]]), set(seams[1:])
    while True:
        more = {e for e in left if reach & set(net.seams[e])}
        if not more:
            return not left
        left -= more
        reach |= {c for e in more for c in net.seams[e]}


def swap(strong, way, mirror, most=3):
    """Flip rule, rival, and the flip rule with positrons that step the other way at the strong seam alone: levels at a corner of that seam, by how many other
    seams the pieces have (the strong one comes along for free)."""
    net, turns, pieces = two_corners(most)
    step, pair, price = np.full(len(net.seams), STEP), np.ones(len(net.seams)), np.full(net.n, 4 * STEP)
    step[0], price[:2] = strong, 3 * STEP + strong
    P, own = Pieces(), {}

    def adds(x):
        x = min(tuple(sorted(t[list(x)].tolist())) for t in turns)
        if x not in own:
            name, order, use, sign = named(net, x)
            level = np.array([min(P.level(name, order, use, sign, net, step, pair, price, w, m)) for w, m in (("---", 1), (way, mirror), ("---", np.where(np.array(use) == 0, -1., 1.)))])
            own[x] = level - sum((adds(y) for size in range(1, len(x)) for y in itertools.combinations(x, size) if hangs_together(net, y)), np.zeros(3))
        return own[x]
    by = np.zeros((most + 1, 3))
    for x in pieces:
        corners = {c for e in x for c in net.seams[e]}
        by[len(x - {0})] += adds(x) * len(corners & {0, 1}) / len(corners) / 2
    return np.cumsum(by, 0), len(pieces), len(own)


def one_strong(strong, side):
    """The same seam in a closed net of four ports, side cells each way: the flip rule's exact level in all, positrons alike, and stepping the other way at that seam."""
    number = lambda cell, half: 2 * int(np.dot(np.mod(cell, side), (side ** 2, side, 1))) + half
    seams = [(number(c, 0), number(np.array(c) - s, 1)) for c in itertools.product(range(side), repeat=3) for s in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))]
    net = Net(2 * side ** 3, seams, [d / 3 ** .5 for d in np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)])] * side ** 3)
    one, step, price = np.ones(len(seams)), np.full(len(seams), STEP), np.full(net.n, 4 * STEP)
    step[0], price[list(seams[0])] = strong, 3 * STEP + strong
    there = one.copy()
    there[0] = -1
    return [free(net, one, step, one, price, x)[0] * net.n for x in (one, there)]


def wave(net, step, pair, price, length, mirror, k):
    """What a wave of ends that exclude costs, wave vector k: the electron's lowest and the positron's."""
    w = np.linalg.eigvalsh(matrix(net, np.ones(len(step)), step, pair, price, mirror, np.exp(1j * (np.array(net.way) * length[:, None]) @ k)))
    return [float(w[w > -1e-12].min()), float(-w[w < 1e-12].max())]


# ---------------------------------------------------------------- one voxel closed on itself, in full

KERNEL = """
void crossings(int rows, const int *start, const int *place, const short *code, const int *start2, const int *place2, const short *code2, const float *val, const float *still, const float *x, float *out) {
    for (int r = 0; r < rows; r++) {
        float a = still[r] * x[2L * r], b = still[r] * x[2L * r + 1];
        for (int k = start[r]; k < start[r + 1]; k++) { const float *v = val + 2 * code[k], *z = x + 2L * place[k]; a += v[0] * z[0] - v[1] * z[1]; b += v[0] * z[1] + v[1] * z[0]; }
        for (int k = start2[r]; k < start2[r + 1]; k++) { const float *v = val + 2 * code2[k], *z = x + 2L * place2[k]; a += v[0] * z[0] + v[1] * z[1]; b += v[0] * z[1] - v[1] * z[0]; }
        out[2L * r] = a; out[2L * r + 1] = b;
    }
}
"""


class Whole(Ends):
    """All states of a whole voxel. The crossings are kept once, as places and codes; only the numbers that the codes stand for go with the ring signs."""

    def __init__(self, net, way, close=.03, most=None):
        super().__init__(net, way, most)
        n, self.close = len(self.states), close
        back = sp.csr_matrix((self.code + np.int16(1), self.place, self.start), shape=(n, n)).T.tocsr()
        self.lists = [self.start, self.place, self.code, back.indptr.astype(np.int32), back.indices.astype(np.int32), (back.data - 1).astype(np.int16)]
        self.run = kernel(KERNEL, "crossings")

    def energy(self, s, step, pair, price, mirror=1):
        """Lanczos' way with three vectors, from a start by lot that has few dear ends. The level is off by the square of close over the next gap, for all corners together."""
        many, val = len(self.states), self.numbers(s, step, pair, mirror)
        still = sum(p * a for p, a in zip(price, self.at)).astype(np.float32)
        dot = lambda p, q: float((p.real * q.real).sum(dtype=float) + (p.imag * q.imag).sum(dtype=float))
        rng = np.random.default_rng(5)
        v = ((rng.normal(size=many) + 1j * rng.normal(size=many)) * np.exp(-still / 4)).astype(np.complex64)
        v /= np.float32(dot(v, v) ** .5)
        old, u, a, b = np.zeros_like(v), np.empty_like(v), [], []
        for k in range(400):
            self.run(ctypes.c_int(many), *(x.ctypes.data_as(ctypes.c_void_p) for x in (*self.lists, val, still, v, u)))
            a.append(dot(v, u))
            u -= np.float32(a[-1]) * v
            if b:
                u -= np.float32(b[-1]) * old
            b.append(dot(u, u) ** .5)
            if k > 9 and k % 2 == 0:
                e, x = np.linalg.eigh(np.diag(a) + np.diag(b[:-1], 1) + np.diag(b[:-1], -1))
                if b[-1] * abs(x[-1, 0]) < self.close:
                    return float(e[0]) / self.net.n
            old, v = v, u / np.float32(b[-1])
        raise RuntimeError("no level found")


def text(s):
    return "".join("+" if x > 0 else "-" for x in s)


def tidy(net, s):
    """The same ring signs, with a plus on every seam of a tree that reaches all corners: one name for all sets that differ by signs at corners only."""
    sign, s = {0: 1}, np.array(s)
    while len(sign) < net.n:
        for e, (a, b) in enumerate(net.seams):
            if e not in net.free and (a in sign) != (b in sign):
                k, m = (a, b) if a in sign else (b, a)
                sign[m] = sign[k] * s[e]
    return tuple(int(sign[a] * x * sign[b]) for x, (a, b) in zip(s, net.seams))


def signs(t):
    return tuple(1 if x == "+" else -1 for x in t)


def alike(net, quarter):
    """The 128 sets of ring signs of the even voxel, sorted into those that go into each other when the voxel is turned or mirrored onto itself. quarter: a
    crossing counts a quarter of a cycle, forward one way and back the other, so a seam whose arrow comes out turned round gets a minus."""
    way, home = [np.array(d) for d in kelvin().way], lambda p: min(tuple(int(x) % 4 for x in np.array(p) + t) for t in ((0, 0, 0), (2, 2, 2)))
    places = sorted({home(p) for p in itertools.product(range(4), repeat=3) if sorted(p) in ([0, 1, 2], [0, 2, 3])})
    seam = {(a, tuple(d)): (e, 1) for e, ((a, _), d) in enumerate(zip(net.seams, way))} | {(b, tuple(-d)): (e, -1) for e, ((_, b), d) in enumerate(zip(net.seams, way))}
    onto = set()
    for order, sign, t in itertools.product(itertools.permutations(range(3)), itertools.product((1, -1), repeat=3), itertools.product(range(4), repeat=3)):
        turn = np.zeros((3, 3), int)
        turn[range(3), order] = sign
        to = [home(turn @ np.array(p) + t) for p in places]
        if set(to) == set(places) and all((places.index(to[a]), tuple(turn @ d)) in seam for (a, _), d in zip(net.seams, way)):
            onto.add(tuple(seam[places.index(to[a]), tuple(turn @ d)] for (a, _), d in zip(net.seams, way)))
    left, out = {tidy(net, s) for s in net.choices()}, []
    while left:
        s, group = min(left), set()
        for m in onto:
            t = np.ones(len(s), int)
            for x, (f, arrow) in zip(s, m):
                t[f] = x * (arrow if quarter else 1)
            group.add(tidy(net, t))
        left -= group
        out.append(sorted(group))
    return out


def quick_look(net, way, mirror, step, pair, price):
    """All 128 sets of ring signs, lowest first, by levels with up to four electrons and four positrons in the voxel (they come out some thousandth too high at most)."""
    t = Whole(net, way, close=.1, most=4)
    level = {tidy(net, s): t.energy(s, step, pair, price, mirror) for s in net.choices()}
    return sorted(level.items(), key=lambda x: x[1])


def pack():
    """The parts of rivals and net put together. For each: what one, two, three (and four) seams add, for the flip rule and each rival; for a foam corner by corner, too."""
    parts, out = {}, []
    for f in sorted(OUT.glob("uneven_rivals_*.json")) + sorted(OUT.glob("uneven_net_*.json")):
        d = json.loads(f.read_text())
        what = f.name.split("_")[1]
        key = (what, d["draw"], d["tie"], *d["rival"]) if what == "net" else (what, d["kind"], d["seed"], d["tie"], d["times"])
        parts.setdefault(key, [d, []])[1].extend(d["rows"])
    for (what, *_), (d, rows) in parts.items():
        rivals, many = [tuple(d["rival"])] if what == "net" else RIVALS, d.get("corners", 6)
        by, share = summed(rows, many, home if what == "net" else tuple)
        row = dict(what=what, rivals=rivals, corners=many, pieces=len(rows), by=by.tolist(), **{k: d[k] for k in ("kind", "voxels", "seed", "draw", "tie", "times", "exact") if k in d})
        if what == "rivals":
            net, (_, _, price), length = foam(d["kind"], d["voxels"], d["seed"], d["tie"], d["times"])
            row.update(share=share.round(6).tolist(), prices=np.percentile(price, [25, 50, 75]).tolist(), short=[float(min(x for x, c in zip(length, net.seams) if k in c)) for k in range(many)])
        out.append(row)
        print({k: v for k, v in row.items() if k not in ("by", "share", "short", "rivals")}, "higher by, with up to so many seams:", {f"({w}) {m:+d}": x.round(4).tolist() for (w, m), x in zip(rivals, (np.cumsum(by, 0)[:, 1:] - np.cumsum(by, 0)[:, :1]).T)}, flush=True)
    save("uneven_sums.json", out)


# ----------------------------------------------------------------

if __name__ == "__main__":
    what, arg = sys.argv[1], sys.argv[2:]
    if what == "pack":
        pack()
        sys.exit()
    name, rows = f"uneven_{'_'.join(sys.argv[1:])}.json".replace("+", "p").replace("---", "mmm").replace("--", "mm"), []
    if what == "hand":
        for draw in range(12):
            rng = np.random.default_rng([157, 41, draw])
            star = draw % 3 < 2
            way = rng.normal(size=(4 if star else 3, 3))
            if star and draw % 3 == 0:                                                 # four pulls that cancel, steps by lot
                way[3] = -way[:3].sum(0)
            net = Net(5, [(0, k) for k in range(1, 5)], list(way)) if star else Net(4, [(0, 1), (1, 2), (2, 3)], list(way))
            pair, step = np.linalg.norm(way, axis=1) / 1.6, rng.uniform(.1, 2, len(way))
            base, hand = dear(net, step, pair, "---", 1), table(net, step, pair)[3]
            off = {f"{w} {m:+d}": [dear(net, step, pair, w, m) - base, float(hand[w, m].sum())] for w, m in hand if (w, m) != ("---", 1)}
            rows.append(dict(draw=draw, net="star" if star else "path", off=off))
            print(draw, rows[-1]["net"], {k: [round(x, 6) for x in v] for k, v in off.items()}, "largest difference", f"{max(abs(a - b) for a, b in off.values()):.1e}", flush=True)
    elif what == "corners":
        for kind, tie in itertools.product(("evened", "fell"), ("area", "length")):
            net, (step, pair, price), length = foam(kind, int(arg[0]), 7, tie)
            P, R, Q, _ = table(net, step, pair)
            short = np.full(net.n, 9.)
            for e, c in enumerate(net.seams):
                for k in c:
                    short[k] = min(short[k], length[e])
            rows.append(dict(kind=kind, tie=tie, corners=net.n, A=float((2 * P > R).mean()), B=float((P > 2 * Q).mean()), pulls=np.percentile(pair, [5, 50, 95]).tolist(), steps=np.percentile(step, [5, 50, 95]).tolist(),
                             prices=np.percentile(price, [5, 50, 95]).tolist(), short_A=float(np.median(short[2 * P > R])) if (2 * P > R).any() else None, short_B=float(np.median(short[P > 2 * Q])) if (P > 2 * Q).any() else None,
                             short=float(np.median(short)), mean=float(length.mean())))
            print(rows[-1], flush=True)
    elif what == "signs":
        net, (step, pair, price), length = foam(arg[0], int(arg[1]), int(arg[2]), arg[3])
        one = np.ones(len(net.seams))
        base, near_ = free(net, one, step, pair, price)
        ring, other = [np.array([free(net, *((np.where(np.arange(len(one)) == e, -1., 1.), step, pair, price) if q == 0 else (one, step, pair, price, np.where(np.arange(len(one)) == e, -1., 1.))))[0] for e in range(len(one))]) - base for q in (0, 1)]
        best, mirror, turned = base, one.copy(), []
        while True:                                                                    # turn over whichever seam gains most, then ask all again
            gain = np.array([free(net, one, step, pair, price, mirror * np.where(np.arange(len(one)) == e, -1., 1.))[0] for e in range(len(one))]) - best
            e = int(np.argmin(gain))
            if gain[e] > -1e-9:
                break
            best, mirror[e] = best + gain[e], -mirror[e]
            turned.append(e)
        every = free(net, one, step, pair, price, -1)[0]
        rows = dict(kind=arg[0], voxels=int(arg[1]), seed=int(arg[2]), tie=arg[3], corners=net.n, level=base, least=near_, ring=ring.tolist(), other=other.tolist(), length=length.tolist(), pair=pair.tolist(), step=step.tolist(),
                    all_other=every, best=best, turned=turned, least_best=free(net, one, step, pair, price, mirror)[1])
        lower = other < -1e-9
        print(f"{' '.join(arg)}: {net.n} corners, flip rule {base:.5f}, one more end costs at least {near_:.1e}. Ring sign of one seam over: at best {ring.min() * net.n:+.5f} pairs in all, lower at {(ring < -1e-9).sum()} of {len(one)}. "
              f"Positron's sign at one seam over: at best {other.min() * net.n:+.4f}, lower at {lower.sum()} ({(length[lower] < length.mean()).sum()} of them shorter than the mean). At all seams: {every - base:+.4f} a corner. "
              f"Where it gains, one after the other: {len(turned)} seams, {best - base:+.5f} a corner", flush=True)
    elif what == "rivals":
        net, (step, pair, price), length = foam(arg[0], int(arg[1]), int(arg[2]), arg[3], float(arg[4]))
        part, of = int(arg[5]), int(arg[6])
        rows = dict(kind=arg[0], voxels=int(arg[1]), seed=int(arg[2]), tie=arg[3], times=float(arg[4]), corners=net.n, exact=free(net, np.ones(len(net.seams)), step, pair, price)[0], rows=all_levels(net, step, pair, price, part, of))
        print(f"{' '.join(arg)}: {net.n} corners, {len(rows['rows'])} pieces done", flush=True)
    elif what == "swap":
        t, pieces, sorts = swap(float(arg[0]), arg[1], int(arg[2]))
        lead, free_there = t[:, 1] - t[:, 0], t[:, 1] - t[:, 2]
        rows = dict(step=float(arg[0]), way=arg[1], mirror=int(arg[2]), flip=t[:, 0].tolist(), rival=t[:, 1].tolist(), flip_over_there=t[:, 2].tolist())
        print(f"step {arg[0]} on one seam, ({arg[1]}) positrons {int(arg[2]):+d}: {pieces} pieces of {sorts} sorts; at its corners higher by, with that seam and up to 0, 1, 2, 3 others: {lead.round(4).tolist()}, "
              f"half-way {lead[-2:].mean():+.4f}; and over the flip rule whose positrons step the other way at that seam alone, half-way {free_there[-2:].mean():+.4f}", flush=True)
    elif what == "gone":
        for x in map(float, arg):
            over = {side: float(np.diff(one_strong(x, side))[0]) for side in (5, 6, 7)}
            a, b = 1 / 6 ** 3, 1 / 7 ** 3                                              # what a closed net adds falls as one over its room
            rows.append(dict(step=x, over=over, endless=(over[7] * a - over[6] * b) / (a - b)))
            print(f"step {x:g} on one seam: positrons the other way there cost, in all, { {k: round(v, 4) for k, v in over.items()} } pairs in closed nets of so many cells each way, {rows[-1]['endless']:+.4f} in one without end", flush=True)
    elif what == "rooms":
        f = ho_net.foam("evened", int(arg[0]), 7)
        net, (step, pair, price), length = foam("evened", int(arg[0]), 7, "area")
        (a, b), n, room = np.array(net.seams).T, np.array(net.way), np.array(f["room"])
        P, R, _, _ = table(net, step, pair)
        bad, out, least, own = 2 * P > R, {}, np.full(net.n, np.inf), np.zeros(net.n)
        np.minimum.at(least, a, room[b]), np.minimum.at(least, b, room[a])
        np.add.at(own, a, pair), np.add.at(own, b, pair)
        for word, x in (("areas", f["w"]), ("pulls", pair)):
            out[word] = np.zeros((net.n, 3))
            np.add.at(out[word], a, x[:, None] * n), np.add.at(out[word], b, -x[:, None] * n)
        miss = np.linalg.norm(out["pulls"], axis=1) / own
        at = [[] for _ in range(net.n)]
        for e, (i, j) in enumerate(net.seams):
            at[i].append(n[e]), at[j].append(-n[e])
        angle = np.concatenate([np.degrees(np.arccos(np.clip((np.array(x) @ np.array(x).T)[np.triu_indices(4, 1)], -1, 1))) for x in at])
        rows = dict(corners=net.n, break_A=int(bad.sum()), areas=float(np.abs(out["areas"]).max()), miss=float(np.median(miss)), miss_A=float(np.median(miss[bad])), room=float(np.median(room / least)), room_A=float(np.median((room / least)[bad])),
                    angle=np.percentile(angle, [1, 5, 50, 95, 99]).tolist())
        print(rows, flush=True)
    elif what == "creep":
        net, (step, pair, price), length = foam(arg[0], int(arg[1]), int(arg[2]), arg[3])
        turned, way = load(f"uneven_signs_{'_'.join(arg)}.json")["turned"], np.array([.36, .48, .8])
        over = np.ones(len(length))
        over[turned] = -1
        rows = dict(kind=arg[0], voxels=int(arg[1]), seed=int(arg[2]), tie=arg[3], turned=len(turned), k=[1e-6, .05, .1, .2, .4])
        for word, m in (("alike", 1.), ("over", over)):
            rows[word] = [wave(net, step, pair, price, length, m, k * way) for k in rows["k"]]
            print(f"{' '.join(arg)}, positrons {word}" + (f" at {len(turned)} seams" if word == "over" else ""), ": k, electron, positron", [(k, *np.round(x, 5).tolist()) for k, x in zip(rows["k"], rows[word])], flush=True)
    elif what == "net":
        draw, tie, rival, part, of = int(arg[0]), arg[1], (arg[2], int(arg[3])), int(arg[4]), int(arg[5])
        net, (step, pair, price), length = endless(draw, tie)
        pieces = sorted({home(p) for p in connected_pieces(net, 4)}, key=lambda p: (len(p), p))
        rows = dict(draw=draw, tie=tie, rival=rival, rows=all_levels(net, step, pair, price, part, of, [rival], (1, 2, 3, 4), pieces))
        print(f"{' '.join(arg)}: {len(rows['rows'])} of {len(pieces)} pieces done", flush=True)
    elif what == "box":
        draw, tie, way, mirror, sets = arg[0], arg[1], arg[2], int(arg[3]), arg[4:]
        strong, draw = float(draw[6:]) if draw[:6] == "strong" else None, draw if draw[:6] == "strong" else int(draw)
        net, (step, pair, price), length = skewed(0 if strong else draw, tie)
        if strong:                                                                     # the even voxel, and one seam hands an end on so much more strongly
            step[0], price[list(net.seams[0])] = strong, 3 * STEP + strong
        flip = {tidy(net, s): free(net, np.array(s, float), step, pair, price)[0] for s in net.choices()}
        low = min(flip, key=flip.get)
        rows = dict(draw=draw, tie=tie, way=way, mirror=mirror, length=length.tolist(), pair=pair.tolist(), step=step.tolist(), price=price.tolist(), flip=flip[low], signs=text(low), rows=[])
        print(f"draw {draw}, tie by {tie}: seams {np.round(length, 3).tolist()}, pulls {np.round(pair, 3).tolist()}, steps {np.round(step, 3).tolist()}, prices {np.round(price, 3).tolist()}; flip rule at its best {flip[low]:.5f}", flush=True)
        if strong:
            over = np.r_[-1., np.ones(len(step) - 1)]
            rows["there"] = min(free(net, np.array(s, float), step, pair, price, over)[0] for s in flip)
            print(f"with positrons the other way at that seam alone the flip rule lies at {rows['there']:.5f}, {rows['there'] - flip[low]:+.5f}", flush=True)
        groups = []
        if sets == ["every"]:
            groups = alike(net, way[0] == "+")
        elif sets[0] == "low":
            look = quick_look(net, way, mirror, step, pair, price)
            rows["quick"], groups = {text(s): round(x, 6) for s, x in look}, [[s] for s, _ in look[:int(sets[1])]]
        t = Whole(net, way) if groups else None
        for like in groups:
            rows["rows"].append(dict(sets=[text(s) for s in like], level=t.energy(like[0], step, pair, price, mirror)))
            print(f"draw {draw}, tie by {tie}, ({way}) positrons {mirror:+d}, {len(like)} such sets of ring signs, {text(like[0])}: {rows['rows'][-1]['level']:.4f}, "
                  f"above the flip rule by {rows['rows'][-1]['level'] - flip[low]:.4f}", flush=True)
            save(name, rows)
    elif what == "ports":
        net, (step, pair, price), length = foam(arg[0], int(arg[1]), int(arg[2]), arg[3])
        co_wind.even = lambda *_: (step, pair, price)                                  # wind_many and held ask for their strengths here
        best = np.ones(len(net.seams))
        exact = free(net, best, step, pair, price)[0]
        third = co_wind.held(net, best, price, 120.)
        r = co_wind.wind_many(net, price, best, int(arg[4]))
        W, at = r.pop("W"), co_wind.places(net)[0]
        off = co_wind.right_angles(W[:, :, 0], net, at)[0]
        r.update(kind=arg[0], voxels=int(arg[1]), seed=int(arg[2]), tie=arg[3], draw=int(arg[4]), corners=net.n, exact=exact, third=third, overlap=off.tolist())
        r.pop("y"), r.pop("x")
        rows = r
        print(f"{' '.join(arg)}: {net.n} corners, exact flip rule {exact:.6f}; ports from nearly no turn: {r['start']:.4f} to {r['level']:.6f} in {r['rounds']} rounds, largest overlap of two ports at a corner {off.max():.4f}, "
              f"{(off < .05).sum()} of {net.n} corners at right angles; held at a third about their crooked seams {min(third):.5f}, {min(third) - exact:+.5f}", flush=True)
    elif what == "fog":
        import ho_fog
        for kind, tie in itertools.product(("evened", "fell"), ("length", "area")):    # what throws a wave of wave number k off its way: 1/way = W k^6 / 6 pi, lengths in s
            ho_fog.parts = lambda f, _: (STEP / 2 * f["w"] * (LONG / f["length"] if tie == "length" else 1), 0 * f["w"], f["room"])
            got = [ho_fog.amplitude(ho_net.foam(kind, int(arg[0]), s), "stop") for s in range(int(arg[1]))]
            W, pm = ho_fog.cloud(*(np.array([x[k] for x in got]) for k in range(3)), int(arg[0]))
            rows.append(dict(kind=kind, tie=tie, W=W, pm=pm, first=max(x[3] for x in got)))
            print(f"{kind}, tie by {tie}: W {W:.5f} +- {pm:.5f}; what the first order in k leaves over adds up to {rows[-1]['first']:.0e}", flush=True)
    save(name, rows)
