"""Does the row keep one light half at its end while light's line jitters? Line Q934.

One side of the trial's row, N places deep, on a closed net of 2 L^3 voxels (../ohms/oh_load.py, `parts` with no gap). Every port has one angle for all
depths, which is the reading with open lanes. The angles are drawn by chance from light's own zero-point jitter on a plain four-port net of strength a, each
wave of light with its share, none with wave number nought. The field stands still while the levels are worked.
  light levels      levels nearer to nought than `below`, half of the least level of the heavy waves without a field; and how much of each sits in the
                    three outer places.
  the loss          P holds the four waves at rest of the still net: the outer half and the inner one, each with two spins. M = (P* H^-1 P)^-1 is what
                    is left between them when all other waves are worked in. The loss over the side is -ln of the larger joint between the two halves in M.

ol_draws.py L N A COUNT [S R TIED [STORE]]     The last ones, added after: another row of ../ohms/oh_load.py, `scaled`, in place of the trial's, and
another store than 4, to make up for what the jitter takes from the crossings. Writes out/draws_L_N_A.json, with S and STORE behind it if given."""
import json, math, os, sys, time
from multiprocessing import Pool

import numpy as np
from scipy.linalg import lu_factor, lu_solve
from scipy.sparse.linalg import LinearOperator, eigsh

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "ohms")]
from oh_load import B, VOLUME, parts, scaled                 # noqa: E402
from ol_lanes import R, ring                                 # noqa: E402

TO = [(0, 0, 0), (-1, 0, 0), (0, -1, 0), (0, 0, -1)]         # the cell of the voxel behind each port
UNIT = 4 * math.pi * 2.309349757076708 * (4 / 3) / VOLUME    # one over the strength of a plain net with store and stiffness one, ol_lanes.plain


def angles(L, a, rng):
    """Four angles in each cell, from the zero-point jitter of a plain net of strength a."""
    g = np.stack(np.meshgrid(*[np.arange(L) / L] * 3, indexing="ij"), -1) @ B
    C = ring(g)
    w, V = np.linalg.eigh(C.conj().swapaxes(-1, -2) @ C)
    f = np.where(w > 1e-9, np.sqrt(UNIT * a / 2) * np.maximum(w, 1e-30) ** -.25, 0.)
    root = (V * f[..., None, :]) @ V.conj().swapaxes(-1, -2)
    x = np.fft.fftn(rng.normal(size=(L, L, L, 4)), axes=(0, 1, 2))
    # the wave numbers of numpy's transform run as exp(+i q x) in its inverse, as in ring()
    A = np.fft.ifftn(np.einsum("xyzij,xyzj->xyzi", root, x), axes=(0, 1, 2))
    assert np.max(abs(A.imag)) < 1e-10
    return A.real


ROW = {}
if __name__ == "__main__" and len(sys.argv) > 5:
    ROW = {k: x for k, x in scaled(float(sys.argv[5]), float(sys.argv[6]), "wound", float(sys.argv[7])).items() if k != "j"}
    ROW |= {"store": float(sys.argv[8])} if len(sys.argv) > 8 else {}


def net(L, N, A):
    T, n = parts(N, gap=False, **ROW), 8 * N
    H = np.zeros((L ** 3 * n,) * 2, complex)
    for c in np.ndindex(L, L, L):
        a = n * np.ravel_multi_index(c, (L,) * 3)
        H[a:a + n, a:a + n] += T[0]
        for i in range(4):
            b = n * np.ravel_multi_index(tuple((np.array(c) + TO[i]) % L), (L,) * 3)
            M = np.exp(1j * A[c][i]) * T[1 + i]
            H[a:a + n, b:b + n] += M
            H[b:b + n, a:a + n] += M.conj().T
    return H


def rest(L, N):
    """The four waves at rest of the still net, sorted by the end at which they sit, and the least level of the heavy ones."""
    h = np.tensordot(np.ones(9), parts(N, gap=False, **ROW), 1)
    e, V = np.linalg.eigh(h)
    four = V[:, np.argsort(abs(e))[:4]]
    place = np.repeat(np.arange(N), 8)
    p, U = np.linalg.eigh(four.conj().T @ (place[:, None] * four))
    return np.tile(four @ U, (L ** 3, 1)) / L ** 1.5, float(np.sort(abs(e))[4]), p


