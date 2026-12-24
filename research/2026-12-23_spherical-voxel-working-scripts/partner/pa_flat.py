"""Added after the lines were fixed. Flat walls between two media that are one medium slipped by one step of its grain: what is the lowest level of the two waves on a wall, by where the wall lies between two planes of places? This is why the sizes in pa_net.py differ from the smooth surface.
Usage: pa_flat.py <strength> <100|110|111>          Writes flat_<strength>_<direction>.json here. Levels in v/a."""
import json, math, os, sys
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh

HERE = os.path.dirname(os.path.abspath(__file__)); ONE = np.eye(3, dtype=int)


def wall(n, g, L, x0):
    """Two walls half a box apart, square to n. The side of a place depends on n.x alone."""
    size = [L if n[i] else 4 for i in range(3)]; x = np.stack(np.meshgrid(*[np.arange(m) for m in size], indexing="ij"), -1).reshape(-1, 3); N = len(x); at = lambda y: ((y[:, 0] % size[0]) * size[1] + y[:, 1] % size[1]) * size[2] + y[:, 2] % size[2]
    H = sp.csr_matrix((N, N), dtype=complex)
    for i, s in enumerate((np.ones(N), (-1.) ** x[:, 0], (-1.) ** (x[:, 0] + x[:, 1]))): h = sp.csr_matrix((s, (np.arange(N), at(x + ONE[i]))), (N, N)); H = H + (h - h.T) / 2j
    u = (x @ np.array(n) - x0) % L; d = np.where(u < L / 2, np.minimum(u, L / 2 - u), -np.minimum(u - L / 2, L - u)) / math.sqrt(sum(n)); H = H + sp.diags(g * (-1.) ** x.sum(1) * np.clip(2 * d, -1, 1))
    U = sp.diags(1j ** (x.sum(1) % 4)); K = (U.conj().T @ H @ U).tocsr(); assert abs(K.imag).max() < 1e-12; return K.real.tocsc()


if __name__ == "__main__":
    g, n = float(sys.argv[1]), sys.argv[2]; way = tuple(int(c) for c in n); L = 40 if n != "111" else 20 if g > .75 else 24; out = {"strength": g, "wall square to": n, "box, steps": L, "lowest level by the wall's place, steps": {}}
    for x0 in (0., .25, .5, .75): e = eigsh(wall(way, g, L, x0), 12, sigma=1.234e-3, which="LM", ncv=60, return_eigenvectors=False); out["lowest level by the wall's place, steps"][str(x0)] = float(np.sort(abs(e))[0])
    json.dump(out, open(os.path.join(HERE, "flat_%s_%s.json" % (sys.argv[1], n)), "w"), indent=1); print(json.dumps(out))
