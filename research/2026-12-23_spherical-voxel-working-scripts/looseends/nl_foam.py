"""Odd rings and ports that turn a wave over: three small checks on nets that are not ours, made before the lines of this step were fixed.

Usage: nl_foam.py <command> <folder for the output>
  rings   a random foam of 300 bubbles in a box that repeats: how many walls have an odd number of corners, and whether the lines that run through such walls ever end in a bubble
  flip    two small nets with odd rings and the second line on their contacts, held by nothing: does any level change if every port turns a wave over?
  wave    one wave on a random foam whose corners are the voxels, four ports each: with the flip taken up by the line, and with the flip real, that is half a turn round every odd ring
A foam here is the division of a box into the cells nearest to random points."""
import itertools, os, sys
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from scipy.spatial import Voronoi

HERE = os.path.dirname(os.path.abspath(__file__))
S = os.environ.get("AVE_SCRIPTS", os.path.join(HERE, ".."))
sys.path[:0] = [os.path.join(S, x) for x in ("onekind", "notch")]
from ok_voxel import save  # noqa: E402

NETS = {"five voxels, each touching all others": (5, list(itertools.combinations(range(5), 2))),
        "ten voxels, no ring shorter than five": (10, [(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)])}


def lines(V, contacts, order, crossing=1):
    """As in fl_foam.py. The matrix for two plain charges whose crossings read the lines. order: for each voxel its contacts in the order in which they are counted. crossing: what a crossing counts besides."""
    C = len(contacts)
    every = (np.arange(1 << C)[None, :] >> np.arange(C)[:, None]) & 1
    at = np.array([every[[i for i, c in enumerate(contacts) if v in c]].sum(0) & 1 for v in range(V)])
    pairs = list(itertools.combinations(range(V), 2))
    number, size = {}, 0
    for c in pairs:
        fits = np.ones(1 << C, bool)
        for v in range(V):
            fits &= at[v] == (v in c)
        number[c] = np.where(fits, size + np.cumsum(fits) - 1, -1)
        size += int(fits.sum())
    rows, cols, data = [], [], []
    for i, (a, b) in enumerate(contacts):
        before = [j for v in (a, b) for j in order[v][:order[v].index(i)]]
        sign = 1 - 2 * (every[before].sum(0) & 1) if before else np.ones(1 << C)
        for c in pairs:
            if b in c and a not in c:
                to = tuple(sorted(set(c) - {b} | {a}))
                w = np.flatnonzero(number[c] >= 0)
                r = number[to][w ^ (1 << i)]
                assert (r >= 0).all()
                rows.append(r)
                cols.append(number[c][w])
                data.append(-sign[w].astype(float))
    H = sp.csr_matrix((np.concatenate(data), (np.concatenate(rows), np.concatenate(cols))), shape=(size, size))
    return crossing * H + np.conj(crossing) * H.T


def cells(n, rng):
    p = rng.random((n, 3))
    return Voronoi(np.concatenate([p] + [p + s for s in itertools.product((0, -1, 1), repeat=3) if any(s)]))


def run_rings(folder):
    n = 300
    V = cells(n, np.random.default_rng(1))
    walls = {}
    for pair, corners in zip(V.ridge_points, V.ridge_vertices):
        for x in pair:
            if x < n:
                assert -1 not in corners
                walls.setdefault(int(x), []).append(len(corners))
    odd = [sum(k % 2 for k in w) for w in walls.values()]
    every = [k for w in walls.values() for k in w]
    save(folder, "rings", {"bubbles": len(walls), "walls to a bubble": len(every) / n, "share of walls with an odd number of corners": float(np.mean([k % 2 for k in every])), "odd walls on a bubble, fewest and most": [min(odd), max(odd)],
                           "bubbles with an odd number of odd walls, where such a line would end": sum(o % 2 for o in odd)})


def run_flip(folder):
    rng, out = np.random.default_rng(3), {}
    for name in ("five voxels, each touching all others", "ten voxels, no ring shorter than five"):
        V, contacts = NETS[name]
        order = {v: rng.permutation([i for i, c in enumerate(contacts) if v in c]).tolist() for v in range(V)}
        same, flipped = (np.linalg.eigvalsh(lines(V, contacts, order, s).toarray()) for s in (1, -1))
        bare = []
        for s in (1, -1):
            h = np.zeros((V, V))
            for a, b in contacts:
                h[a, b] = h[b, a] = -s
            e = np.sort(np.linalg.eigvalsh(h))
            bare.append(float(e[0] + e[1]))
        out[name] = {"levels": len(same), "largest change of any level with the second line": float(abs(same - flipped).max()), "without it: lowest level of two ends that exclude, no flip and flip": bare}
    save(folder, "flip", out)


def run_wave(folder):
    out = {}
    for n in (150, 400):
        V = cells(n, np.random.default_rng(2))
        name = {i: tuple(np.round((x % 1.0) * 1e7).astype(np.int64) % 10 ** 7) for i, x in enumerate(V.vertices)}       # a corner and its repeats are one voxel
        number, contacts = {}, set()
        for (a, b), corners in zip(V.ridge_points, V.ridge_vertices):
            if min(a, b) < n and -1 not in corners:
                for u, v in zip(corners, corners[1:] + corners[:1]):
                    x, y = (number.setdefault(name[w], len(number)) for w in (u, v))
                    if x != y:
                        contacts.add((min(x, y), max(x, y)))
        c = np.array(sorted(contacts))
        A = sp.csr_matrix((np.ones(len(c)), (c[:, 0], c[:, 1])), shape=(len(number),) * 2)
        A = A + A.T
        part = {"voxels": A.shape[0], "share with four ports": float((np.asarray(A.sum(1)).ravel() == 4).mean())}
        for sign, how in ((-1, "no flip, or the line takes it up"), (1, "every port flips and the line is held")):
            e, x = eigsh(sign * A, k=6, which="SA", tol=1e-10, v0=np.random.default_rng(4).normal(size=A.shape[0]))
            o = np.argsort(e)
            part[how] = {"lowest levels, hops": e[o][:4].tolist(), "voxels that each wave fills": (1 / (abs(x[:, o]) ** 4).sum(0))[:4].tolist()}
        out["%d bubbles" % n] = part
    save(folder, "wave", out)


if __name__ == "__main__":
    command, *rest = sys.argv[1:]
    globals()["run_" + command](*rest)
