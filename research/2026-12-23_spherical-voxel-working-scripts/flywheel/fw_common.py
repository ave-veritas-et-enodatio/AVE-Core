"""How heavy must a voxel be for the footprints to keep going? (question 259, fourth part; lines Q2140 to Q2144): what the fw_ scripts share.

Section 9PN took the slow flywheel's energy, J (J + 1) / 2 I, right up to where the rim runs at light's speed. Here a voxel's cost of turning is
any law F(J), J the whole number of units that all halves on the voxel make together: slow(I), or a ring or a shell of weight m in beats
hbar c / d, half a distance d from the voxel's middle, by special relativity, or a wave shut up in a ball of that size. The sums are those of section 9PN, and what is new is how a
voxel is counted:
  full of footprints   one voxel with its 14 walls in full, as before, and F(J) for its walls' halves together with the k halves of the ends that
                       sit there, which point by chance; k is drawn from the ends' own numbers, all halves together being even in number
  dark                 pairs at one wall and at several walls of a voxel, with F for what their halves make
What one more half costs on such a voxel, on the mean, takes the place of 3/4 A. For the slow law all of it is section 9PN again.
Energies in pairs on the mean wall. A beat is two hops.
"""
import itertools
import json
import math
import os
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "topspeed"), str(HERE.parent / "footprints")]
OUT = Path(os.environ.get("FW_OUT", HERE / "out"))
CAP = {k: v["cap"] for k, v in json.loads((HERE.parent / "topspeed" / "out" / "cap.json").read_text()).items()}

from fp_dark import many_walls                                     # noqa: E402
from ts_common import FINE, KINDS, balance, dark                   # noqa: E402,F401


def save(name, data):
    OUT.mkdir(parents=True, exist_ok=True)
    plain = lambda x: x.tolist() if hasattr(x, "tolist") else str(x)
    (OUT / name).write_text(json.dumps(data, indent=1, default=plain) + "\n")


# ---- laws of turning: F(J) in beats, J a number or an array

def slow(inertia):
    return lambda J: np.asarray(J, float) * (np.asarray(J, float) + 1) / (2 * inertia)


def ring(m):
    return lambda J: np.sqrt(m * m + 4 * np.asarray(J, float) * (np.asarray(J, float) + 1)) - m


def stiff(m):
    """A ring like the one above, of the stiffest matter that relativity allows: waves along it run at light's speed. Kept at its radius it is
    stretched along itself as it turns, and that costs. It is the slow law up to where the rim runs with light, and a straight line from there on.
    Every other matter lies between ring(m) and this, and without weight all are the same."""
    def cost(J):
        l = 2 * np.sqrt(np.asarray(J, float) * (np.asarray(J, float) + 1))
        return np.where(l <= m, l * l / (2 * m), l - m / 2) if m else l

    return cost


def cap(x):
    """The most that light's speed lets a turn cost, for a rim at half of d over x from the middle: a ring without weight there. Kelvin's corners lie
    at .605 d, x = .826, and the largest ball between his walls has .469 d, x = 1.066."""
    return lambda J: x * 2 * np.sqrt(np.asarray(J, float) * (np.asarray(J, float) + 1))


def shell(m):
    """A thin round shell of weight m whose rim turns at b = tanh y of light's speed: energy m y / b, units m / 2 (y (1 + b^2) / 2 b^2 - 1 / 2 b)."""
    def one(J):
        if J == 0:
            return 0.
        L = math.sqrt(J * (J + 1))

        def units(y):
            b = math.tanh(y)
            return m / 2 * (y * (1 + b * b) / (2 * b * b) - 1 / (2 * b)) - L

        y = brentq(units, 1e-5, 4 * L / m + 2, xtol=1e-13)
        return m * (y / math.tanh(y) - 1)

    return lambda J: np.vectorize(one)(np.asarray(J, float))


