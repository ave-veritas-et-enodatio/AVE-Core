"""At which strengths do the nodes of neighboring voxels fall in step? The recipe of the test note, section 3. Lines Q944, Q945, Q946 and Q948.

START, from weak nodes: U A = 2, A = -e''(0), e(D) the energy of the filled levels for one two-part wave with the same pairing D at every voxel.
END, from strong nodes: first = g J, J = 4 k [e_any(D) - e(D)] at D = U / 2, e_any the same with a pointer that has any direction at each voxel and
surroundings taken in the mean. All waves that the nodes hold are worked with their full surroundings on the net; those that no node holds are left as
they are. SHORT FORM: J = k m / D, m the mean square of the steps among the waves held. Where a voxel has more than one node, all start and all end
together: A and J are then means over the nodes, which can only make the stretch narrower.

runs                    Q944. The five published runs.
alone                   Q945, Q948. The cubic and the four-port net with nothing but two-part waves, all held.
middle [M]              Q945. The middle of the row, a node for each hand at every depth, M^3 cells of wave numbers.
inner WHERE [N] [M]     Q945. The inner end of a row of N waves. WHERE: own, the twins' own part; whole, a node for each hand on the last depth;
                        two and three, a node for each hand on the last two or three depths.
mixtures                Q946. Charging energies of their own for the six and for the four numbers, in the short form.
Writes out/step_<task>.json."""
import itertools, json, math, os, sys, time

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "ohms"), os.path.join(HERE, "..", "barrier")]
from br_loads import inside                                  # noqa: E402
from nd_voxel import levels, levels_split                    # noqa: E402
from oh_load import B, E4, VOLUME, WAYS, endless, parts      # noqa: E402

STEP, STEEP, TIED = 1., 1.8, json.load(open(os.path.join(HERE, "..", "barrier", "out", "loads_1_plain.json")))["found"]["tied"]
ANGLE, SHARE = np.polynomial.legendre.leggauss(48)
ANGLE, SHARE = (ANGLE + 1) * math.pi / 4, SHARE * math.pi / 4
BEAT, WEIGHT = np.tan(ANGLE), SHARE / np.cos(ANGLE) ** 2      # beats from nought to infinity, in hops


class Alone:
    """A net all of whose waves are held; only the levels count. They are sorted into narrow bins."""

    def __init__(self, e, bins=3000):
        e, self.nodes = np.asarray(e).ravel(), 1
        n, edge = np.histogram(e, bins)
        at = np.histogram(e, edge, weights=e * e)[0]
        self.e2, self.p = at[n > 0] / n[n > 0], n[n > 0] / n.sum()
        self.square = float((e * e).mean())
        self.start = float((1 / e).mean())

    def alike(self, D):
        """The pairing that a uniform D brings about, for one two-part wave."""
        return D * float(self.p @ (1 / np.sqrt(self.e2 + D * D)))

    def anyhow(self, D):
        """The same when each voxel's pointer has any direction. y is what the pointers add to the beat, found by halving."""
        x = BEAT
        lo, hi = np.zeros_like(x), D * D / x + x + 1
        for _ in range(60):
            y = (lo + hi) / 2
            z = x + y
            up = (self.p * z[:, None] / (z[:, None] ** 2 + self.e2)).sum(1) > y / (D * D + y * y)
            lo, hi = np.where(up, y, lo), np.where(up, hi, y)
        h = (lo + hi) / 2 / D ** 2
        return 2 / math.pi * float(WEIGHT @ (D * h * h / (1 + (D * h) ** 2)))


