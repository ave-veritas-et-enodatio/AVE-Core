"""Depth behind the end of a line with two wires: does a row of places keep it light, and are partner waves left over once the weak force's
label sits on one part of the row?

A place is the whole table H of section 9PG (joint/jo_common.py), all 96 states of a voxel on Kelvin's foam. With s = +1 for ends and -1 for
missing opposite ends, and S for the film run backwards together with the exchange of plus and minus, S H = -H S and S s = -s S. A step inward
that only one hand takes is T = t s (1 + i s S) / 2: in equal parts going on as before, and a cut with a change of wire. (Standard: Kaplan
1992, in a form that needs no more than S.) For a wave of phase c along the row the table is H + t cos(c) s - t sin(c) S, so for any foam

    light halves at one end of a row = count of H at the price less t, minus count of H at the price plus t                      (part 2)
    loss of a stage: level at rest of H at the price plus or minus t cosh(K) = t sinh(K), factor exp(-K)                       (part 1)

1 row       levels at rest by the number of places, the stage against the law, the least level of other waves, the speed
2 count     light electrons of one place by its price
3 cut       a label on the outer part of the row: the levels left over, with a coat's joint across the cut
4 grips     random ties on the last two places of the labelled part, alike for both labels: is the leftover half gone?
5 uneven    parts 1 and 3 on foams without order that are their own mirror image
6 stage     what the filled levels give off for one more stage
Energies in steps, lengths in mean distances of neighbors.
bh_row.py > out/row.txt       writes out/row.json as well, three minutes and a half"""
import itertools
import json
import os
import sys
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("AVE_SCRIPTS", HERE.parent))
OUT = Path(os.environ.get("BH_OUT", HERE / "out"))
sys.path[:0] = [str(ROOT / "magnet-and-weight")]
import mg_common as mg          # noqa: E402
import numpy as np              # noqa: E402
import scipy.sparse as sp       # noqa: E402
import scipy.sparse.linalg as spl  # noqa: E402

jo, te = mg.jo, mg.te
BALANCE = 6.4746
ALONG = np.array([1, 2, 3.]) / np.sqrt(14)


class Row:
    """A foam's table and its row. n: places of the pointer, so 4 n states for each place of the row."""

    def __init__(self, table, n):
        self.t, self.n, self.dim = table, n, 4 * n
        self.s = np.r_[np.ones(2 * n), -np.ones(2 * n)]
        self.S = sp.kron(sp.csr_matrix(jo.swap_all(1, -1)), sp.eye(n), format="csr")
        self.sides = jo.Sides(n, -1)
        s = sp.diags(self.s)
        assert abs(self.S @ s + s @ self.S).max() < 1e-12 and abs(self.S @ self.H((.3, .7, -.2), 1.) + self.H((.3, .7, -.2), 1.) @ self.S).max() < 1e-12
        self.one_way = (s @ (sp.eye(self.dim) + 1j * s @ self.S) / 2).tocsr()       # the step inward, for a strength of one

    def H(self, k, price):
        return (self.t.at(k, dense=False) + price * sp.diags(self.s)).tocsr()

    def priced(self, price):
        """one place with its price, in the form that jo.index asks for"""
        def at(k, along=None, dense=True):
            return self.t.at(k, along=along, dense=dense) + (price * sp.diags(self.s) if along is None else 0 * self.t.at(k, dense=False))
        return SimpleNamespace(at=at)

    def row(self, k, price, steps):
        """steps: strength of each step along the row, so one place more than steps"""
        N = len(steps) + 1
        down = sp.kron(sp.diags([np.asarray(steps, float)], [-1], shape=(N, N)), self.one_way)
        return (sp.kron(sp.eye(N), self.H(k, price)) + down + down.conj().T).tocsc()

    def levels(self, k, price, steps):
        return np.linalg.eigvalsh(self.row(k, price, steps).toarray())

    def low(self, k, price, steps, many=6, states=False):
        """the levels nearest nought of a large row"""
        M = self.row(k, price, steps)
        e, v = spl.eigsh(M, k=many, sigma=1e-7, which="LM", v0=np.ones(M.shape[0], complex))
        i = np.argsort(abs(e))
        return (abs(e[i]), v[:, i]) if states else abs(e[i])


