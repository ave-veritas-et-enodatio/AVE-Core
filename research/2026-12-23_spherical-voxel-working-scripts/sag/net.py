"""The four-port net (diamond): voxels, contacts and rings, in real space and by wave number.

Units: spacing d = 1 between touching voxels, light's speed c = 1, hbar = 1. Energies are then in
hbar c / d. One contact stores (U/2) n^2 with n the whole number of lines on it, one ring stores
(K/2) phi^2 with phi the sum of the six contact angles round it. U K = 3/16 makes long light run at c.

Contact i of cell R runs from voxel A at R to voxel B at R + DELTA[i].
Ring (i, j, k) of cell R visits A(R), B(R+di), A(R+di-dj), B(R+di-dj+dk), A(R+dk-dj), B(R+dk).
"""

import itertools

import numpy as np

DELTA = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3.0)
# primitive cell vectors of the face-centred net, as differences of contact vectors
CELL = np.array([DELTA[1] - DELTA[0], DELTA[2] - DELTA[0], DELTA[3] - DELTA[0]])
RECIP = 2 * np.pi * np.linalg.inv(CELL).T
ROOM = 8 / (3 * np.sqrt(3.0))  # room of one voxel, in d^3
UK = 3.0 / 16.0
U = K = np.sqrt(UK)
TRIPLES = [t for t in itertools.combinations(range(4), 3)]


def int_offset(v):
    """Cell offset (three whole numbers) of a lattice vector v."""
    n = np.linalg.solve(CELL.T, v)
    m = np.rint(n).astype(int)
    assert np.allclose(n, m, atol=1e-9)
    return m


def ring_table():
    """For each of the four rings of a cell: its six contacts (contact, cell offset, sign) and its six voxels."""
    out = []
    for i, j, k in TRIPLES:
        r0 = np.zeros(3)
        r1 = DELTA[i] - DELTA[j]
        r2 = DELTA[k] - DELTA[j]
        contacts = [(i, r0, 1), (j, r1, -1), (k, r1, 1), (i, r2, -1), (j, r2, 1), (k, r0, -1)]
        voxels = [r0, r0 + DELTA[i], r1, r1 + DELTA[k], r2, r2 + DELTA[j]]
        out.append((contacts, voxels))
    return out


RINGS = ring_table()


def k_grid(L, shift=(0.0, 0.0, 0.0)):
    """Wave numbers of an L x L x L block of cells, as an (L^3, 3) array in FFT order."""
    n = np.arange(L)
    g = np.stack(np.meshgrid(n, n, n, indexing="ij"), axis=-1).reshape(-1, 3)
    return ((g + np.asarray(shift)) / L) @ RECIP


def curl(k):
    """Matrix C(k), ring by contact, with e^{i k.R} for cell R. Shape (..., 4, 4)."""
    k = np.asarray(k)
    c = np.zeros(k.shape[:-1] + (4, 4), complex)
    for r, (contacts, _) in enumerate(RINGS):
        for cont, off, sign in contacts:
            c[..., r, cont] += sign * np.exp(1j * (k @ off))
    return c


def light(k):
    """Light's two waves at each k: beats w (..., 2), contact shapes a (..., 4, 2), ring shapes C a (..., 4, 2)."""
    c = curl(k)
    m = np.conj(np.swapaxes(c, -1, -2)) @ c
    val, vec = np.linalg.eigh(m)
    val = np.clip(val[..., 2:], 0.0, None)
    a = vec[..., :, 2:]
    return np.sqrt(UK * val), a, c @ a


def shells(nmax):
    """Voxels within nmax steps of a voxel A at the origin: dict (sublattice, cell offset) -> steps, breadth first."""
    start = (0, (0, 0, 0))
    seen = {start: 0}
    front = [start]
    off = [tuple(int_offset(DELTA[i] - DELTA[0])) for i in range(4)]
    for n in range(1, nmax + 1):
        new = []
        for s, c in front:
            for o in off:
                q = (1, (c[0] + o[0], c[1] + o[1], c[2] + o[2])) if s == 0 else (0, (c[0] - o[0], c[1] - o[1], c[2] - o[2]))
                if q not in seen:
                    seen[q] = n
                    new.append(q)
        front = new
    return seen


def place(s, c):
    """Position of voxel (sublattice, cell offset). Voxel B of cell c sits at c + DELTA[0]."""
    return np.asarray(c) @ CELL + (DELTA[0] if s else 0.0)


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    for q in (0.3, 0.1, 0.03):
        v = rng.normal(size=(5, 3))
        v *= q / np.linalg.norm(v, axis=1)[:, None]
        w, _, _ = light(v)
        print("long light, w/k at k =", q, np.round(w / q, 6).tolist())
    k = k_grid(16, (0.5, 0.5, 0.5))
    w, _, _ = light(k)
    print("largest split of the two waves", np.abs(w[:, 0] - w[:, 1]).max(), " fastest beat", w.max(), " mean beat", w.mean())
    print("zero-point energy per voxel", 0.5 * w.sum() / (2 * len(k)))
    sh = shells(12)
    print("voxels at n steps", np.bincount(list(sh.values())).tolist())
    print("(5 n^2)//2 + 2    ", [1] + [5 * n * n // 2 + 2 for n in range(1, 13)])
