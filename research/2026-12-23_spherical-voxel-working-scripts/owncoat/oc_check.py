"""Second workings for oc_net.py and oc_voxel.py.

Usage: oc_check.py <part> <folder with net.json, rings.json>
  uneven      averages in which every voxel and every half may differ, searched from states drawn by chance: is the even coat the best, on the block of 16 and on larger pieces of the net?
  published   the same averages put on the published flat medium with three ports: do they give back its thresholds?
  walk        F and <1/|g|> from the net's own waves instead of the four random steps
  whole       the block of 8 from the turning voxels themselves, 4.6 million states, against the lowest ring pattern"""
import itertools, json, math, os, sys
import numpy as np
from scipy.optimize import brentq
from scipy.sparse.linalg import LinearOperator, eigsh

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import oc_net as net                                                                               # noqa: E402
from oc_voxel import PORTS, block, click, sixteen                                                   # noqa: E402


# ---------------------------------------------------------------- averages with every voxel free

def piece(L):
    """L x L x L cells of the four-port net, closed on itself, rings at rest; a sign on every contact that leaves through a face keeps waves of no weight out."""
    cells = list(itertools.product(range(L), repeat=3))
    number = {c: i for i, c in enumerate(cells)}
    contacts, u = [], []
    for i, c in enumerate(cells):
        for k in range(4):
            to = [x + (k == q + 1) for q, x in enumerate(c)]
            u.append(math.prod(-1 if x == L else 1 for x in to))
            contacts.append((i, len(cells) + number[tuple(x % L for x in to)], k))
    return contacts, 2 * len(cells), np.array(u, float)


def settle(contacts, V, u, N, p, start, rounds=4000, keep=0.5):
    """The lowest state by averages for t = 1, the mixed rule. Halves of loads 0..2N-1 and the bare twist 2N on every voxel; g[i, j] = -i <x_i x_j>. Every contraction is kept."""
    S = 2 * N + 1
    a, b = np.array([c[0] for c in contacts]), np.array([c[1] for c in contacts])
    g = start - start.T
    if p == 0:
        keep = 0
    last = 0.0
    def parts(g):
        G = g.reshape(S, V, S, V)
        z = 2 * N
        return G, z
    for r in range(rounds):
        G, z = parts(g)
        A = np.zeros((S, V, S, V))                                                                # -2 dE/dg, one half of each pair
        E = 0.0
        run = G[z, a, z, b]
        for q in range(2 * N):
            go, pa, pb, x, y = G[q, a, q, b], G[q, a, z, a], G[q, b, z, b], G[q, a, z, b], G[q, b, z, a]
            E += 0.5 * (u * go).sum() + p / 2 * (go * run - pa * pb + x * y).sum()
            np.add.at(A, (q, a, q, b), -u - p * run)
            np.add.at(A, (z, a, z, b), -p * go)
            np.add.at(A, (q, a, z, a), p * pb)
            np.add.at(A, (q, b, z, b), p * pa)
            np.add.at(A, (q, a, z, b), -p * y)
            np.add.at(A, (q, b, z, a), -p * x)
        A = A.reshape(S * V, S * V)
        A = A - A.T
        w, v = np.linalg.eigh(1j * A)
        pos = v[:, w > 0]
        new = 2 * (pos @ pos.conj().T).imag
        change = abs(new - g).max()
        g = keep * g + (1 - keep) * new
        if change < 1e-7:
            break
        last = E
    G, z = parts(g)
    pair = np.array([[G[q, v_, z, v_] for q in range(2 * N)] for v_ in range(V)])                  # the coat on every voxel: an arrow in the space of the loads' halves
    return E / len(contacts), pair, r


