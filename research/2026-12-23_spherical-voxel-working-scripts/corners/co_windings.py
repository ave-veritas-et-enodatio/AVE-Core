"""Why a third of a turn? Four windings at right angles at a corner (question 157b, Q1995 to Q1999)

Usage: co_windings.py check                                  one wall, uneven seams: four windings at each corner against the half unit of co_angle.py (Q1995)
       co_windings.py many box|piece step price angle ...    very many kinds: the level for one of them over the angle, in degrees (Q1996, Q1997)
                                                             box: foam1, foam2, ports1, ports2 (cubes a side); piece: four, whole, wall
       co_windings.py mirrored piece step price class back angle ...   one kind: corners that turn back where the others turn forward (Q1998);
                                                             back: which ones, as 0 or 01 or none; piece four: every choice of them
A corner's half unit and the bit that says even or odd are four windings h0 to h3 that square to one and count a minus for their order. A crossing of
seam e at a corner is one end that goes or comes times  cos(angle/2) h0 + sin(angle/2) (n.h),  n the seam's way as seen from the corner.
Very many kinds: each feels the corners through their mean only, and the corners feel the sum of all kinds. To and fro until nothing moves.
Different ends at one corner count a minus, of one kind or of two. Unit: a pair. Energies for one corner and one kind.
"""
import itertools
import sys

import numpy as np
import scipy.sparse as sp
from scipy.sparse.csgraph import maximum_bipartite_matching

from co_angle import NETS, Turning, classes, ports, wall
from co_common import save
from co_settle import STEPS, Net, bent, corner, even, exclude, kelvin, lowest


def overlap(net, angle):
    """At each end of each seam: the seam's direction in the space of four."""
    c, s = np.cos(angle / 2), np.sin(angle / 2)
    return [(np.r_[c, s * a], np.r_[c, -s * b]) for a, b in net.tips]


# ---------------------------------------------------------------- one kind, in full

def windings(n):
    """Four for each corner, on two bits for each."""
    X, Y, Z, I = (sp.csr_matrix(np.array(m, complex)) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]], np.eye(2)))
    out = []
    for q, m in itertools.product(range(2 * n), (X, Y)):
        x = sp.identity(1, format="csr")
        for k in range(2 * n):
            x = sp.kron(x, Z if k < q else m if k == q else I, "csr")
        out.append(x)
    return [out[4 * a:4 * a + 4] for a in range(n)]


def in_full(net, s, step, pair, price, angle, hand=1):
    """Lowest level with no charge, one kind. The bits of a corner's windings are tied to the count of its ends: all alike, by hand."""
    n, eta, W = net.n, windings(net.n), overlap(net, angle)
    ends = np.array([x for x in range(1 << 4 * n) if bin(x & (1 << 2 * n) - 1).count("1") == bin(x >> 2 * n).count("1")])
    where = {int(x): i for i, x in enumerate(ends)}
    r, c, v = [[] for _ in net.seams], [[] for _ in net.seams], [[] for _ in net.seams]
    for e, (a, b) in enumerate(net.seams):
        todo = [(2 * b + k + f, 2 * a + k + f, "step", -step[e]) for f in (0, 2 * n) for k in (0, 1)]
        todo += [(2 * i + k, 2 * n + 2 * j + l, "pair", sign * pair[e] * net.turn[e][k, l]) for i, j, sign in ((a, b, -1), (b, a, 1)) for k, l in itertools.product((0, 1), repeat=2)]
        for i, x in enumerate(ends):
            for p, q, what, amp in todo:                # x to y: end p comes, and q goes (step) or comes (pair)
                x, y, sign = int(x), int(x), 1
                for k, new in ((q, what == "pair"), (p, True)):
                    if (y >> k & 1) == new:
                        break
                    sign *= (-1) ** bin(y & (1 << k) - 1).count("1")
                    y ^= 1 << k
                else:
                    j = where[y]
                    r[e] += [j, i]
                    c[e] += [i, j]
                    v[e] += [amp * sign, np.conj(amp) * sign]
    H = 0
    for e, (a, b) in enumerate(net.seams):
        U = 1j * sum(x * m for x, m in zip(W[e][1], eta[b])) @ sum(x * m for x, m in zip(W[e][0], eta[a]))
        H = H + s[e] * sp.kron(sp.csr_matrix((v[e], (r[e], c[e])), shape=(len(ends),) * 2), U, "csr")
    at = np.array([[sum(int(x) >> f + 2 * a + k & 1 for f in (0, 2 * n) for k in (0, 1)) for a in range(n)] for x in ends])
    H = H + sp.kron(sp.diags(at @ np.asarray(price, float)), sp.identity(4 ** n), "csr")
    both = np.array([(-(eta[a][0] @ eta[a][1] @ eta[a][2] @ eta[a][3])).diagonal().real for a in range(n)])          # here -1 or 1, for each state of the bits
    keep = np.ones(H.shape[0], bool)
    for a in range(n):
        keep &= np.kron((-1.) ** at[:, a], both[a]) * hand > 0
    H = sp.csr_matrix(H)[keep][:, keep]
    assert abs(H - H.getH()).max() < 1e-12
    return lowest(H.astype(np.complex128), np.zeros(H.shape[0]), np.complex128) / n


