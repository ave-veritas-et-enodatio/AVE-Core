"""In a balanced mix, does a grip tell the electron's own half from the leftover one? Line Q959.

Kelvin's order with unlike neighbors through all six-sided walls (K1 of ../loop/walls.py), 0.5, 1 and 3 depths a voxel. The two new halves at rest
are told apart by J = (sign of the true right half turned) times (one voxel over, along the cube's diagonal by half), which leaves the levels as they are.
A pairing grip that reads single voxels, D psi psi, against one that reads (1 - J) / 2 psi, that is a voxel and the next one over. The pair is the one
that joins a wave to its partner run backward. Writes out/mix.json."""
import json, os, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "loop"), os.path.join(HERE, "..", "purity")]
from halves import split                                     # noqa: E402
from walls import Sponge                                     # noqa: E402

out = {}
for depth in (.5, 1., 3.):
    S = Sponge("K1", 16)                                     # an even number of places, so that one voxel over is a whole number of them
    rest = S.balanced(depth)
    r = split(S.V0)
    N = round(np.prod(S.V0.shape[2:]) ** (1 / 3))
    n = N // 2

    def over(w):
        """J on waves given as (which, part, places)."""
        u = w.reshape(-1, 4, N, N, N)
        u = np.roll(u, (n, n, n), axis=(2, 3, 4)).copy()
        u[:, 2:] *= -1                                       # parts 2 and 3 are the true left half
        return u.reshape(w.shape)

    place = lambda w: np.fft.ifftn(w.reshape(-1, 4, N, N, N), axes=(2, 3, 4), norm="ortho").reshape(w.shape)      # they come by wave number
    R, L = place(r["waveR"]), place(r["waveL"])
    dot = lambda a, b: np.einsum("iag,jag->ij", a.conj(), b)
    jR, jL = np.linalg.eigvals(dot(R, over(R))), np.linalg.eigvals(dot(L, over(L)))
    exact = max(np.abs(np.abs(jR) - 1).max(), np.abs(np.abs(jL) - 1).max())
    keep = -np.sign(jR.real.mean())                          # the grip that is to spare the R half
    turn = np.kron(np.eye(2), np.array([[0, 1], [-1, 0]]))   # spin turned over: a wave with its partner run backward
    grip = lambda a, b: np.einsum("iag,ab,jbg->ij", a, turn, b)
    size = lambda m: float(np.linalg.svd(m, compute_uv=False).max())
    half = lambda w: (w + keep * over(w)) / 2
    out[depth] = {"places a side": N, "level at rest": float(rest), "J on the one half": jR.real.tolist(), "J on the other": jL.real.tolist(), "off from one": float(exact),
                  "grip on single voxels": {"R": size(grip(R, R)), "L": size(grip(L, L)), "between": size(grip(R, L))},
                  "grip on a voxel and the next": {"R": size(grip(half(R), half(R))), "L": size(grip(half(L), half(L)))}}
    print(depth, out[depth], flush=True)
json.dump(out, open(os.path.join(HERE, "out", "mix.json"), "w"), indent=1)