class Row:
    """A row on the four-port net. The held waves are given as groups, each a set of 4 orthonormal columns per cell of two voxels: one hand of one depth."""

    def __init__(self, H, P, nodes, start_with=None):
        """H: matrices for all wave numbers; P: columns (waves, 4 per group)."""
        e, U = np.linalg.eigh(H)
        w = P.conj().T @ U                                   # wave number, held, level
        self.groups, self.nodes = P.shape[1] // 4, nodes
        den = 1 / (1j * BEAT[:, None, None] - e[None])
        self.out = np.einsum("kan,xkn,kbn->xkab", w, den, w.conj(), optimize=True)
        den = 1 / (1j * BEAT[:, None, None] + e[None])
        self.back = np.einsum("kan,xkn,kbn->xkab", w, den, w.conj(), optimize=True)
        self.ones, d = np.eye(P.shape[1]), P.shape[1]
        self.inv = np.linalg.inv(self.out)
        # matrix of pulls between groups at the start, per voxel
        pull = -np.einsum("x,xkab,xkba->xab", WEIGHT, self.out, self.back, optimize=True).real / len(H) / math.pi / 2
        self.start_matrix = pull.sum(0).reshape(self.groups, 4, self.groups, 4).sum((1, 3))
        self.start = float(self.start_matrix.sum()) / nodes
        HP = np.einsum("ia,kij,jb->kab", P.conj(), H, P, optimize=True)
        sq = (abs(HP) ** 2).mean(0).reshape(self.groups, 4, self.groups, 4).sum((1, 3)) / 4
        self.square = float(sq.sum()) / nodes
        own = np.einsum("xaa->xa", self.out.mean(1)).reshape(len(BEAT), self.groups, 4).mean(2)
        self.uneven, self.y = float(abs(own.real).max() / abs(own).max()), None

    def alike(self, D):
        """Total pairing per voxel for a uniform D, all groups together."""
        d = len(self.ones)
        # anomalous part of the inverse of [[1/out, -D], [-D, 1/back]]
        F = np.linalg.solve(np.linalg.inv(self.back) / D - D * self.out, self.out)
        return float(abs(np.einsum("x,xkaa->", WEIGHT, F)) / F.shape[1]) * 2 / math.pi / 4

    def anyhow(self, D):
        """Any direction at each voxel, each node's surroundings in the mean. One number y for each group and beat, found by Newton's rule on log y."""
        n, g = len(BEAT), self.groups

        def miss(z, at):
            """What the logarithm of y lacks at the beats `at`."""
            G = np.linalg.inv(self.inv[at] + 1j * (np.repeat(np.exp(z), 4, axis=1)[:, None, :, None] * self.ones))
            mean = lambda v: v.sum(1).reshape(len(at), g, 4).mean(2)
            # what a node's own surroundings leave, 1 / m - y, written so that nothing large cancels
            rest = mean(np.einsum("xkab,xkba->xka", self.inv[at], G).real) / mean(-np.einsum("xkaa->xka", G).imag)
            return np.log(D * D / rest) - z

        z = np.tile(np.log(D * D / (BEAT + D))[:, None], (1, g)) if self.y is None else np.log(self.y[0] * D / self.y[1])
        left = np.arange(n)
        for turn in range(60):
            f = miss(z[left], left)
            far = abs(f).max(1) > 1e-8
            left, f = left[far], f[far]
            if not len(left):
                break
            J = np.stack([(miss(z[left] + 1e-4 * (np.arange(g) == a), left) - f) / 1e-4 for a in range(g)], axis=2)
            step = -np.linalg.solve(J, f[:, :, None])[:, :, 0]
            z[left] += step * np.minimum(1, 1.5 / np.maximum(abs(step).max(1), 1e-300))[:, None]
        assert not len(left)
        y = np.exp(z)
        self.y, self.turns = (y, D), max(turn, getattr(self, "turns", 0))
        h = y / D ** 2
        return 2 / math.pi * float(WEIGHT @ (D * h * h / (1 + (D * h) ** 2)).sum(1))


GRID = np.geomspace(.03, 600, 84)


def gain(net, D):
    """What pointing alike gains over any direction up to a pairing D, for one two-part wave of each held kind, per node. Worked once on a grid."""
    if not hasattr(net, "gained"):
        net.more = np.array([net.alike(d) - net.anyhow(d) for d in GRID]) / net.nodes
        fine = np.geomspace(GRID[0], GRID[-1], 4000)
        more = CubicSpline(np.log(GRID), net.more)(np.log(fine))
        area = np.concatenate([[more[0] * fine[0] / 2], more[0] * fine[0] / 2 + np.cumsum(np.diff(fine) * (more[1:] + more[:-1]) / 2)])
        net.gained = CubicSpline(np.log(fine), area)
    assert GRID[0] < D < GRID[-1]
    return float(net.gained(math.log(D)))


