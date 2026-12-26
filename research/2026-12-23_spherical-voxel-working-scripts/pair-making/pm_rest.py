"""Q2099, Q2099b and Q2099c: what a vacuum filled with pairs of double ends leaves of an electron at rest, on Kelvin's foam.

At each place (a voxel, or a corner) there are four kinds of state with two directions each: a double end with light's minus (e1), its opposite
with light's minus (e2), and a missing one of each with light's plus (p1, p2). A filling makes e1 with p2 and e2 with p1, a cut makes e1 with p1 and
e2 with p2. The fillings are those of pm_pairs.py. Trading all charges of the second line leaves every wave as it is, so electrons come in two sorts,
even and odd under that trade. The weight of a sort is half the distance between its level at rest and that of its missing partner.
Usage: pm_rest.py. Reads out/pairs.json, writes out/rest.json."""
import itertools
import json

import numpy as np

import pm_common as pm
from pm_common import te

SIGMA = pm.hop.PAULI
ONE, X, Y, Z = np.eye(2), *SIGMA
BEAT = 903.                                             # joules: one beat at 3.5e-29 m


def kron(*a):
    out = np.eye(1)
    for x in a:
        out = np.kron(out, x)
    return out


# order of the factors: (missing or not) x (double end or opposite) x direction
PRICE = kron(Z, ONE, ONE)
NAMES = {"%s%s" % (t, m): (T, M) for (t, T), (m, M) in itertools.product(zip("1xyz", (ONE, X, Y, Z)), repeat=2)}
QUARTER = kron(ONE, np.diag([1j, -1j]), ONE)            # a quarter turn of phase for a double end, the opposite one for its opposite


def turns():
    """The 24 turns of a cube, each with +1 or -1 for an even or odd change of the three axes, and the table that turns a half unit."""
    out = []
    for p in itertools.permutations(range(3)):
        for s in itertools.product((1, -1), repeat=3):
            g = np.zeros((3, 3))
            g[range(3), p] = s
            if np.linalg.det(g) > 0:
                out.append((g, int(round(np.linalg.det(np.eye(3)[list(p)]))), pm.hop.pair_of(g)))
    return out