def wave(_):
    """No body at all: one plain wave of light's speed shut up in a ball half of d wide from the middle, in its lowest state for each J. Its
    energies are 2 z beats, z the first zeros of the round Bessel functions; for the first six units, and on by even steps."""
    z = [math.pi, 4.49341, 5.76346, 6.98793, 8.18256, 9.35581, 10.51284]
    z += [z[-1] + 1.15 * k for k in range(1, 60)]
    table = np.array([2 * (x - z[0]) for x in z])
    return lambda J: table[np.asarray(J, int)]


def law(kind, x):
    return dict(slow=slow, ring=ring, stiff=stiff, cap=cap, shell=shell, wave=wave)[kind](x)


# ---- halves that point by chance

@lru_cache
def add(two_j, k):
    """Chances of each 2 J if k halves that point by chance join 2 j halves' worth of units."""
    p = {two_j: 1.}
    for _ in range(k):
        q = {}
        for a, x in p.items():
            q[a + 1] = q.get(a + 1, 0.) + x * (a + 2) / (2 * a + 2)
            if a:
                q[a - 1] = q.get(a - 1, 0.) + x * a / (2 * a + 2)
        p = q
    return p


class Voxel:
    """F(J), in pairs, of a voxel whose walls' halves make j units, with the ends' halves joined: k of them with the chances `ends`. `pairs_off`:
    two ends of one kind that is its own opposite make no unit (the corner of fw_corner.py)."""

    def __init__(self, F, ends, pairs_off=False):
        self.ends, self.F, self.off = ends, F, pairs_off
        top = 40
        self.table = F(np.arange(top + 1))

    def mean(self, two_j, k):
        if self.off and k == 2:
            k = 0
        return sum(x * self.table[a // 2] for a, x in add(two_j, k).items())

    def one_more(self, chance):
        """What one more half costs on the mean. chance: {2 j: weight} of the walls' halves. The number of all halves stays even, so with one more
        end the walls hold an odd number where they held an even one."""
        total = {0: 0., 1: 0.}
        for a, x in chance.items():
            total[a % 2] += x
        f = lambda k: sum(x / total[a % 2] * self.mean(a, k) for a, x in chance.items() if a % 2 == k % 2)
        ks = range(len(self.ends) - 1)
        lam = sum(k * x for k, x in enumerate(self.ends))
        modes = len(self.ends) - 1 if self.off else 4 * KINDS
        q = lam / modes
        fewer = [math.comb(modes - 1, k) * q ** k * (1 - q) ** (modes - 1 - k) for k in ks]
        return sum(p * (f(k + 1) - f(k)) for k, p in zip(ks, fewer)) / sum(fewer)

    def cost(self, two_j, one_more):
        """What the walls' halves cost with the ends' halves joined, less what the ends cost by themselves (it is in their price). The walls hold an
        odd number of halves as often as the ends do. Open walls make that every second time, so the chances of k count twice; on a foam with
        24 kinds odd and even are alike to 1 in 1,000, on the corner of fw_corner.py they are not."""
        return 2 * sum(self.ends[k] * (self.mean(two_j, k) - one_more * k) for k in range(len(self.ends)) if k % 2 == two_j % 2)

    def tie(self, chance):
        """The slow law's A that gives a half the same mean square pull toward or away from the rest."""
        up = down = 0.
        for a, x in chance.items():
            for k, y in enumerate(self.ends):
                if (a + k) % 2:
                    for b, z in add(a, k).items():
                        j = b / 2
                        w = x * y * z * j * (j + 1)
                        up += w * ((self.table[(b + 1) // 2] - self.table[(b - 1) // 2]) / (2 * j + 1)) ** 2
                        down += w
        return math.sqrt(up / down)


def drawn(mean, modes, most=14):
    q = mean / modes
    return [math.comb(modes, k) * q ** k * (1 - q) ** (modes - k) for k in range(min(modes, most) + 1)]


# ---- one voxel with all its walls

class Star:
    """fp_full.star with any cost for the units of the near halves. ns walls of each sort; a wall is open (+), turned over (-) or shut (x, y, z)."""

    def __init__(self, ns):
        self.ns = ns
        root = math.sqrt(.5)
        to_s = np.array([root, -root, 0, 0, 0])
        lit = np.zeros((5, 5))
        lit[:2, :2] = np.outer(to_s[:2], to_s[:2])
        lit[2:, 2:] = np.eye(3)
        spin = np.zeros((3, 5, 5), complex)
        for a in range(3):
            t = np.eye(5)[2 + a]
            spin[a] = .5j * (np.outer(to_s, t) - np.outer(t, to_s))                      # shut pairs counted with a phase i, so that S^2 is real
            for b, c in itertools.product(range(3), repeat=2):
                spin[a, 2 + b, 2 + c] += -.5j * (a - b) * (b - c) * (c - a) / 2
        parts, shapes = [], []
        for n in ns:
            basis = [k for k in itertools.product(range(n + 1), repeat=5) if sum(k) == n]
            shapes.append(np.array(basis)[:, 2:] % 2)
            where = {k: i for i, k in enumerate(basis)}

            def many(o):
                r, c, v = [], [], []
                for i, k in enumerate(basis):
                    for x, y in zip(*np.nonzero(np.abs(o) > 1e-15)):
                        if k[y]:
                            new = list(k)
                            new[y] -= 1
                            f = math.sqrt(k[y] * (new[x] + 1))
                            new[x] += 1
                            r.append(where[tuple(new)])
                            c.append(i)
                            v.append(o[x, y] * f)
                return sp.csr_matrix((v, (r, c)), shape=(len(basis),) * 2)

            parts.append(dict(over=many(np.diag([0., 1, 0, 0, 0])), shut=many(np.diag([0., 0, 1, 1, 1])), lit=many(lit), spin=[many(s) for s in spin], size=len(basis)))
        one = [sp.identity(p["size"], format="csr") for p in parts]

        def spread(k, m):
            out = sp.identity(1, format="csr")
            for l in range(len(parts)):
                out = sp.kron(out, m if l == k else one[l], "csr")
            return out

        # the lowest state is the same from all sides: only states with as many x as y as z, odd or even, can be in it
        odd = shapes[0]
        for x in shapes[1:]:
            odd = ((odd[:, None] + x[None]) % 2).reshape(-1, 3)
        keep = np.flatnonzero((odd[:, 0] == odd[:, 1]) & (odd[:, 1] == odd[:, 2]))
        cut = lambda m: m.tocsr()[keep][:, keep]
        self.ops = [{k: cut(spread(i, p[k]).real) for k in ("over", "shut", "lit")} for i, p in enumerate(parts)]
        spins = [sum(spread(i, p["spin"][a]) for i, p in enumerate(parts)) for a in range(3)]
        S2 = cut(sum(s @ s for s in spins))
        assert abs(S2.imag).max() < 1e-12
        self.S2 = S2.real.tocsr()
        self.S2.eliminate_zeros()
        self.size = self.S2.shape[0]
        index = 0
        for p in parts:                                 # all walls open
            index = index * p["size"] + p["size"] - 1
        self.start = np.full(self.size, 1e-3)
        self.start[np.flatnonzero(keep == index)] = 1.
        # points J (J + 1) that the near halves can make, scaled to a stretch of length 4, in an order that keeps the sums tame
        n = sum(ns)
        self.two_j = list(range(n + 1))
        x = np.array([a / 2 * (a / 2 + 1) for a in self.two_j])
        self.scale = 4 / x[-1]
        x = x * self.scale
        order = [n]
        while len(order) <= n:
            left = [i for i in range(n + 1) if i not in order]
            order.append(max(left, key=lambda i: np.log(np.abs(x[i] - x[order])).sum()))
        self.order, self.at = order, x[order]

    def turn(self, values):
        """values: cost for each 2 j = 0, 1, ... n. Returns the map from a state to cost(S^2) state."""
        c = np.array([values[i] for i in self.order], float)
        for k in range(1, len(c)):
            c[k:] = (c[k:] - c[k - 1:-1]) / (self.at[k:] - self.at[:-k])
        M = self.S2 * self.scale

        def go(v):
            y = c[-1] * v
            for a, b in zip(self.at[-2::-1], c[-2::-1]):
                y = M @ y - a * y + b * v
            return y

        return go

    def solve(self, over, shut, far, values):
        """Lowest level with a cost over / shut for a wall turned over / shut, far for each lit wall's half on the other side, and values for the
        units here; and the chances of 2 j."""
        own = sum(o["over"] * a + o["shut"] * b + o["lit"] * far for o, a, b in zip(self.ops, over, shut))
        go = self.turn(values)
        H = spl.LinearOperator((self.size,) * 2, matvec=lambda x: own @ x.ravel() + go(x.ravel()), dtype=float)
        level, state = spl.eigsh(H, k=1, which="SA", v0=self.start, tol=1e-8)
        x = state[:, 0]
        self.start = x
        # chances of S^2: Lanczos from the state itself ends after as many steps as there are values
        Q, al, be = [x / np.linalg.norm(x)], [], []
        for _ in self.two_j:
            w = self.S2 @ Q[-1]
            al.append(w @ Q[-1])
            for _ in range(2):
                for q in Q:
                    w = w - (q @ w) * q
            b = np.linalg.norm(w)
            if b < 1e-7:
                break
            be.append(b)
            Q.append(w / b)
        k = len(al)
        val, vec = np.linalg.eigh(np.diag(al) + np.diag(be[:k - 1], 1) + np.diag(be[:k - 1], -1))
        chance = {}
        for a, w in zip(val, vec[0] ** 2):
            j = int(round(math.sqrt(4 * max(a, 0.) + 1) - 1))
            chance[j] = chance.get(j, 0.) + float(w)
        return float(level[0]), chance, [float(x @ (o["lit"] @ x)) for o in self.ops]


# ---- the vacuum full of footprints

def walls_of(ans, N):
    """Costs of a wall turned over and shut, sort by sort, as in ts_common.balance."""
    sorts = list(ans.walls)
    time = lambda log: 1 / np.trapezoid(np.exp(N * log(FINE)), FINE)
    over = np.array([time(ans.over[s]) for s in sorts])
    pair = {k: time(ans.both[k]) for k in ans.pairs}
    rows = [[math.sqrt(m) / pair[k] * ((k[0] == s) + (k[1] == s)) for s in sorts] for k, (_, _, m) in ans.pairs.items()]
    shut = np.linalg.lstsq(np.array(rows), np.array([math.sqrt(m) for _, _, m in ans.pairs.values()]), rcond=None)[0]
    return [ans.walls[s][1] for s in sorts], over, shut


def halves(star, over, shut, F, ends, far=None, pairs_off=False, rounds=30):
    """What the walls' halves cost a voxel, all they win back counted. Returns that, what one more half costs, the slow law's A that ties as firmly,
    the chances of 2 j and the lit walls. The loop: the cost of one more half, by which walls are lit, is itself found from the lit walls."""
    v = Voxel(F, ends, pairs_off)
    n = sum(star.ns)
    chance = {}
    for a in range(n + 1):                              # to begin with: half of all walls lit, halves by chance
        for b, x in add(0, a).items():
            chance[b] = chance.get(b, 0.) + math.comb(n, a) / 2 ** n * x
    before, open_walls = None, dict(chance)
    for _ in range(rounds):
        more = v.one_more(chance)
        lit_cost = more if far is None else far
        level, chance, lit = star.solve(over, shut, lit_cost, [v.cost(a, more) for a in star.two_j])
        alone = over / 2 - np.hypot(over, 2 * lit_cost) / 2
        out = level - sum(m / 2 * (lit_cost + y) for m, y in zip(star.ns, alone))
        if before is not None and abs(out - before) < 1e-6 and abs(more - last) < 1e-6:
            break
        before, last = out, more
    cost = sum(x * v.cost(a, more) for a, x in open_walls.items())                       # with every wall open and all halves by chance
    return dict(halves=out, halves_cost=cost, one_more=more, tie=v.tie(chance), chance=chance, lit=sum(lit) / n)


# ---- the dark vacuum

def one_wall(P, F, N, t):
    """fp_dark.one_wall with any law: P the bare price of an end. (Found 2026-12-26, 14:38Z, by a second lane, and left as it was: a pair never
    leaves both voxels without a unit, see fw_shares.py; and on the far voxel a second unit pays here as much as a first.)"""
    modes, table = 4 * N, F(np.arange(5))
    by_chance = lambda h: sum(x * table[a // 2] for a, x in add(0, h).items())
    H = np.zeros((8, 8))
    H[1, 1], H[2, 2] = 2 * P, 2 * P + 2 * table[1]
    H[0, 1] = H[1, 0] = t * math.sqrt(modes) * .5
    H[0, 2] = H[2, 0] = t * math.sqrt(modes) * math.sqrt(.75)
    for m in range(2, 7):
        H[m + 1, m + 1] = 2 * m * P + 2 * by_chance(m + m % 2)
    more = lambda m: t * math.sqrt((m + 1) * max(modes - m, 0))
    H[1, 3] = H[3, 1] = more(1) * .5
    H[2, 3] = H[3, 2] = more(1) * math.sqrt(.75)
    for m in range(2, 6):
        H[m + 1, m + 2] = H[m + 2, m + 1] = more(m)
    return float(np.linalg.eigvalsh(H)[0])


def voxel(P, F, N, t, n, most=6):
    """fp_dark.voxel with any law: what pairs at several walls of one voxel win since their units turn against each other and since F bends."""
    pairs, units, twice, one, two, turning = many_walls(n, most)
    table = F(np.arange(most + 1))
    H = sp.diags(pairs * 2 * P + units * table[1] + twice * (4 * P + 1.5 * table[1])) + t * math.sqrt(4 * N) * one + t * math.sqrt(2 * (4 * N - 1)) * two
    x = np.array([l * (l + 1) for l in range(most + 1)], float)
    c = table.astype(float).copy()
    for k in range(1, len(c)):
        c[k:] = (c[k:] - c[k - 1:-1]) / (x[k:] - x[:-k])

    def go(v):
        v = v.ravel()
        y = c[-1] * v
        for a, b in zip(x[-2::-1], c[-2::-1]):
            y = turning @ y - a * y + b * v
        return H @ v + y

    start = np.r_[1., np.full(len(pairs) - 1, 1e-4)]
    size = (len(pairs),) * 2
    level = lambda h: float(spl.eigsh(h, k=1, which="SA", v0=start, tol=1e-9, return_eigenvectors=False)[0])
    return level(spl.LinearOperator(size, matvec=go, dtype=float)) - level((H + sp.diags(units * table[1])).tocsr())


def dark_vacuum(sea, P, F, N):
    """The dark vacuum's level, a voxel, for ends with the bare price P. What little moves over more walls than one bring is taken with the slow
    law that has the same cost for one unit."""
    first = float(F(np.arange(2))[1]) / 2
    old = dark(sea, P + .75 * first, N, first, draws=6)
    single = {x: one_wall(P, F, N, x) for x in np.unique(np.round(sea.t, 6))}
    out = dict(one_wall=sum(single[x] for x in np.round(sea.t, 6)) / sea.f.n, more_walls=old["more_walls"], rings=old["rings"],
               voxel=voxel(P, F, N, float(np.sqrt(np.mean(sea.t ** 2))), int(round(2 * sea.f.nw / sea.f.n))))
    out["best"] = sum(out.values())
    return out