def pull(net, v, k, short):
    """What the pull into step lowers the pointer's first turn by; v holds the node's levels."""
    D = v["tie"] / 2
    J = k * net.square / D if short else 4 * k * gain(net, D)
    return J * (3 * v["share"] + v["tie"] * ((1 - v["share"]) / (v["one"] + v["other"] - v["first"]) - 1 / (2 * v["one"])))


def stretch(net, k, node, short=False):
    """Start and end in V, for a node whose levels at V = 1 are given. The end is the strongest node that still falls in step."""
    scaled = lambda V: {q: x * V if q != "share" else x for q, x in node.items()}
    over = lambda V: pull(net, scaled(V), k, short) / (V * node["first"]) - 1
    start, end = 2 / (node["tie"] * net.start), math.sqrt(pull(net, node, k, True) / node["first"]) if net.square else 0.
    out = {"start": start}
    if not short:
        V = 3 * max(end, start)
        most = -1.
        while (now := over(V)) < 0 and V > start / 2:
            most, V = max(most, now), V / 1.15
        if now < 0:
            return out | {"end": 0., "nominal stretch": 0., "pull over turning, at most": max(most, now) + 1}
        end = brentq(over, V, 1.15 * V, rtol=1e-4)
    return out | {"end": end, "nominal stretch": end / start}


def mixed(k, V, W, W6, W4):
    """The short form for a node whose six and four numbers have charging energies of their own, on the net that is kindest to it, all of whose levels
    are alike. In step from the weaker start of the two sorts to the stronger end of the two."""
    one, sort = levels_split(k, V, W, W6, W4)
    turn = {c: 6 * k * v["share"] / v["tie"] + 2 * k * (sum(p / (e - v["first"] + one) for p, e in v["rest"]) - 1 / (2 * one)) for c, v in sort.items()}
    return max(v["tie"] for v in sort.values()) / 2 * math.sqrt(max(max(turn[c], 0) / sort[c]["first"] for c in sort))


def charged(net, k, W, short):
    """Start and end in V when the charging energy W, in hops, stays as it is."""
    over = lambda V: pull(net, levels(10, k, V, W), k, short) / levels(10, k, V, W)["first"] - 1
    start = brentq(lambda V: levels(10, k, V, W)["tie"] * net.start - 2, 0, 9)
    V = 9.
    while over(V) < 0:
        V /= 1.1
    end = brentq(over, V, 1.1 * V, rtol=1e-4)
    return {"start": start, "end": end, "nominal stretch": end / start}


def honeycomb(m=1200):
    x = 2 * math.pi * (np.arange(m) + .5) / m
    a, b = np.meshgrid(x, x)
    return abs(1 + np.exp(1j * a) + np.exp(1j * b))


def cubic(m=72):
    s = np.sin(2 * math.pi * (np.arange(m) + .5) / m) ** 2
    return np.sqrt(s[:, None, None] + s[None, :, None] + s[None, None])


def zone(m):
    x = (np.array(list(itertools.product(range(m), repeat=3))) + .5) / m
    x = x[[tuple(v) > tuple((1 - v) % 1) for v in x]] if m % 2 == 0 else x      # k and -k count alike
    return x @ B


def four_port(m=48):
    k = zone(m)
    w = np.exp(1j * k @ WAYS[1:5].T) @ WAYS[1:5]
    a, b = (abs(w) ** 2).sum(1), np.linalg.norm(np.cross(w, w.conj()).imag, axis=1)
    return np.sqrt(np.maximum(np.concatenate([a + b, a - b]), 0))