class Net:
    """Places of Kelvin's foam that are joined by seams (corners) or by walls (voxels), in a box of 2 x 2 x 2."""

    def __init__(self, kind):
        f = self.foam = te.Foam(*te.kelvin(2))
        self.kind = kind
        self.r0 = f.pts[0]
        if kind == "seam":
            self.at, ends = f.middle, te.seam_ends(f)
        else:
            self.at, ends = f.pts, f.ends
        self.n = len(self.at)
        self.bonds = []                                         # from, to, way there, size of the wall
        for k, (i, j) in enumerate(ends):
            d = f.way[k] if kind == "wall" else self.wrap(self.at[j] - self.at[i])
            a = f.area[k] if kind == "wall" else 0
            self.bonds += [(i, j, d, a), (j, i, -d, a)]
        self.find = {(i, j) + tuple(np.round(d, 3) + 0.): k for k, (i, j, d, _) in enumerate(self.bonds)}

    def wrap(self, d):
        return d - self.foam.side * np.round(d / self.foam.side)

    def moved(self, g):
        """Where a turn (or the turning inside out, g = -1) about the first voxel's middle takes each place."""
        to = (self.at - self.r0) @ g.T + self.r0
        far = np.linalg.norm(self.wrap(to[:, None] - self.at[None]), axis=2)
        assert far.min(1).max() < 1e-6
        return far.argmin(1)

    def image(self, bond, g, where):
        i, j, d, _ = self.bonds[bond]
        return self.find[(where[i], where[j]) + tuple(np.round(g @ d, 3) + 0.)]

    def filling(self, a0, a, way, odd, sign):
        """The table of the pair on every bond, from one pair whose way (and, for a seam, odd voxel) is given. sign: +1 even, -1 odd
        under the half turn that swaps the ends. The table is for a double end at the far end of the way with its partner at the near end."""
        start = [k for k, (i, j, d, _) in enumerate(self.bonds) if np.linalg.norm(d + way) < 1e-3 and (self.kind == "wall" or np.linalg.norm(self.odd(i, j) - odd) < 1e-3)]
        table = [None] * len(self.bonds)
        for g, even, U in turns():
            where = self.moved(g)
            for k in start:
                b = self.image(k, g, where)
                x = (1 if even > 0 else sign) * U @ (a0 * ONE - np.einsum("i,iab->ab", a, SIGMA)) @ U.conj().T
                assert table[b] is None or np.abs(table[b] - x).max() < 1e-6        # each way there gives the same
                table[b] = x
        return table

    def odd(self, i, j):
        """From corner i toward the voxel of seam i-j that lies across from the small wall, straight away from the seam's ends."""
        f = self.foam
        ring = [v for v in f.voxels[i] if v in f.voxels[j]]
        v = min(ring, key=lambda v: f.area[te.wall(f, i, *[x for x in ring if x != v])[0]])
        d = f.around[i, list(f.voxels[i]).index(v)]
        n = self.wrap(self.at[j] - self.at[i])
        return d - (d @ n) * n / (n @ n)

    def levels(self, table, strength, cut):
        """The whole table of numbers: steps of 1 along every bond, cuts, and the filling (price left out)."""
        n = self.n
        H = np.zeros((8 * n, 8 * n), complex)
        low, up = np.array([[0, 1], [0, 0]]), np.array([[0, 0], [1, 0]])
        for k, (i, j, d, _) in enumerate(self.bonds):
            B = -kron(Z, ONE, ONE) / 1
            H[np.ix_(8 * i + np.arange(8), 8 * j + np.arange(8))] += B
            X_ = cut * kron(low, ONE, np.einsum("i,iab->ab", d / np.linalg.norm(d), SIGMA))
            if table[k] is not None:
                X_ = X_ + strength * kron(low, X, table[k])
            H[np.ix_(8 * i + np.arange(8), 8 * j + np.arange(8))] += X_
            H[np.ix_(8 * j + np.arange(8), 8 * i + np.arange(8))] += X_.conj().T
        return H


def flipped(H, B):
    """What trading every state against its missing partner makes of a table."""
    return -(B.conj().T @ H @ B).T


def trade():
    """Light's plus and minus trade places: e1 with p2, e2 with p1."""
    B = np.zeros((8, 8))
    F = pm.FLIP
    for e, p in ((0, 3), (1, 2)):
        B[np.ix_([2 * e, 2 * e + 1], [2 * p, 2 * p + 1])] = F.T
        B[np.ix_([2 * p, 2 * p + 1], [2 * e, 2 * e + 1])] = F
    return B


def rules(net, H):
    """Which turns, trades and film-with-mirror leave the table H as it is, each as it stands or with the quarter turn of phase."""
    n, out = net.n, []
    def big(where, U):
        P = np.zeros((n, n))
        P[where, range(n)] = 1
        return np.kron(P, U)
    same = np.arange(n)
    ops = [("turn %d" % k, "plain", kron(ONE, ONE, U), net.moved(g)) for k, (g, _, U) in enumerate(turns())]
    ops += [("all charges of the second line trade", "plain", kron(ONE, X, ONE), same), ("light's signs trade", "missing", trade(), same),
            ("mirror with the film run backward", "film", kron(ONE, ONE, 1j * Y), net.moved(-np.eye(3)))]
    for name, how, U, where in ops:
        for extra in (0, 1):
            V = U @ np.linalg.matrix_power(QUARTER, extra)
            W = big(where, V)
            new = W @ H @ W.conj().T if how == "plain" else W @ H.conj() @ W.conj().T if how == "film" else flipped(H, W)
            if np.abs(new - H).max() < 1e-6:
                out.append((name, how, V, extra))
                break
        else:
            raise SystemExit("no version of '%s' leaves the filling as it is" % name)
    return out


