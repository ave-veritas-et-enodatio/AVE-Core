"""Do rows with flat walls have half a unit at an end? Short open rows, worked in full (settles what re_half.py leaves open on Q2080).

Usage: re_short.py <even|flat> <kelvin|seed of the foam> <path> [voxels ...]
The rows are those of re_half.py: a random path of eight walls through a foam, gone through again and again. An open row of n voxels has its
lowest levels worked out exactly. What the lowest levels say as the row grows:
  four that close up       half a unit at each end (two states at either end)
  two that close up        the units stand still, all of them turned over in the second state; no half unit at an end
  one, alone               nothing left over
"""
import sys

import numpy as np
import scipy.sparse.linalg as spl

import re_common as re

CROSS = np.zeros((3, 3, 3))
for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
    CROSS[a, b, c], CROSS[a, c, b] = 1, -1
LC = -1j * CROSS                                                        # one unit, in arrows along x, y and z: all contacts are real there


def contact(n, x, y):
    """rw_rows.contact, in arrows."""
    one = np.eye(3)
    total = np.array([np.kron(a, one) + np.kron(one, a) for a in LC])
    apart = np.array([np.kron(a, one) - np.kron(one, a) for a in LC])
    ta, aa = np.tensordot(n, total, (0, 0)), np.tensordot(n, apart, (0, 0))
    out = -0.5 * (sum(m @ m for m in total) - ta @ ta + y * (sum(m @ m for m in apart) - aa @ aa) + x * aa @ aa)
    assert np.abs(out.imag).max() < 1e-12
    return out.real


def path(kind, which, number):
    f = re.foam(which)
    way = re.Walls(f).path(np.random.default_rng(1000 * (0 if which == "kelvin" else int(which) + 1) + number), 8, closed=True)
    s, x, y = np.array([re.flat_wall(w, area) for w, area in way]).T
    if kind != "flat":
        x, y = np.ones(8), np.zeros(8)
    s = s / s.mean()
    return [k * contact(re.straight(w), a, b) for k, (w, _), a, b in zip(s, way, x, y)], s, x


def levels(H, n, k=6):
    size = 3 ** n

    def apply(v):
        out = np.zeros(size)
        for i in range(n - 1):
            left = 3 ** i
            out += np.matmul(H[i % 8], v.reshape(left, 9, -1)).ravel()
        return out

    op = spl.LinearOperator((size, size), matvec=apply, dtype=float)
    e, v = spl.eigsh(op, k=k, which="SA", v0=np.random.default_rng(3).normal(size=size), tol=1e-9, ncv=40)
    o = np.argsort(e)
    return e[o]


if __name__ == "__main__":
    kind, which, number = sys.argv[1], sys.argv[2], int(sys.argv[3])
    counts = [int(a) for a in sys.argv[4:]] or [7, 9, 11]
    H, s, x = path(kind, which, number)
    out = dict(kind=kind, foam=which, path=number, strength=s, twisting=x, levels={})
    for n in counts:
        e = levels(H, n)
        out["levels"][n] = e - e[0]
    re.save("short_%s_%s_%d.json" % (kind, which, number), out)
    print(kind, which, number, "  ".join("%d: %s" % (n, " ".join("%.4f" % a for a in v[1:])) for n, v in out["levels"].items()), flush=True)
