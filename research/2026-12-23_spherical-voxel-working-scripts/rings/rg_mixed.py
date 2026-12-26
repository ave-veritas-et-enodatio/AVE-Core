"""Is there another make of contact that frees a row? (Added after Q2117)

Usage: rg_mixed.py
A contact between two whole units can have a second part, the square of the first: J (x + b x^2) with x = S.T.S'. A long row against the closed
rings of three to six voxels of Kelvin's foam, each with its own twist, for shares b from 0 to 1. Long row: what two more voxels add to an open
row of eight (at b = 0 too low by 0.016 J, see rg_leash.py; at b = 1/3 exact). Energies in J a voxel.
Last, at b = 1/3: small pieces in which rows cross, against 2/3 of J for each lit wall.
"""
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl

from rg_common import UNIT, save, turned
from rg_leash import rings


def contact(T, b):
    x = sum(T[i, j] * np.kron(UNIT[i], UNIT[j]) for i in range(3) for j in range(3))
    return x + b * x @ x


def piece(N, walls, b=1 / 3):
    """Lowest energy of N units with the given walls lit, nothing turned."""
    H = np.zeros((3 ** N,) * 2, complex)
    one = np.eye(3 ** N).reshape([3] * N + [-1])
    for at in walls:
        x = np.moveaxis(one, at, (0, 1))
        x = (contact(np.eye(3), b) @ x.reshape(9, -1)).reshape(x.shape)
        H += np.moveaxis(x, (0, 1), at).reshape(H.shape)
    return float(np.linalg.eigvalsh(H)[0])


PIECES = {
    "open row of five": (5, [(0, 1), (1, 2), (2, 3), (3, 4)]),
    "ring of four": (4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
    "star of three": (4, [(0, 1), (0, 2), (0, 3)]),
    "star of four": (5, [(0, 1), (0, 2), (0, 3), (0, 4)]),
    "ring of three with a tail": (4, [(0, 1), (1, 2), (2, 0), (0, 3)]),
    "ring of four with a diagonal": (4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]),
    "two rings of three through one voxel": (5, [(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 0)]),
    "four that all touch": (4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
}


def ring(ways, b):
    N = len(ways)
    H = np.zeros((3 ** N,) * 2, complex)
    one = np.eye(3 ** N).reshape([3] * N + [-1])
    for k, w in enumerate(ways):
        at = (k, (k + 1) % N)
        x = np.moveaxis(one, at, (0, 1))
        x = (contact(turned(w), b) @ x.reshape(9, -1)).reshape(x.shape)
        H += np.moveaxis(x, (0, 1), at).reshape(H.shape)
    return float(np.linalg.eigvalsh(H)[0]) / N


def open_row(N, b):
    H = sum(sp.kron(sp.kron(sp.identity(3 ** i), contact(np.eye(3), b).real), sp.identity(3 ** (N - 2 - i)), "csr") for i in range(N - 1))
    return float(spl.eigsh(H, k=1, which="SA", v0=np.random.default_rng(1).normal(size=3 ** N))[0][0])


def main():
    kinds = {(k, a): w for N in (3, 4, 5) for (k, a), w in rings(N).items()}
    kinds.update({q: w for q, w in rings(6).items() if q[0] in ("hhhhhh", "ssssss")})
    out = []
    for b in (0., .1, .2, .3, 1 / 3, .37, .4, .5, .7, 1.):
        row = (open_row(10, b) - open_row(8, b)) / 2
        e = {q: ring(w, b) for q, w in kinds.items()}
        low, high = min(e, key=e.get), max(e, key=e.get)
        out.append(dict(share=b, long_row=row, cheapest_ring=low, cheapest=e[low], dearest=e[high], row_less_ring=row - e[low]))
        print("share of the square %.3f: long row %.5f, %d kinds of rings from %.5f (walls %s, twist %.0f) to %.5f; the row is dearer than the cheapest ring by %.5f" % (b, row, len(e), e[low], *low, e[high], row - e[low]), flush=True)
    crossed = {}
    for name, (N, walls) in PIECES.items():
        crossed[name] = piece(N, walls) + 2 / 3 * len(walls)
        print("a third, %s: %d lit walls, %.5f above 2/3 of J for each" % (name, len(walls), crossed[name]))
    save("mixed.json", dict(shares=out, crossed=crossed))


if __name__ == "__main__":
    main()
