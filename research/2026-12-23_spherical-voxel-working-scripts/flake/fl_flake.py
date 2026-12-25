"""A small ordered flake among surroundings without order: what do its corners hold?
The layer, its places and its hops are those of ../thirds/th_corner.py. Here every hop may have a size and a phase of its own. A corner's charge is taken as a difference: the filled levels with the flake, less those of the same surroundings where the flake's units have not passed. Then only what the flake brings is counted.
Levels are in units of the level that puts a unit on one side or the other. Static sums and levels of fixed matrices; nothing is stepped in time.
Usage: fl_flake.py known            the flake in ordered surroundings, against the finished step
       fl_flake.py <outside | everywhere> <steps to a side> <draws>
Each writes <arguments>.json here."""
import json, math, multiprocessing, os, sys
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from scipy.special import ellipj, ellipk

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "thirds"))
import th_corner as th

SIZE, ROUGH, SPREAD, HOLES = .3, .15, .3, .3                                                       # hops in order up to, hops out of order up to, levels up and down by, share of the outside voxels left out


def matrices(where, n, seed, margin=5):
    """The matrix with the flake and the one without it, both with the same draws; the fixed charges; the places; the corners. Where: "ordered" takes the hops of the finished step for every place; "outside" draws every hop with an end outside the flake by itself, spreads the levels there and leaves out some of the voxels; "everywhere" draws every hop by itself and leaves the net whole."""
    r = np.random.default_rng([seed, n, len(where)]); h, _ = th.pick(seed, SIZE); pieces, corners = th.shapes(n)["triangle"]; A = B = n + 1 + 2 * margin; N = A * B
    I, J = (a.ravel() for a in np.meshgrid(np.arange(A) - margin, np.arange(B) - margin, indexing="ij")); at = lambda i, j: (i + margin) * B + (j + margin) % B
    own = np.concatenate([th.inside(pieces, I, J, 0)] * 2 + [th.inside(pieces, I + f, J + f, 1 / 3) for f in (1 / 3, 2 / 3)]); free = {"ordered": 0 * own, "outside": ~own, "everywhere": own | True}[where].astype(bool)
    voxel = np.arange(4 * N) >= 2 * N; gone = free & voxel & (r.random(4 * N) < HOLES) if where == "outside" else np.zeros(4 * N, bool); depth = np.where(free, 1 + SPREAD * (2 * r.random(4 * N) - 1), 1.); fixed = np.where(voxel & ~gone, 1., 0.)
    row, col, val = [], [], []; a = np.arange(N)
    for q, p, (i, j), t in th.hops(h):
        keep = (I + i >= -margin) & (I + i < A - margin); b = at(I + i, J + j); to, fro = (q * N + b)[keep], (p * N + a)[keep]; own_draw = ROUGH * np.sqrt(r.random(N)) * np.exp(2j * math.pi * r.random(N))
        t = np.where(free[to] | free[fro], own_draw[keep], t); t = np.where(gone[to] | gone[fro], 0, t); row += [to, fro]; col += [fro, to]; val += [t, t.conj()]
    hop = sp.csr_matrix((np.concatenate(val), (np.concatenate(row), np.concatenate(col))), (4 * N, 4 * N)); assert abs(hop - hop.conj().T).max() < 1e-12; middle = 0. if where == "everywhere" else th.own_gap(h)[1]; out = []
    for passed in (own, 0 * own):                                                                 # a level of -1 is full: gaps where the units have passed, voxels elsewhere
        level = np.where(voxel, -1., 1.) * np.where(passed, -1., 1.) * depth; out.append(hop + sp.diags(np.where(gone, 1.5, level) - middle, format="csr").astype(complex))
    place = np.concatenate([np.c_[I + f, J + f] for f in (0, 0, 1 / 3, 2 / 3)]) @ th.BASIS
    return out, fixed, place, np.array([k[:2] for k in corners], float) @ th.BASIS, [k[2] for k in corners], (A, B)


def near_nought(H, k=12):
    """The least step from a full to an empty level (at least so much, where the k levels nearest to nought all lie on one side), and how far nought is from the nearest level."""
    low = eigsh(H.tocsc(), k, sigma=1e-4, return_eigenvectors=False, tol=1e-6); a, b = -low[low < 0], low[low > 0]; far = float(abs(low).max()); return float((a.min() if len(a) else far) + (b.min() if len(b) else far)), float(abs(low).min())


