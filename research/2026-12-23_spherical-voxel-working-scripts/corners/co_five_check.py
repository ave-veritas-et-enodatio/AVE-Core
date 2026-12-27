"""After the independent check of question 157m (its points W2, W3, W3b): the two smallest closed nets with spins carried along straight, and the lead with no quarter of a cycle for anybody.

Usage: co_five_check.py closed net price ...      net: whole (five voxels, walls with three sides, section 9CX) or voxel (one voxel with twelve five-sided walls closed on itself, section 9MC).
                                                  Flip rule and its closest rival (+ - +) over all sets of ring signs, spins in the frame that goes along from the left and carried along straight,
                                                  with the rival's quarter of a cycle and without (W3, W3b)
       co_five_check.py nobody price ...          the foam with nothing but five-sided walls: the flip rule's level if its odd walls keep what the half units leave there, plus or minus i, and
                                                  no crossing counts a quarter (W2). Patterns of signs are searched for, not proved to be the best
Unit: a pair, 1,769 J at a voxel distance of 3.5e-29 m. One kind of particle and its opposite, step 0.75, a corner.
"""
import itertools
import sys

import numpy as np
import scipy.sparse as sp

from co_common import save
from co_five import Foam, free
from co_settle import FLIP, SIGMA, whole
from co_signs import Ends