def allowed(ops):
    """All terms at rest that these rules allow, as products of (missing or not) and (double end or opposite); the directions are left alone."""
    out = []
    for name, (T, M) in NAMES.items():
        for d, S in zip("1xyz", (ONE, X, Y, Z)):
            t = kron(T, M, S)
            m = t.astype(complex)
            for _ in range(60):
                for _, how, V, _ in ops:
                    new = V @ m @ V.conj().T if how == "plain" else V @ m.conj() @ V.conj().T if how == "film" else flipped(m, V)
                    m = (m + new) / 2
            if np.abs(m - t).max() < 1e-6:
                out.append(name + d)
            else:
                assert np.abs(m).max() < 1e-6, (name, d)                              # every product is either allowed or forbidden
    return out


READ = {"z11": "price", "zx1": "tie of a double end to its opposite, alike for light's plus and minus", "1x1": "tie, opposite for light's plus and minus",
        "xx1": "plain pair of two double ends", "x11": "plain pair of a double end and its own opposite charge"}


def at_rest(net, H):
    """The table for waves that are the same in every cell of the foam: one voxel, or six corners."""
    a = 2 ** .5 * net.foam.side / 2 / 2 ** .5                                         # edge of the cube that holds two voxels
    to = (net.at[:, None] - net.at[None]) / (a / 2)
    whole = np.round(to)
    alike = (np.abs(to - whole).max(2) < 1e-3) & ((whole.astype(int) % 2).std(2) == 0)
    first = sorted({int(np.nonzero(r)[0][0]) for r in alike})
    P = np.zeros((net.n, len(first)))
    for c, f in enumerate(first):
        P[alike[f], c] = alike[f].sum() ** -.5
    P = np.kron(P, np.eye(8))
    h = P.T @ H @ P
    assert np.abs(H @ P - P @ h).max() < 1e-6                                         # waves alike in every cell stay so
    return h, len(first)


def sorts(h, cells, V):
    """The table at rest, once for each sort of electron: even and odd under trading all charges of the second line."""
    W = np.kron(np.eye(cells), V)
    assert np.abs(W @ h - h @ W).max() < 1e-6
    e, v = np.linalg.eig(V)
    out = []
    for x in sorted(set(np.round(e, 6)), key=lambda z: (z.real, z.imag)):
        q = np.linalg.qr(v[:, np.abs(e - x) < 1e-5])[0]
        Q = np.kron(np.eye(cells), q)
        out.append((Q.conj().T @ h @ Q, np.kron(np.eye(cells), q.conj().T @ PRICE @ q)))
    assert len(out) == 2
    return out