# ---------------------------------------------------------------- very many kinds

def box(what, L):
    """L cubes a side, closed with a minus each way. With it: for each seam its number in the small cell, to carry signs over."""
    if what == "foam":
        cell, size = kelvin(), 4
        def home(p):
            return min(tuple(int(x) % 4 for x in np.array(p) + t) for t in ((0, 0, 0), (2, 2, 2)))
        places = [p for p in itertools.product(range(4 * L), repeat=3) if corner(p)]
        small = sorted({home(p) for p in itertools.product(range(4), repeat=3) if corner(p)})
        ways = {p: [d for d in STEPS if corner(np.array(p) + d) and tuple(d) > (0, 0, 0)] for p in places}
    else:
        cell, size = ports(8), 4
        A = [p for p in itertools.product(range(4 * L), repeat=3) if all(x % 2 == 0 for x in p) and sum(p) % 4 == 0]
        places = A + [tuple((np.array(p) + 1) % (4 * L)) for p in A]
        ways = {p: [np.array(d) for d in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))] if k < len(A) else [] for k, p in enumerate(places)}
    at, seams, way, sign, like = {tuple(int(x) for x in p): k for k, p in enumerate(places)}, [], [], [], []
    for i, p in enumerate(places):
        for d in ways[p]:
            q = np.array(p) + d
            seams.append((i, at[tuple(int(x) for x in q % (size * L))]))
            way.append(d)
            sign.append((-1) ** sum(not 0 <= x < size * L for x in q))
            if what == "foam":
                a, b = small.index(home(p)), small.index(home(q))
                like.append(next(e for e, (x, v) in enumerate(zip(cell.seams, cell.way)) if (x == (a, b) and np.array_equal(v, d)) or (x == (b, a) and np.array_equal(v, -d))))
            else:                                       # ports(8): corners of the first kind in order, four seams each, in this order of ways
                small_A = [p for p in itertools.product(range(4), repeat=3) if all(x % 2 == 0 for x in p) and sum(p) % 4 == 0]
                like.append(4 * small_A.index(tuple(x % 4 for x in p)) + [tuple(x) for x in ways[p]].index(tuple(d)))
    net = Net(len(places), seams, way)
    net.tips = bent(net.n, seams, way)
    return net, np.array(sign), np.array(like), cell


def in_twos(net):
    """Seams that join all corners in twos: at nought a winding can serve one seam in full and then no other."""
    side = {0: 0}
    while len(side) < net.n:
        for a, b in net.seams:
            for i, j in ((a, b), (b, a)):
                if i in side:
                    assert side.setdefault(j, 1 - side[i]) != side[i]
    first = [c for c in range(net.n) if side[c] == 0]
    second = [c for c in range(net.n) if side[c]]
    m = sp.lil_matrix((len(first), len(second)), dtype=int)
    for a, b in net.seams:
        a, b = (a, b) if side[a] == 0 else (b, a)
        m[first.index(a), second.index(b)] = 1
    to = maximum_bipartite_matching(sp.csr_matrix(m), perm_type="column")
    pairs = {frozenset((first[i], second[j])) for i, j in enumerate(to)}
    out, seen = np.zeros(len(net.seams), bool), set()
    for e, x in enumerate(net.seams):
        if frozenset(x) in pairs and frozenset(x) not in seen:
            out[e] = True
            seen.add(frozenset(x))
    assert out.sum() == net.n // 2
    return out