def one(job):
    L, N, a, seed = job
    A = angles(L, a, np.random.default_rng([934, seed]))
    H = net(L, N, A)
    P, _, _ = rest(L, N)
    if len(H) > 2000:                                        # only the twelve levels nearest nought, by what is left when H is turned over
        lu = lu_factor(H, overwrite_a=True)
        back = lambda x: lu_solve(lu, x)
        w, V = eigsh(LinearOperator((len(P),) * 2, back, dtype=complex), 12, which="LM", ncv=40, tol=1e-10, v0=np.random.default_rng(1).normal(size=len(P)) + 0j)
        e = 1 / w
    else:
        back = lambda x: np.linalg.solve(H, x)
        e, V = np.linalg.eigh(H)
    M = np.linalg.inv(P.conj().T @ back(P))
    o = np.argsort(abs(e))[:12]
    outer = np.sum(abs(V[:, o].reshape(L ** 3, N, 8, -1)[:, :N // 2]) ** 2, axis=(0, 1, 2))
    x = np.arange(L)
    flux = [A[c][0] - A[tuple((np.array(c) + np.array(TO[0]) - TO[1]) % L)][1] + A[tuple((np.array(c) + np.array(TO[0]) - TO[1]) % L)][2]
            - A[tuple((np.array(c) + np.array(TO[2]) - TO[1]) % L)][0] + A[tuple((np.array(c) + np.array(TO[2]) - TO[1]) % L)][1] - A[c][2] for c in np.ndindex(L, L, L)]
    return {"levels nearest nought": e[o].tolist(), "their share in the outer half": outer.tolist(), "joint between the halves": np.linalg.svd(M[:2, 2:], compute_uv=False).tolist(),
            "own part of the outer half": np.linalg.eigvalsh((M[:2, :2] + M[:2, :2].conj().T) / 2).tolist(), "angle on a port, squared": float(np.mean(A ** 2)), "angle through a ring, squared": float(np.mean(np.square(flux)))}


if __name__ == "__main__":
    L, N, a, count, start = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), time.time()
    still = one((L, N, 0., 0))
    _, heavy, p = rest(L, N)
    with Pool(min(4, count)) as pool:
        rows = pool.map(one, [(L, N, a, s) for s in range(1, count + 1)], chunksize=1)
    m0, below = max(still["joint between the halves"]), heavy / 2
    loss = [-math.log(max(r["joint between the halves"])) for r in rows]
    out = {"voxels": 2 * L ** 3, "places": N, "strength": a, "least level of the heavy waves at rest": heavy, "place of the four waves at rest": p.tolist(),
           "still net": still, "loss, still": -math.log(m0), "loss in the draws": loss, "change of the loss, least and most": [min(loss) + math.log(m0), max(loss) + math.log(m0)],
           "light levels": [sum(abs(e) < below for e in r["levels nearest nought"]) for r in rows],
           "of them in the outer half": [sum(abs(e) < below and s > .5 for e, s in zip(r["levels nearest nought"], r["their share in the outer half"])) for r in rows],
           "share of the outer two in the outer half, least": min([s for r in rows for e, s in zip(r["levels nearest nought"], r["their share in the outer half"]) if abs(e) < below and s > .5], default=None),
           "fifth level, least": min(abs(r["levels nearest nought"][4]) for r in rows), "fourth level, most": max(abs(r["levels nearest nought"][3]) for r in rows),
           "angle on a port, squared, mean": float(np.mean([r["angle on a port, squared"] for r in rows])), "angle through a ring, squared, mean": float(np.mean([r["angle through a ring, squared"] for r in rows])),
           "rows": rows, "seconds": round(time.time() - start, 1)}
    print(json.dumps({k: v for k, v in out.items() if k not in ("rows", "still net")}))
    json.dump(out, open(os.path.join(HERE, "out", "draws_" + "_".join(sys.argv[1:4] + sys.argv[5:6] + sys.argv[8:9]) + ".json"), "w"), indent=1)