def kelvin():
    foam = te.Foam(*te.kelvin(3))
    pl = jo.Places(foam)
    _, name = jo.one_voxel(foam, pl)
    table = jo.fold(pl.table(price=0.), name, 24, foam.n)
    ways = np.unique(np.round(table.D, 6), axis=0)
    ways = ways[np.linalg.norm(ways, axis=1) > 1e-6]
    net = min((np.array(t) for t in itertools.combinations(ways, 3) if abs(np.linalg.det(np.array(t))) > 1e-6), key=lambda t: (round(abs(np.linalg.det(t)), 6), np.linalg.norm(t)))
    return Row(table, 24), net


def waves(net, N):
    return np.array(list(itertools.product(range(N), repeat=3))) / N @ (2 * np.pi * np.linalg.inv(net).T)


class Law:
    """the loss of a stage from the level at rest of one place alone"""

    def __init__(self, r):
        a, b = (np.asarray(r.sides.q(m).todense()) for m in (r.H((0, 0, 0), 0.), sp.diags(r.s).tocsr()))
        self.p = np.linspace(0, 16, 3201)
        self.w = np.array([np.linalg.svd(a + p * b, compute_uv=False)[-1] for p in self.p])

    def factor(self, price, t):
        K = np.linspace(1e-4, 5, 4000)
        out = []
        for sign in (1, -1):
            v = np.interp(price + sign * t * np.cosh(K), self.p, self.w) - t * np.sinh(K)
            out += list(np.exp(-K[np.nonzero(v[:-1] * v[1:] < 0)[0]]))
        return max(out)


def part_row(r, net, law):
    out = []
    grid = waves(net, 6)[1::7]
    for price, t in ((BALANCE, .5), (BALANCE, 1.), (6., 1.), (7., 1.)):
        rest = {N: float(np.sort(abs(r.levels((0, 0, 0), price, [t] * (N - 1))))[0]) for N in (2, 4, 6, 8, 10, 12)}
        e = np.sort(abs(r.levels((0, 0, 0), price, [t] * 7)))
        other = min(float(abs(r.levels(k, price, [t] * 7)).min()) for k in grid)
        near = np.sort(abs(r.levels(.01 * ALONG, price, [t] * 7)))[0]
        out.append({"price": price, "step": t, "lowest at rest by places": rest, "how many": int((e < 2 * e[0]).sum()), "next at rest": float(e[4]), "least of %d other waves" % len(grid): other,
                    "speed": float(np.sqrt(near ** 2 - e[0] ** 2) / .01), "factor of a stage, seen": (rest[12] / rest[8]) ** .25, "by the law": law.factor(price, t)})
        q = out[-1]
        print(f"price {price}, step {t}: lowest at rest by places", {N: float(f"{v:.2g}") for N, v in rest.items()}, f"({q['how many']} of them), next at rest {e[4]:.2f}, least of other waves {other:.2f}, speed {q['speed']:.4f}",
              f"factor of a stage {q['factor of a stage, seen']:.3f}, by the law {q['by the law']:.3f}")
    best = min((law.factor(BALANCE + d * t, t), t, BALANCE + d * t) for t in np.arange(.2, 2.01, .1) for d in np.arange(-.8, .81, .1))
    print("the best stage, factor, step, price:", np.round(best, 3), "decibels", round(-20 * np.log10(best[0]), 2))
    return {"rows": out, "best stage: factor, step, price": best}


def part_count(r, net):
    ks = waves(net, 10) + .01
    volume = (2 * np.pi) ** 3 / abs(np.linalg.det(net))
    out = {p: float(jo.index(r.priced(p), r.sides, ks, volume)) for p in (4.7, 5.4, 6., 7., 8.)}
    print("light electrons of one place by its price:", {p: round(v, 2) for p, v in out.items()})
    return out


def part_cut(r, t=.5, m=12):
    """m labelled places and m unlabelled ones. With no joint each part has two ends of its own; the label also has a second value, the neutrino's, on its own part only"""
    out = []
    for joint in (0., 1e-3, 1e-2):
        e, v = np.linalg.eigh(r.row((0, 0, 0), BALANCE, [t] * (m - 1) + [joint] + [t] * (m - 1)).toarray())
        i = np.argsort(abs(e))[:9]
        share = (abs(v[:, i]) ** 2).reshape(2 * m, r.dim, -1).sum(1)[m - 3:m + 3].sum(0)
        out.append({"joint": joint, "levels at rest": abs(e[i]), "share within three places of the cut": share})
        print("joint", joint, "levels", np.array2string(abs(e[i]), precision=2), "share at the cut", share.round(2))
    return out