class Many:
    def __init__(self, net, step, pair, price):
        self.net, self.price, n = net, price, net.n
        h = np.zeros((len(net.seams), 8, 8), complex)
        self.place = np.zeros((len(net.seams), 8), int)
        for e, (a, b) in enumerate(net.seams):
            h[e, 0:2, 2:4] = h[e, 2:4, 0:2] = -step[e] * np.eye(2)
            h[e, 4:6, 6:8] = h[e, 6:8, 4:6] = step[e] * np.eye(2)
            h[e, 0:2, 6:8], h[e, 2:4, 4:6] = pair[e] * net.turn[e], -pair[e] * net.turn[e]
            h[e, 6:8, 0:2], h[e, 4:6, 2:4] = pair[e] * net.turn[e].conj().T, -pair[e] * net.turn[e].conj().T
            self.place[e] = [2 * a, 2 * a + 1, 2 * b, 2 * b + 1, 2 * n + 2 * a, 2 * n + 2 * a + 1, 2 * n + 2 * b, 2 * n + 2 * b + 1]
        self.h = h
        self.still = np.diag(np.r_[np.repeat(price, 2), -np.repeat(price, 2)]).astype(complex)

    def ends(self, x):
        """Crossings weakened to x, seam by seam: the level, and what each seam brings at full strength."""
        H = self.still.copy()
        for e, k in enumerate(self.place):
            H[np.ix_(k, k)] += x[e] * self.h[e]
        w, v = np.linalg.eigh(H)
        sea = v[:, w < 0]
        got = np.array([np.vdot(sea[k], h @ sea[k]).real for k, h in zip(self.place, self.h)])
        return (w[w < 0].sum() + 2 * np.sum(self.price)) / self.net.n, got

    def corners(self, k, angle):
        """The windings' lowest state if seam e pulls with k[e]: what each seam then has, between -1 and 1."""
        n, W = self.net.n, overlap(self.net, angle)
        M = np.zeros((4 * n, 4 * n))
        for e, (a, b) in enumerate(self.net.seams):
            m = k[e] * np.outer(W[e][1], W[e][0])       # i W_b W_a
            M[4 * b:4 * b + 4, 4 * a:4 * a + 4] += m
            M[4 * a:4 * a + 4, 4 * b:4 * b + 4] -= m.T
        w, v = np.linalg.eigh(1j * M)
        flat = abs(w) < 1e-9
        C = (1j * (v * np.where(flat, 0, np.sign(w))) @ v.conj().T).real
        return np.array([W[e][1] @ C[4 * b:4 * b + 4, 4 * a:4 * a + 4] @ W[e][0] for e, (a, b) in enumerate(self.net.seams)])

    def level(self, s, angle, start, most=400):
        """start: what each seam has at first. s: the footprints' signs, None if they may settle, too, on the best ring signs, start's own."""
        x, old, best = np.array(start, float), np.inf, np.sign(start)
        sign = np.sign(start) if s is None else np.array(s, float)
        for _ in range(most):
            E, k = self.ends(x)
            if old - E < 1e-8:
                return E, x
            old, chi = E, self.corners(sign * k, angle)
            if s is None:
                sign = best * np.where(chi < 0, -1, 1)
            x = sign * chi
        return E, x