def lattice_in_time(d, m):
    """Mean of one over the sum of d squared sines, carried to the limit of a fine grid from m and m / 2 places a side."""
    def mean(m):
        s = np.sin(2 * math.pi * (np.arange(m) + .5) / m) ** 2
        t = s
        for _ in range(d - 1):
            t = np.add.outer(t, s).ravel()
        return float((1 / t).mean())
    gain = 2 ** (d - 2)
    return (gain * mean(m) - mean(m // 2)) / (gain - 1)


RUNS = {"three directions in all, lattice in time too, four strands on a site": (3, (.943, .943)), "four directions in all, the same": (4, (1.60, 1.81)),
        "honeycomb, four kinds, a four-wave joint of both signs": ({"first": 1., "one": 1., "tie": 1., "share": 1., "other": 1.}, (2.00, 2.00)),
        "honeycomb, two layers, spins tied across": ({"first": .75, "one": .75, "tie": .75, "share": 1., "other": .75}, (2.597, 2.597)),
        "honeycomb, two layers, spins and charges tied across": ({"first": .5, "one": .75, "tie": 1., "share": 1., "other": .75}, (2.45, 3.49))}


ROWS = (("one family", 10, 8), ("three families", 10, 24), ("k = 1, six numbers", 6, 1), ("k = 1, four numbers", 4, 1), ("k = 2, six numbers", 6, 2), ("k = 4, six numbers", 6, 4))     # the last four added after


def show(name, out):
    print(name, {k: (round(v, 4) if isinstance(v, float) else v) for k, v in out.items()}, flush=True)
    return out


if __name__ == "__main__":
    task, more, begin, out = sys.argv[1], sys.argv[2:], time.time(), {}
    if task == "runs":
        net = Alone(honeycomb())
        for name, (node, seen) in RUNS.items():
            if isinstance(node, int):
                d = node
                a = lattice_in_time(d, {3: 160, 4: 64}[d])
                r = {"short": {"start": 1 / a, "end": d / 2, "nominal stretch": d / 2 * a}}
            else:
                r = {"short": stretch(net, 1, node, True), "full": stretch(net, 1, node)}
            out[name] = {"published start and end": seen} | r
            show(name, out[name])
        out["mean of one over the level, honeycomb"], out["mean square"] = net.start, net.square
    elif task == "alone":
        for name, net in (("cubic", Alone(cubic())), ("four-port", Alone(four_port()))):
            r = {"mean of one over the level": net.start, "mean square of the levels": net.square, "net's number c": net.square * net.start ** 2}
            for what, n, k in (("one family", 10, 8), ("three families", 10, 24), ("k = 1, six numbers", 6, 1), ("k = 1, four numbers", 4, 1), ("k = 2, six numbers", 6, 2), ("k = 4, six numbers", 6, 4), ("k = 4, nine numbers", 9, 4), ("one family, eleven numbers", 11, 8)):
                v = levels(n, k)
                r[what] = {"short": stretch(net, k, v, True)} | ({"full": stretch(net, k, v)})
                show(name + ", " + what, r[what])
            out[name] = r
    elif task == "mixtures":
        fine = np.concatenate([[0], np.geomspace(.01, 100, 41)])
        for k in (8, 24):
            rows = [(mixed(k, V, W, a, b), V, W, a, b) for V, W in ((1, 0), (1, .1), (1, .3), (1, 1), (1, 3), (1, 10), (1, 100), (0, 1)) for a in fine for b in fine]
            low = min(rows)
            out[f"k = {k}"] = {"plain node": mixed(k, 1, 0, 0, 0), "charging energy alone": mixed(k, 0, 1, 0, 0), "lowest of all mixtures": low[0], "there V, W, W6, W4": low[1:], "mixtures tried": len(rows)}
            print(out[f"k = {k}"], flush=True)
        def store(m):
            c = np.cos(2 * math.pi * (np.arange(m) + .5) / m)
            f = abs(np.exp(1j * zone(m) @ E4.T).sum(1)) ** 2
            return np.array([(1 / (6 - 2 * (c[:, None, None] + c[None, :, None] + c))).mean(), (4 / (16 - f)).mean() / (3 * VOLUME / 4)])
        store = dict(zip(("cubic", "four-port"), (2 * store(48) - store(24)).tolist()))      # the error goes as one over m
        for name, net, hops in (("cubic", Alone(cubic()), 1.), ("four-port", Alone(four_port()), 4 / 3)):
            alone = levels(10, 8, 0., 1.)
            out[name + ", charging energy alone"] = show(name + ", charging energy alone", {"short": stretch(net, 8, alone, True), "full": stretch(net, 8, alone)})
            W = 2 * math.pi / 40 * store[name] * hops         # a charge of one on a voxel stores g^2 store / 2 in hbar c / d; the turns' squares count double
            r = {"what one charge stores, hbar c / d": store[name], "W, hops": W}
            for short in (True, False):
                a, b = charged(net, 8, 0., short), charged(net, 8, W, short)
                r["short" if short else "full"] = {"without": a, "with the known forces": b, "change": b["nominal stretch"] / a["nominal stretch"] - 1}
            out[name] = show(name, r)
    elif task == "middle":
        m = int(more[0]) if more else 8
        kw = {a: b for a, b in inside(STEP, STEEP, TIED, "plain").items() if a != "j"}
        t = 2 * math.pi * (np.arange(12) + .5) / 12
        T, k = endless(t, **kw), zone(m)
        H = np.einsum("kb,btij->ktij", np.exp(1j * k @ WAYS.T), T).reshape(-1, 8, 8)
        x = np.array([[1, 1], [1, -1]]) / 2 ** .5
        P = np.concatenate([np.kron(np.eye(2), np.kron(x[:, s:s + 1], np.eye(2))) for s in (0, 1)], axis=1)
        net = Row(H, P, 2)
        out = {"uneven": net.uneven, "pulls between the hands at the start": net.start_matrix.tolist(), "mean of one over the level": net.start, "mean square": net.square, "net's number c": net.square * net.start ** 2}
        for what, n, kk in ROWS:
            v = levels(n, kk)
            out[what] = {"short": stretch(net, kk, v, True), "full": stretch(net, kk, v)}
            show(f"middle {m}, " + what, out[what])
    elif task == "inner":
        where, N, m = more[0], int(more[1]) if len(more) > 1 else 8, int(more[2]) if len(more) > 2 else 8
        kw = {a: b for a, b in inside(STEP, STEEP, TIED, "plain").items() if a != "j"}
        T, k = parts(N, gap=False, **kw), zone(m)
        H = np.einsum("kb,bij->kij", np.exp(1j * k @ WAYS.T), T)
        x = np.array([[1, 1], [1, -1]]) / 2 ** .5
        e, U = np.linalg.eigh(T.sum(0))
        near = U[:, np.argsort(abs(e))[:4]]
        last = near[8 * (N - 1):]
        hand = int(np.linalg.norm(np.kron(np.eye(2), np.kron(x[:, 1:].T, np.eye(2))) @ last) > np.linalg.norm(np.kron(np.eye(2), np.kron(x[:, :1].T, np.eye(2))) @ last))
        col = lambda depth, s: np.kron(np.eye(N)[:, depth:depth + 1], np.kron(np.eye(2), np.kron(x[:, s:s + 1], np.eye(2))))
        held = [(N - 1, hand)] if where == "own" else [(N - 1 - d, s) for d in range({"whole": 1, "two": 2, "three": 3}[where]) for s in (hand, 1 - hand)]
        net = Row(H, np.concatenate([col(d, s) for d, s in held], axis=1), len(held))
        out = {"waves in the row": N, "cells a side": m, "uneven": net.uneven, "pulls between groups at the start": net.start_matrix.tolist(), "A": net.start, "mean square of the direct steps": net.square}
        print({k: v for k, v in out.items()}, flush=True)
        for what, n, kk in ROWS:
            v = levels(n, kk)
            out[what] = {"short": stretch(net, kk, v, True), "full": stretch(net, kk, v)}
            show(f"inner {where} {N} {m}, " + what, out[what])
    if task in ("middle", "inner"):
        out["turns of the slowest sum"] = net.turns
    out["seconds"] = round(time.time() - begin, 1)
    print(out["seconds"], out.get("turns of the slowest sum"))
    json.dump(out, open(os.path.join(HERE, "out", "step_" + "_".join([task, *more]) + ".json"), "w"), indent=1)