def part_grips(r, t=.5, m=8, draws=8):
    """ties of both parts that keep the label and a film run backwards"""
    rng = np.random.default_rng(7)
    F = np.kron(np.eye(2), np.kron(np.kron(np.eye(2), np.array([[0, -1], [1, 0]])), np.eye(r.n)))
    out = []
    for size in (.5, 2., 8.):
        for _ in range(draws):
            A = rng.normal(size=(2 * r.dim,) * 2) + 1j * rng.normal(size=(2 * r.dim,) * 2)
            A = A + A.conj().T
            A = A + F @ A.conj() @ F.T
            G = np.zeros((m * r.dim,) * 2, complex)
            G[-2 * r.dim:, -2 * r.dim:] = A * size / np.linalg.norm(A, 2)
            e, v = np.linalg.eigh(r.row((0, 0, 0), BALANCE, [t] * (m - 1)).toarray() + G)
            share = (abs(v) ** 2).reshape(m, r.dim, -1).sum(1)[-4:].sum(0)
            at = [i for i in np.argsort(abs(e))[:12] if share[i] > .6][:2]                      # the leftover half, twofold by the film
            P = v[:, at]
            slope = np.linalg.eigvalsh(P.conj().T @ np.kron(np.eye(m), r.t.at(along=ALONG)) @ P)
            out.append({"strength": size, "level at rest": float(e[at[0]]), "twofold to": float(abs(e[at[0]] - e[at[1]])), "its speeds": slope.tolist(), "share on the last four": float(share[at[0]])})
    for size in (.5, 2., 8.):
        x = [o for o in out if o["strength"] == size]
        print(f"grips of {size}: levels at rest {min(o['level at rest'] for o in x):.3f} to {max(o['level at rest'] for o in x):.3f}, twofold to {max(o['twofold to'] for o in x):.0e},"
              f" speeds {min(o['its speeds'][1] for o in x):.3f} to {max(o['its speeds'][1] for o in x):.3f}, share on the last four {min(o['share on the last four'] for o in x):.2f} at least")
    return out


def part_uneven(seed, t=1., voxels=12):
    end = mg.End(mg.foam("own", voxels, seed))
    r = Row(end.t, end.n)
    price = mg.balance(end).price
    rest = {N: r.low((0, 0, 0), price, [t] * (N - 1))[[0, 3, 4]].tolist() for N in (2, 4, 6)}
    cut = r.low((0, 0, 0), price, [t] * 2 + [0.] + [t] * 2, many=10)
    out = {"balance": price, "lowest, fourth and fifth at rest by places": rest, "cut in the middle of six places": cut.tolist()}
    print(f"foam without order {seed}: balance {price:.4f}", {N: np.round(x, 4).tolist() for N, x in rest.items()}, "cut in the middle:", cut.round(4))
    return out


def part_stage(r, net, t=1.):
    ks = waves(net, 4) + .1
    full = [np.mean([np.sum(e[e < 0]) for e in (r.levels(k, BALANCE, [t] * (N - 1)) for k in ks)]) for N in (1, 2, 3, 4, 5, 6)]
    gain = np.diff(full) - full[0]
    print("filled levels, steps a voxel: one place alone", round(full[0], 2), "tied to the row, each further one gives off", (-gain).round(3))
    return {"one place alone": full[0], "given off by the tie of each further place": (-gain).tolist()}


if __name__ == "__main__":
    r, net = kelvin()
    out = {"row": part_row(r, net, Law(r)), "count": part_count(r, net), "cut": part_cut(r), "grips": part_grips(r), "stage": part_stage(r, net), "uneven": {seed: part_uneven(seed) for seed in (0, 1)}}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "row.json").write_text(json.dumps(out, indent=1, default=lambda x: x.tolist() if isinstance(x, (np.ndarray, np.generic)) else float(x)) + "\n")