if __name__ == "__main__":
    what, arg = sys.argv[1], sys.argv[2:]
    rows = []
    if what == "check":
        net, rng = wall(), np.random.default_rng([157, 95])
        step, pair, price = .75 * rng.uniform(.7, 1.3, 3), rng.uniform(.7, 1.3, 3), rng.uniform(1.2, 1.8, 3)
        half = Turning(net, -1, np.complex128)
        for s in ((1, 1, 1), (1, 1, -1)):
            half.ready(s, step, pair, price)
            for x in (0, 40, 80, 120, 160):
                E = [in_full(net, s, step, pair, price, np.radians(x), hand) for hand in (1, -1)]
                rows.append(dict(signs=s, angle=x, half=half.level(x), windings=E))
                print(s, x, "degrees: half unit", round(rows[-1]["half"], 9), "windings", [round(y, 9) for y in E], f"apart {max(abs(y - rows[-1]['half']) for y in E):.0e}", flush=True)
    elif what == "mirrored":
        net = NETS[arg[0]]()
        step, pair, _ = even(net, float(arg[1]))
        price, tips, sort = np.full(net.n, float(arg[2])), net.tips, classes(net)
        for which in range(len(sort)) if arg[3] == "all" else [int(arg[3])]:
            s, many = sort[which]
            for back in [x for k in range(net.n + 1) for x in itertools.combinations(range(net.n), k)] if arg[4] == "all" else [tuple(int(x) for x in arg[4].replace("none", ""))]:
                net.tips = [((-1) ** (a in back) * u, (-1) ** (b in back) * v) for (a, b), (u, v) in zip(net.seams, tips)]
                table = Turning(net, -1)
                table.ready(s, step, pair, price)
                rows.append(dict(piece=arg[0], signs=which, back=back, level={x: table.level(x) for x in map(float, arg[5:])}))
                print(f"{arg[0]}, signs {which} ({many} alike), mirrored {back or 'none'}:", {f"{x:g}": round(y, 5) for x, y in rows[-1]["level"].items()}, flush=True)
    elif what == "many":
        step, angles = float(arg[1]), list(map(float, arg[3:]))
        if arg[0][-1].isdigit():
            net, sign, like, cell = box(arg[0][:-1], int(arg[0][-1]))
            near = cell.sorted(1)                       # ring signs that repeat from cell to cell, one way to close for each
            starts = {k or "+": sign * np.array(v[0])[like] for k, v in near.items()}
        else:
            net = NETS[arg[0]]()
            starts = {str(k): np.array(s) for k, (s, _) in enumerate(classes(net))} if arg[0] != "wall" else {"0": np.ones(3), "1": np.array([1, 1, -1])}
        st, pair, _ = even(net, step)
        m = Many(net, st, pair, np.full(net.n, float(arg[2])))
        free = {k: m.ends(x)[0] for k, x in starts.items()} if len(starts) < 200 else {}
        if arg[0][-1].isdigit():
            order = sorted(free, key=free.get)
            print(arg[0], f"{net.n} corners; ends that exclude, best ring signs:", [(k, round(free[k], 4)) for k in order[:4]], flush=True)
            rng, best = np.random.default_rng([157, 96]), starts[order[0]]
            warm = {order[0]: best, order[1]: starts[order[1]], "plain": sign.astype(float)}
            twos = in_twos(net)
            for x in sorted(angles, key=lambda y: abs(y - 120)):
                got = []
                for name in list(warm):                 # carried on from the angle before
                    E, y = m.level(None, np.radians(x), warm[name])
                    got.append((E, name))
                    warm[name] = np.where(abs(y) < 1e-6, 1e-6, y)
                got.append((m.level(None, np.radians(x), np.where(twos, 1, 1e-3) * best)[0], "corners in twos"))
                for name in (order[0], "plain"):        # and from new, with chance strengths
                    ring = best if name == order[0] else sign
                    for _ in range(3):
                        got.append((m.level(None, np.radians(x), ring * rng.uniform(0, 1, len(ring)))[0], name + ", by lot"))
                rows.append(dict(angle=x, level=min(got)[0], all=got))
                print(f"   {x:g} degrees: {min(got)[0]:.5f}", [(n_, round(E, 5)) for E, n_ in got], flush=True)
        else:
            for which, s in starts.items():
                for x in angles:
                    got = min(m.level(s, np.radians(x), s * np.random.default_rng([157, 97, k]).uniform(0, 1, len(s)) * (1 if k % 2 else np.random.default_rng([157, 98, k]).choice([1, -1], len(s))))[0] for k in range(60))
                    rows.append(dict(signs=which, angle=x, level=got))
                    print(arg[0], "signs", which, f"{x:g} degrees: {got:.5f}", flush=True)
    save(f"windings_{'_'.join(sys.argv[1:])}.json", rows)
