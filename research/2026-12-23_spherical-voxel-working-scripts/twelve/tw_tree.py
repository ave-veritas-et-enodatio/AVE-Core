"""Q886 and Q887: several lanes at a port, one line in each, on the endless net by averages: every contact feels only the average of the net beyond it, as on a net without rings
(the method of section 9GI, fullport/fp_tree.py). Writes tree.json. Nothing drawn by chance.
A flow on a contact is four whole numbers, one for each strand. With k lanes, each empty or with one line of weight x, a flow has the weight that the ways of filling the lanes add up to.
A voxel passes lines on, or lets go of whole sets: m lines of every strand at once, m a multiple of n. Run as: python3 tw_tree.py"""
import itertools, json, os
from math import sqrt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


class Net:
    def __init__(self, lanes, sets, strands=4, ports=4):
        """sets: a voxel lets go of this many sets at a time or a multiple of it; None: it never lets go."""
        self.k, self.n, self.N, self.z = lanes, sets, strands, ports
        assert ports == 4                                           # three contacts lead on from every voxel
        k, N = lanes, strands
        ways = {(0,) * N: {0: 1}}                                   # flow: {lanes taken: ways}
        for _ in range(k):
            new = {}
            for f, by in ways.items():
                for t, w in by.items():
                    for g, a in [(f, 0)] + [(f[:i] + (f[i] + s,) + f[i + 1:], 1) for i in range(N) for s in (1, -1)]:
                        new.setdefault(g, {}); new[g][t + a] = new[g].get(t + a, 0) + w
            ways = new
        self.F = np.array(sorted(ways))
        self.by_taken = np.array([[ways[tuple(f)].get(t, 0) for t in range(k + 1)] for f in self.F], float)
        self.M = [0] if sets is None else [m for m in range(-k, k + 1) if m % sets == 0]
        size = 4 * k + 1 + 2 * k                                    # flows of two contacts lie within 2k; asked for up to k + k + k
        self.size, self.mid = size, size // 2
        code = lambda v: sum((v[..., i] + self.mid) * size ** i for i in range(N))
        F = self.F
        self.sum2 = code(F[:, None] + F[None]).ravel()
        self.at = {}
        for m in self.M:
            v = F[:, None] - F[None] + m                            # f + m - g
            inside = (abs(v) <= self.mid).all(-1)
            self.at[m] = np.where(inside, code(np.where(inside[..., None], v, 0)), 0), inside
        self.out = {}
        self.code = code
        self.one = [int(np.flatnonzero((F == np.eye(N, dtype=int)[s]).all(1))[0]) for s in range(N)]
        self.none = int(np.flatnonzero((F == 0).all(1))[0])
        self.back = np.array([int(np.flatnonzero((F == -f).all(1))[0]) for f in F])
        self.kin = np.unique(np.sort(F, 1), axis=0, return_inverse=True)[1].ravel()     # flows that differ only by which strand is which
        self.many = np.bincount(self.kin)
        self.full = abs(F).sum(1) % 2 == lanes % 2                  # flows of a contact whose lanes are all taken: odd for an odd number of lanes, else even

    def weights(self, x):
        t = np.arange(self.k + 1)
        W = self.by_taken @ x ** t.astype(float)
        return W, self.by_taken @ (t * x ** t.astype(float)) / W

    def two(self, a, b):
        return np.bincount(self.sum2, np.outer(a, b).ravel(), self.size ** self.N)

    def table(self, two, ms=None):
        """T[f, g]: what a flow g on one of the contacts beyond adds to the flow f, the other two summed up in two."""
        T = 0
        for m in (self.M if ms is None else ms):
            at, inside = self.at[m]
            T = T + two[at] * inside
        return T

    def solve(self, x, start=None, tol=1e-13, most=200000, only_full=False):
        """The steady average beyond a contact, for every flow; summed to one."""
        W, _ = self.weights(x)
        mu = W / W.sum() if start is None else start.copy()
        if only_full:
            mu = np.where(self.full, mu, 0.); mu /= mu.sum()
        for i in range(most):
            new = W * (self.table(self.two(mu, mu)) @ mu)
            new = (new + new[self.back]) / 2
            new /= new.sum()
            new = (new + mu) / 2 if i % 2 else new                  # half steps now and then, against swinging
            off = abs(new - mu).max()
            mu = new
            if off < tol:
                return mu
        return mu

    def low_edge(self):
        """Weight at which a line on empty contacts starts to run: three ways on make up for its weight."""
        f = lambda x: 3 * self.weights(x)[0][self.one[0]] / self.weights(x)[0][self.none] - 1
        hi = next(x for x in np.arange(.001, 2, .001) if f(x) > 0)
        lo = hi - .001
        for _ in range(100):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
        return lo

    def grow(self, x, mu=None):
        """In a net all of whose contacts hold as many lines as full ones do, up to pairs: by how much a contact with one line more or less gains or loses on the way
        through one voxel, all three ways on together."""
        mu = self.solve(x, only_full=True, start=mu)
        W, _ = self.weights(x)
        T = self.table(self.two(mu, mu))
        total = (W * (T @ mu)).sum()                                # mu sums to one
        J = (W[:, None] * T / total)[np.ix_(~self.full, ~self.full)]
        v = np.ones(J.shape[0])
        for _ in range(3000):
            w = J @ v; w /= np.linalg.norm(w)
            if abs(w - v).max() < 1e-14:
                break
            v = w
        return 3 * float(v @ (J @ v) / (v @ v)), mu

    def high_edge(self, lo=.3, hi=8.):
        """Weight above which every contact holds as many lines as a full one, up to pairs, so that a lone end trails a string of others."""
        mu = None
        for _ in range(45):
            mid = sqrt(lo * hi)
            g, mu = self.grow(mid, mu)
            lo, hi = (mid, hi) if g > 1 else (lo, mid)
        return sqrt(lo * hi)

    def four(self, mu, m):
        """Weight of all ways in which the lines through a voxel's four ports add up to the flow m (four numbers)."""
        two = self.two(mu, mu)
        v = np.array(m)[None, None] - self.F[:, None] - self.F[None]
        inside = (abs(v) <= self.mid).all(-1)
        return float((np.outer(mu, mu) * np.where(inside, two[self.code(np.where(inside[..., None], v, 0))], 0.)).sum())

    def look(self, x, mu=None):
        mu = self.solve(x, start=mu)
        W, taken = self.weights(x)
        N = self.N
        p = mu * mu[self.back] / W; p /= p.sum()
        ones = np.ones(N, int)
        rest = {m: self.four(mu, m * ones) for m in self.M}
        all_ = sum(rest.values())
        reach = lambda e: sum(self.four(mu, np.array(e) + m * ones) for m in self.M) / all_
        e = np.eye(N, dtype=int)
        T = self.table(self.two(mu, mu))
        total = (W * (T @ mu)).sum()
        J = W[:, None] * T / total                                  # one contact beyond at a time
        def channel(c):
            """How a small steady flow c dies out from one contact to one of the next three, and what a push on every contact drives."""
            D = (self.F @ np.array(c, float)) * mu
            alike = len(set(c)) == 1
            def keep(w):                                            # a flow turned round has the opposite sign; and four alike stay alike
                w = (w - w[self.back]) / 2
                return (np.bincount(self.kin, w) / self.many)[self.kin] if alike else w
            lam, v = 0., D / np.linalg.norm(D)
            for _ in range(4000):
                w = keep(J @ v)
                l = float(v @ w); w /= np.linalg.norm(w)
                if abs(w - v).max() < 1e-13:
                    lam = l
                    break
                lam, v = l, w
            a, step = D.copy(), D.copy()
            for _ in range(200):                                    # D + J D + J J D + ...; each step a third of the last or less
                step = keep(J @ step)
                a += step
            return lam, float((p * (self.F @ np.array(c, float)) * (2 * a / mu - self.F @ np.array(c, float))).sum())
        apart, all_alike = np.array([3, -1, -1, -1]) / sqrt(12), np.ones(4) / 2
        l1, k1 = channel(apart); l2, k2 = channel(all_alike)
        far = sqrt(2 * l2 / (3 * (1 - 3 * l2) * (1 - l2))) if 1 - 3 * l2 > 1e-12 else float("inf")
        # push between two ends far apart and close by, as shares of the push between ends of the same strand, for one and the same strand less one quarter
        near = lambda same: (same - .25) / k1 + .25 / k2
        return mu, {"x": x, "contacts one line off a full one, up to pairs": float(p[~self.full].sum()), "contacts with no flow": float(p[self.none]), "lanes taken": float((p * taken).sum() / self.k),
                    "voxels that let go, share": float(1 - rest[0] / all_), "a lone end, weight against none": reach(e[3]), "a whole set on one voxel, weight against none": reach(ones) if self.n != 1 else None,
                    "a flow apart from the others, kept from contact to contact": l1, "all four alike, kept": l2, "reach of the second light, contacts": far,
                    "flow driven by a push: apart, all alike": [k1, k2], "push on another strand's end over the push on the same strand's, beyond the reach": (0 - .25) / (1 - .25),
                    "the same within the reach": near(0) / near(1)}