def uneven(folder):
    rings, out, rng = json.load(open(os.path.join(folder, "rings.json")))["block of 16"], {}, np.random.default_rng(5)
    jobs = [("block of 16, best rings", sixteen(), 16, np.array(rings["signs"]), 1, [0.1, 0.2, 0.3, 0.4, 0.5, 0.7, 1.0], 6),
            ("block of 16, rings at rest", sixteen(), 16, np.array(rings["signs, at rest"]), 1, [0.1, 0.2, 0.3, 0.4, 0.5, 0.7, 1.0], 6),
            ("128 voxels", *piece(4), 1, [0.12, 0.2, 0.35, 0.5], 2),
            ("block of 16, two kinds, rings at rest", sixteen(), 16, np.array(rings["signs, at rest"]), 2, [0.1, 0.3, 0.5, 1.0], 6),
            ("block of 16, three kinds, rings at rest", sixteen(), 16, np.array(rings["signs, at rest"]), 3, [0.1, 0.4, 0.7, 1.0], 6),
            ("128 voxels, two kinds", *piece(4), 2, [0.5], 1),
            ("128 voxels, three kinds", *piece(4), 3, [0.5], 1)]
    for name, contacts, V, u, N, ps, tries in jobs:
        M = np.zeros((V // 2, V // 2))
        for (a, b, _), x in zip(contacts, u):
            M[a, b - V // 2] += x
        speeds = np.linalg.svd(M, compute_uv=False)
        d, q = lambda x: float((speeds ** 2 / np.sqrt(speeds ** 2 + x * x)).mean() / 4), lambda x: float((x / np.sqrt(speeds ** 2 + x * x)).mean())
        F0 = d(0.0)
        for p in ps:
            even = min((-((N - 1) * F0 + (d(x) + F0) / 2) - p * ((N - 1) * F0 * d(x) + (d(x) + F0) * d(x) / 2 + q(x) ** 2 / 2), q(x) ** 2) for x in np.concatenate([[0], np.geomspace(1e-3, 300, 4000)]))
            found = []
            for _ in range(tries):
                S = 2 * N + 1
                found.append(settle(contacts, V, u, N, p, rng.normal(size=(S * V, S * V)) * 0.3))
            E, pair, r = min(found, key=lambda f: f[0])
            strength = (pair ** 2).sum(1)
            along = pair / np.maximum(np.sqrt(strength), 1e-12)[:, None]
            out["%s, p = %g" % (name, p)] = {"even state": even[0], "strength of its coat": even[1], "best found": float(E), "strength on the voxels, least and most": [float(strength.min()), float(strength.max())],
                                             "least agreement of direction between voxels": float((along @ along.T).min()) if strength.min() > 1e-4 else None, "all tries": sorted(float(f[0]) for f in found)}
            print(name, p, {k: v for k, v in out[list(out)[-1]].items()}, flush=True)
            json.dump(out, open(os.path.join(folder, "uneven.json"), "w"), indent=1)


# ---------------------------------------------------------------- the published flat medium

def published(folder):
    """Three halves on every voxel of the flat net with three ports, all three running with strength K, and a push J between neighbors' directions. In terms of the halves' hops D1, D2, D3
    the push is -J (D1 D2 + D2 D3 + D3 D1). In the ordered state two halves are paired on every voxel, the other way round on the second kind of voxel."""
    n = 1500
    k = (np.arange(n) + 0.5) * 2 * math.pi / n
    g = abs(1 + np.exp(1j * k)[:, None] + np.exp(1j * k)[None, :]).ravel()
    f, c = g.mean() / 3, (1 / g).mean()
    d, q = lambda x: float((g * g / np.sqrt(g * g + x * x)).mean() / 3), lambda x: float((x / np.sqrt(g * g + x * x)).mean())
    def sets_in(E):
        """Where the level first bends down at a small coat; the coat is weak there, so its cube counts, and the search goes down in x."""
        def bend(J):
            return min(E(x, J) for x in (0.003, 0.01, 0.03, 0.1)) - E(0.0, J) + 1e-12
        return brentq(bend, 0.2, 1.2, xtol=1e-5)
    same = lambda x, J: -(2 * d(x) + f) - J * (d(x) ** 2 + q(x) ** 2 + 2 * d(x) * f)
    axis = lambda x, J: -(2 * d(x) + f) - J * (d(x) ** 2 + q(x) ** 2 + d(x) * f) - 0.2 * d(x) * f
    out = {"three ports: F, <1/|g|>": [f, c], "all directions alike: by formula": 1 / (3 * c - 2 * f), "found": sets_in(same), "published": 0.62,
           "flat order, with 0.2 along the axis: by formula": (1 / 3 + 0.2 * f / 6) / (c - f / 2), "found ": sets_in(axis), "published ": 0.561}
    json.dump(out, open(os.path.join(folder, "published.json"), "w"), indent=1)
    print(out)


def walk(folder):
    """F and <1/|g|> from sums over the net's own waves, on grids of 100, 200 and 400 waves to a side, drawn to the end by the way the error falls."""
    rows = []
    for n in (100, 200, 400):
        k = np.exp(1j * (np.arange(n) + 0.5) * 2 * math.pi / n)
        s = m = 0.0
        two = (k[:, None] + k[None, :]).ravel()
        for z in k[: n // 2]:
            g = abs(1 + z + two)
            s += g.sum()
            m += (1 / np.maximum(g, 1e-9)).sum()
        rows.append([n, s / (n ** 3 / 2) / 4, m / (n ** 3 / 2)])
    out = {"grid, F, <1/|g|>": rows, "from the random steps": [net.F, net.C1]}
    json.dump(out, open(os.path.join(folder, "walk.json"), "w"), indent=1)
    print(out)


# ---------------------------------------------------------------- the block of 8 from the voxels themselves

def whole(folder, p=0.5):
    contacts, V = block(8), 8
    places = [c for c in itertools.combinations(range(V), 4)]
    number = {c: i for i, c in enumerate(places)}
    shape = (len(places),) + (4,) * V
    turn = [(click(PORTS[k]), click(-PORTS[k])) for k in range(4)]
    def act(x):
        X = x.reshape(shape)
        Y = np.zeros(shape, complex)
        for a, b, k in contacts:
            for v, w in ((a, b), (b, a)):
                fr = [i for i, c in enumerate(places) if w in c and v not in c]
                to = [number[tuple(sorted(set(places[i]) - {w} | {v}))] for i in fr]
                Z = X[fr]
                T = np.moveaxis(np.tensordot(turn[k][0], Z, (1, 1 + a)), 0, 1 + a)
                T = np.moveaxis(np.tensordot(turn[k][1], T, (1, 1 + b)), 0, 1 + b)
                Y[to] -= T + p * Z
        return Y.ravel()
    size = math.prod(shape)
    H = LinearOperator((size,) * 2, matvec=act, dtype=complex)
    rng = np.random.default_rng(3)
    e = eigsh(H, k=1, which="SA", v0=rng.normal(size=size) + 1j * rng.normal(size=size), tol=1e-7, ncv=12, return_eigenvectors=False)
    out = {"states": size, "p": p, "lowest": float(e[0]), "lowest ring pattern": json.load(open(os.path.join(folder, "rings.json")))["block of 8"]["t 1, p 0.5"]["level"]}
    json.dump(out, open(os.path.join(folder, "whole.json"), "w"), indent=1)
    print(out)


if __name__ == "__main__":
    globals()[sys.argv[1]](sys.argv[2])