class Along(Ends):
    """As Ends, but what a spin goes through on a seam is given, one table for each."""

    def __init__(self, net, way, tables, plain=False, mirror=1):            # mirror -1: a positron steps with the other sign
        self.net, self.way, n = net, way, net.n
        st = np.arange(1 << 4 * n, dtype=np.int64)
        st = st[sum((1 if k % 4 < 2 else -1) * (st >> k & 1).astype(np.int8) for k in range(4 * n)) == 0]
        self.states, where = st, np.full(1 << 4 * n, -1, np.int32)
        where[st] = np.arange(len(st), dtype=np.int32)
        self.at = [sum((st >> 4 * c + k & 1).astype(np.int8) for k in range(4)) for c in range(n)]
        plus = way[0] == "+" and not plain                # without the quarter a seam's arrow may point either way (see Bare in co_five.py)

        def later(k):
            c, s = k // 4, k % 4
            return sum((way[0 if j // 4 != c else 1 if j % 4 // 2 == s // 2 else 2] == "-") << j for j in range(k + 1, 4 * n))
        self.parts = []                                 # one table a seam, steps and pairs forward, with the seam's sign left out
        for e, (a, b) in enumerate(net.seams):
            U = tables[e]
            T = np.tensordot(np.array(net.way[e]) / np.linalg.norm(net.way[e]), SIGMA, 1) @ FLIP
            moves = [(4 * a + s + k, 4 * b + s + l, False, -.75 * (mirror if s else 1) * U[l, k]) for s in (0, 2) for k in (0, 1) for l in (0, 1)]
            moves += [(4 * b + 2 + l, 4 * a + k, True, (U.conj().T @ T)[k, l]) for k in (0, 1) for l in (0, 1)]
            moves += [(4 * a + 2 + l, 4 * b + k, True, (1 if plus else -1) * (U @ T)[k, l]) for k in (0, 1) for l in (0, 1)]
            rows, cols, vals = [], [], []
            for one, two, pair, amp in moves:
                i = np.flatnonzero((st >> one & 1 == (not pair)) & (st >> two & 1 == 0))
                x = st[i]
                odd = (np.bitwise_count((x & later(one)) ^ (x ^ 1 << one) & later(two)) & 1).astype(float)
                rows.append(where[x ^ (1 << one | 1 << two)]), cols.append(i), vals.append(amp * (1j if plus else 1) * (1 - 2 * odd))
            half = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(len(st),) * 2)
            self.parts.append((half + half.getH()).tocsr())
        self.kind, self.close = np.complex128, None

    def crossings(self, s, step=None, pair=None, mirror=1):
        return sum(x * p for x, p in zip(s, self.parts)).tocsr()


def closed(name):
    """The net, and for each seam what a spin goes through if it is carried along straight, seen in the frame from the left."""
    if name == "voxel":
        foam = Foam(True)
        return foam.net(), [foam.straight(v) for v in foam.ways]
    net, half = whole(), np.arccos(-.25) / 2
    return net, [np.cos(half) * np.eye(2) + 1j * np.sin(half) * np.tensordot(np.array(v) / np.linalg.norm(v), SIGMA, 1) for v in net.way]


if __name__ == "__main__":
    what, arg = sys.argv[1], sys.argv[2:]
    rows = []
    if what == "closed":
        net, straight = closed(arg[0])
        plain = [np.eye(2)] * len(net.seams)
        for frame, tables in (("straight", straight), ("from the left", plain)):
            sets, kept = [tuple(s) for s in net.choices()], {}
            own = lambda s, x, unit=1: free(net.n, [(a, b, v, U, unit * g) for (a, b), v, U, g in zip(net.seams, net.way, tables, s)], .75, x)
            for s in sets:                              # sets of signs that the flip rule can't tell apart are one class, by its level at two prices
                kept.setdefault((round(own(s, 3.), 9), round(own(s, 6.), 9)), []).append(s)
            flip = Along(net, "---", tables)
            rival, bare = ({m: Along(net, "+-+", tables, plain, m) for m in (1, -1)} for plain in (False, True))
            for x in map(float, arg[1:]):
                price = np.full(net.n, x)
                best = min(kept, key=lambda k: own(kept[k][0], x))
                level = own(kept[best][0], x)
                none = min(own(s, x, 1j) for s in sets)             # no crossing counts a quarter, so the flip rule's odd rings keep the plus or minus i that half units leave there
                again = flip.energy(kept[best][0], None, None, price)
                a, b = ({m: float(min(t.energy(v[0], None, None, price) for v in kept.values())) for m, t in table.items()} for table in (rival, bare))
                rows.append(dict(net=arg[0], frame=frame, price=x, classes=len(kept), flip=float(level), again=float(again), nobody=float(none), rival=a, bare=b))
                print(f"{arg[0]}, spins {frame}, price {x:g}: flip rule {level:.5f} (worked state by state {again:.5f}), (+ - +) {a[1]:.5f}, positrons the other way {a[-1]:.5f}, lead {min(a.values()) - level:.4f}; nobody counts a quarter: flip rule {none:.5f}; the rival without its quarter {b[1]:.5f} and {b[-1]:.5f}, lead {min(b.values()) - level:.4f}; {len(kept)} classes of ring signs", flush=True)
                save(f"five_check_{'_'.join(sys.argv[1:])}.json", rows)
    elif what == "nobody":
        import scipy.linalg
        foam, x, seed = Foam(), float(arg[0]), int(arg[1])
        n, rng, signs = foam.n, np.random.default_rng([157, 13, seed]), None
        tables = [foam.straight(v) for v in foam.ways]
        s, best = rng.choice([1, -1], len(foam.seams)) if seed else np.ones(len(foam.seams), int), 0.
        for k in range(40):
            h = np.diag(np.r_[np.full(2 * n, x), np.full(2 * n, -x)]).astype(complex)
            terms = []
            for (a, b), v, U, g in zip(foam.seams, foam.ways, tables, 1j * s):
                turn = np.tensordot(v, SIGMA, 1) @ FLIP
                A, B, C, D = (np.r_[2 * y, 2 * y + 1] for y in (a, b, n + a, n + b))
                part = [(B, A, -.75 * np.conj(g) * U), (D, C, .75 * np.conj(g) * U.conj()), (A, D, g * U.conj().T @ turn), (B, C, -np.conj(g) * U @ turn)]
                for i, j, m in part:
                    h[np.ix_(i, j)] += m
                    h[np.ix_(j, i)] += m.conj().T
                terms.append(part)
            w, V = scipy.linalg.eigh(h, overwrite_a=True, driver="evd")
            level, low = (w[w < 0].sum() + 2 * n * x) / n, V[:, w < 0]
            rho = low.conj() @ low.T
            own = np.array([2 * sum((m * rho[np.ix_(i, j)]).sum().real for i, j, m in part) for part in terms])     # what each seam brings as it stands
            bad = own > 0
            rows.append(dict(price=x, start=seed, round=k, level=float(level), wrong=int(bad.sum())))
            print(f"price {x:g}, start {seed}, round {k}: level {level:.5f}, {bad.sum()} seams would rather have the other sign", flush=True)
            save(f"five_check_{'_'.join(sys.argv[1:])}.json", rows)
            if not bad.any():
                break
            s = np.where(bad, -s, s)
        walls = [np.prod([1j * s[e] if d > 0 else -1j * s[e] for e, d in w]) for w in foam.walls]
        print("walls with plus i:", int(sum(z.imag > .5 for z in walls)), "of", len(walls), flush=True)