if __name__ == "__main__":
    out = {"edges": {}, "looks": {}}
    name = lambda k, n: "%d lane%s, %s" % (k, "s" * (k > 1), "a voxel never lets go" if n is None else "lets go of %d lines at a time" % (4 * n))
    for k in (1, 2, 3, 4):
        for n in (None, 1, 2, 3):
            if n is not None and n > k:
                continue
            net = Net(k, n)
            out["edges"][name(k, n)] = e = [float(net.low_edge()), float(net.high_edge())]
            print(name(k, n), len(net.F), e, flush=True)
    for k, n, weights in ((1, 1, (.4, .5, .6, .7, .8)), (3, 3, (.16, .2, .25, .3, .4, .5, .6, .7, .8, .9, 1., 1.1, 1.2, 1.3, 1.4, 1.5, 1.54)), (3, 1, (.3, .6, 1., 1.3)), (4, 3, (.3, .6, 1., 1.3)), (2, 1, (.3, .6, 1.))):
        net, mu = Net(k, n), None
        rows = []
        for x in weights:
            mu, row = net.look(x, mu)
            rows.append(row)
        out["looks"][name(k, n)] = rows
    net = Net(3, 3)
    low, high = out["edges"][name(3, 3)]
    mu = net.solve(high, only_full=True)
    W, taken = net.weights(high)
    p = mu * mu[net.back] / W
    out["lanes taken at the two edges, 3 lanes and 12 lines"] = [float(net.weights(low)[1][net.none] / 3), float((p * taken).sum() / p.sum() / 3)]
    json.dump(out, open(os.path.join(HERE, "tree.json"), "w"), indent=1)
    for key, rows in out["looks"].items():
        print(key)
        for r in rows:
            print("  x %.2f | lanes taken %.4f | let go %.3e | lone end %.4f | set %s | kept apart %.6f alike %.6f | reach %.3f | drive %s | other strand near %.4f" % (r["x"], r["lanes taken"], r["voxels that let go, share"], r["a lone end, weight against none"], r["a whole set on one voxel, weight against none"], r["a flow apart from the others, kept from contact to contact"], r["all four alike, kept"], r["reach of the second light, contacts"], ["%.5f" % v for v in r["flow driven by a push: apart, all alike"]], r["the same within the reach"]))
