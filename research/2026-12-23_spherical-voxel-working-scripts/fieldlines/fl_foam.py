"""Does it matter how many ports a voxel has, or how long the rings are? The rule for lines on nets that are not ours: rings of five as in a foam, rings of three, and three to five ports.
Two charges with room for one on a voxel, lines counted odd or even, against charges that exclude, over all patterns that lines leave for the rings. By hand: a charge that goes round a ring of
n contacts brings back the lines with a factor whose square is (-1)^n, since neighboring crossings of the ring count opposite in the two orders and all others do not. So an even ring counts
plus or minus, and an odd ring a quarter of a turn, one way or the other. If every crossing counts a quarter of a turn itself, one way there and the other way back, an odd ring counts plus or
minus as well. Added after the fixed lines.
Usage: fl_foam.py <folder for the output>"""
import itertools, json, os, sys
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh

NETS = {"five voxels, each touching all others": (5, list(itertools.combinations(range(5), 2))),
        "ten voxels, no ring shorter than five": (10, [(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]),
        "six voxels, each touching all others": (6, list(itertools.combinations(range(6), 2)))}


def shortest_ring(V, contacts):
    best = 99
    for i, (a, b) in enumerate(contacts):
        far, edge = {a: 0}, [a]
        while edge and b not in far:
            edge = [w for v in edge for j, c in enumerate(contacts) if j != i and v in c for w in c if w not in far and not far.update({w: far[v] + 1})]
        best = min(best, far.get(b, 99) + 1)
    return best


def lines(V, contacts, order, crossing=1):
    """The matrix for two plain charges whose crossings read the lines. order: for each voxel its contacts in the order in which they are counted. crossing: what a crossing counts besides."""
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


def excluding(V, contacts, quarter):
    """All levels of two charges that exclude each other. Each contact counts a quarter of a turn one way, or half a turn more (quarter), or plus and minus; a tree of contacts is the same always."""
    seen, tree = {0}, []
    while len(seen) < V:
        i = next(i for i, c in enumerate(contacts) if len(seen & set(c)) == 1)
        seen |= set(contacts[i])
        tree.append(i)
    rest = [i for i in range(len(contacts)) if i not in tree]
    out = []
    for signs in itertools.product((1, -1), repeat=len(rest)):
        h = np.zeros((V, V), complex)
        for i, (a, b) in enumerate(contacts):
            h[a, b] = -(signs[rest.index(i)] if i in rest else 1) * (1j if quarter else 1)
            h[b, a] = h[a, b].conjugate()
        e = np.linalg.eigvalsh(h)
        out += [e[i] + e[j] for i, j in itertools.combinations(range(V), 2)]
    return np.sort(out)


out, rng = {}, np.random.default_rng(11)
for name, (V, contacts) in NETS.items():
    order = {v: rng.permutation([i for i, c in enumerate(contacts) if v in c]).tolist() for v in range(V)}      # another order of the ports on every voxel, drawn at random
    d = {"ports": len(order[0]), "shortest ring": shortest_ring(V, contacts), "contacts": len(contacts)}
    other = {words: excluding(V, contacts, quarter) for quarter, words in ((True, "if every odd ring holds a quarter of a turn"), (False, "if every ring counts plus or minus"))}
    for crossing, how in ((1, "plain crossings"), (1j, "crossings that count a quarter of a turn")):
        H = lines(V, contacts, order, crossing)
        d["levels"] = H.shape[0]
        if H.shape[0] < 4000:
            e = np.linalg.eigvalsh(H.toarray())
            d[how] = {"largest difference of any level, " + words: float(abs(e - x).max()) for words, x in other.items()}
        else:
            e = [eigsh(H, k=1, which=w, v0=rng.normal(size=H.shape[0]))[0][0] for w in ("SA", "LA")]
            d[how] = {"largest difference of the lowest and the highest level, " + words: float(max(abs(e[0] - x[0]), abs(e[1] - x[-1]))) for words, x in other.items()}
        assert all(len(x) == H.shape[0] for x in other.values())
    out[name] = d
    print(name, d, flush=True)
json.dump(out, open(os.path.join(sys.argv[1], "foam.json"), "w", encoding="utf-8"), indent=1)