def weight_of(part, price):
    h, pr = part
    lv = np.linalg.eigvalsh(h + price * pr)
    return (lv[len(lv) // 2] - lv[len(lv) // 2 - 1]) / 2


def least(parts, top):
    """For each sort the least weight, coming down from a high price until it first rises again, and that price."""
    out = []
    for m in parts:
        grid = np.arange(top, -top, -.05)
        w = [weight_of(m, x) for x in grid[:2]]
        k = 1
        while w[-1] <= w[-2] and k < len(grid) - 1:
            k += 1
            w.append(weight_of(m, grid[k]))
        lo, hi = grid[k] - 1e-9, grid[k - 2]
        for _ in range(80):
            a, b = lo + (hi - lo) * .382, lo + (hi - lo) * .618
            lo, hi = (lo, b) if weight_of(m, a) < weight_of(m, b) else (a, hi)
        out.append((float(weight_of(m, (lo + hi) / 2)), float((lo + hi) / 2)))
    return out


def speed(net, table, strength):
    """How fast a light level would run with this filling alone, in steps times distances."""
    out = []
    for x in range(3):
        m = np.zeros((2, 2), complex)
        for (i, j, d, _), t in zip(net.bonds, table):
            if t is not None:
                m += 1j * d[x] * strength * t / net.n
        out.append(np.linalg.svd(m, compute_uv=False).max())
    return out


if __name__ == "__main__":
    pairs = json.loads((pm.OUT / "pairs.json").read_text())
    nets = {k: Net(k) for k in ("seam", "wall")}
    data = {}
    for name, r in list(pairs.items()) + [("on one corner", None), ("in one voxel", None)]:
        net = nets["seam" if "seam" in name or "corner" in name else "wall"]
        if r is None:
            size, table = 1., None
            kind = (1, 1)
        else:
            a = np.array([complex(*x) for x in r["half-turned"]])
            way, trades = np.array(r["way"]), int(round(r["when light's plus and minus trade places"]))
            size = (r["plain"] ** 2 + (abs(a) ** 2).sum()) ** .5
            n = way / np.linalg.norm(way)
            if net.kind == "seam":
                odd = np.array(r["odd voxel lies"])
                odd = odd - (odd @ n) * n
                u = odd / np.linalg.norm(odd)
                swap = 2 * np.outer(u, u) - np.eye(3)
            else:
                odd, u = None, np.linalg.svd(n[None])[2][-1]
                swap = 2 * np.outer(u, u) - np.eye(3)
            after = np.array([r["plain"], *(swap @ a)])                               # the half turn about u, and then the ends' trade
            before = np.array([r["plain"], *-a]) * trades
            sign = int(np.sign(np.vdot(before, after).real))
            assert np.abs(after - sign * before).max() < 1e-3 * size
            kind = (trades, sign)
            table = net.filling(r["plain"] / size, a / size, way, odd, sign)
        rows, rng = [], np.random.default_rng(7)
        for strength in (.1, .3, 1.):
            for cut in (0., .5, 1.):
                H = net.levels(table if table else [None] * len(net.bonds), strength, cut)
                if table is None:
                    H = H + strength * np.kron(np.eye(net.n), kron(X, X, ONE))
                if strength == .1 and cut == 0:
                    ops = rules(net, net.levels(table, 1., .5) if table else H)
                    terms = allowed(ops)
                    second = next(o for o in ops if o[0] == "all charges of the second line trade")[2]
                h, cells = at_rest(net, H)
                step = len(net.bonds) / net.n                                         # neighbors of a place
                plain = np.zeros((8, 8)) if table is None else sum(t for t in table if t is not None).trace().real / 2 / net.n * kron(X, X, ONE)
                plain = strength * (kron(X, X, ONE) if table is None else plain)
                bare = least(sorts(h, cells, second), step + 8)
                off = least(sorts(h - np.kron(np.eye(cells), plain), cells, second), step + 8)
                more = sum(strength * rng.uniform(-1, 1) * kron(*[dict(zip("1xyz", (ONE, X, Y, Z)))[q] for q in t]) for t in terms if t != "z11")
                with_all = sorts(h + np.kron(np.eye(cells), more), cells, second)
                apart = max(abs(weight_of(with_all[0], p) - weight_of(with_all[1], p)) for p in np.linspace(step + 6, step - 1, 29))
                rows.append({"strength": strength, "cut": cut, "plain pairs": float(plain[0, 6].real), "least weight of each sort": bare, "with the plain part taken out": off,
                             "with every allowed term": least(with_all, step + 8), "the two sorts differ in weight by up to": apart})
        d = data[name] = {"even under light's trade": kind[0], "even under the half turn that swaps its ends": kind[1], "with a quarter turn of phase": [o[0] for o in ops if o[3]],
                          "allowed at rest": [READ.get(t, t) for t in terms], "rows": rows}
        if table and kind == (1, 1):
            v = speed(net, table, 1.)
            d["speed of the filling alone, three axes"] = v
            d["least weight at light's speed, beats"] = abs(rows[-1]["plain pairs"]) / np.mean(v)
            d["the same in J at 3.5e-29 m"] = BEAT * d["least weight at light's speed, beats"]
        x = [w / q["strength"] for q in rows for w, _ in q["least weight of each sort"]]
        print("%-38s trade %+d, half turn %+d | least weight over strength %.4f to %.4f | plain part taken out %.0e | sorts differ, all allowed terms on: %.1e to %.1e | allowed: %s%s"
              % (name, *kind, min(x), max(x), max(w for q in rows for w, _ in q["with the plain part taken out"]), min(q["the two sorts differ in weight by up to"] / q["strength"] for q in rows),
                 max(q["the two sorts differ in weight by up to"] / q["strength"] for q in rows), "; ".join(d["allowed at rest"]),
                 " | %.2f beats, %.0f J" % (d["least weight at light's speed, beats"], d["the same in J at 3.5e-29 m"]) if "the same in J at 3.5e-29 m" in d else ""), flush=True)
    pm.save("rest.json", data)