def sea(H, box, points=10):
    """How full each place is when every level below nought is, for a box whose rows need not be alike. As in the finished step: half of one minus the sign of the matrix, drawn as a sum of a few inverses, each worked row by row. Also the least step from a full to an empty level."""
    gap, edge = near_nought(H)
    if gap < .1: return None, gap
    top = 1.05 * float(abs(eigsh(H, 1, which="LM", return_eigenvectors=False, tol=1e-3)).max()); low = .95 * edge; m = 1 - (low / top) ** 2; K = ellipk(m); sn, cn, dn, _ = ellipj((np.arange(points) + .5) * K / points, m); ys = low * sn / cn; shares = 2 * K * low / (math.pi * points) * dn / cn ** 2
    A, B = box; N = A * B; at = [np.concatenate([k * N + i * B + np.arange(B) for k in range(4)]) for i in range(A)]; own = [H[r][:, r].toarray() for r in at]; up = [H[at[i + 1]][:, at[i]] for i in range(A - 1)]; down = [u.conj().T.tocsr() for u in up]; sign = np.zeros(4 * N)
    for y, w in zip(ys, shares):
        z = 1j * y * np.eye(4 * B); left = [np.linalg.inv(own[0] - z)]
        for i in range(1, A): left.append(np.linalg.inv(own[i] - z - up[i - 1] @ (down[i - 1].T @ left[-1].T).T))
        G = left[-1]; sign[at[-1]] += w * np.diagonal(G).real
        for i in range(A - 2, -1, -1): G = left[i] + left[i] @ (down[i] @ (up[i].T @ G.T).T) @ left[i]; sign[at[i]] += w * np.diagonal(G).real
    return .5 * (1 - sign), gap


def one(job):
    """The three corners of one flake in one draw. Draws where the flake or its surroundings have no gap are passed over and counted."""
    where, n, seed = job; tries = 0
    while True:
        (H1, H0), fixed, place, c, turn, box = matrices(where, n, 1000 * seed + tries); a, ga = sea(H1, box); b, gb = (None, 0) if a is None else sea(H0, box)
        if a is not None and b is not None: break
        tries += 1
    w = th.weights(place, c, turn, n, n / 15); total = w.sum(1); w = np.where(total[:, None] > 1e-3, w / np.maximum(total, 1e-3)[:, None], 0); d = b - a; Q = d @ w
    r = {"draw": seed, "steps to a side": n, "charges": Q.tolist(), "their sum": float(Q.sum()), "all that changed": float(d.sum()), "least step with the flake and without": [ga, gb], "off a third": [float(q - 1 / 3 - round(q - 1 / 3)) for q in Q], "draws passed over": tries}; print(where, n, seed, np.round(Q, 4), round(ga, 3), round(gb, 3), tries, flush=True); return r


def known():
    """Ordered surroundings: the corners have to hold a third, and the same as in the finished step."""
    old = {x["draw"]: x["charges"] for x in json.load(open(os.path.join(HERE, "..", "thirds", "media_30.json")))["each"] if x["shape"] == "triangle" and x["kind"] == th.KINDS[0]}; out = []
    for seed in range(1, 4):
        (H1, H0), fixed, place, c, turn, box = matrices("ordered", 12, seed); a, _ = sea(H1, box); b, _ = sea(H0, box); Q = (b - a) @ th.weights(place, c, turn, 12, .8); full = np.linalg.eigh(H1.toarray()); u = full[1][:, full[0] < 0]; Q2 = (fixed - a) @ np.ones(len(a)); out.append({"draw": seed, "charges": Q.tolist(), "finished step": old.get(seed), "row by row against all levels at once": float(abs(a - (abs(u) ** 2).sum(1)).max()), "whole box": float(Q2)}); print(out[-1], flush=True)
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "known": r = known()
    else:
        with multiprocessing.Pool(4) as p: r = {"where": a[0], "steps to a side": int(a[1]), "hops in order up to": SIZE, "hops out of order up to": ROUGH, "levels up and down by": SPREAD, "outside voxels left out": HOLES if a[0] == "outside" else 0, "each": p.map(one, [(a[0], int(a[1]), s) for s in range(1, int(a[2]) + 1)], 1)}
    json.dump(r, open(os.path.join(HERE, "_".join(a) + ".json"), "w"), indent=1)
