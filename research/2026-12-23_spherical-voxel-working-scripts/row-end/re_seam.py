"""Can a line go round a seam? How much of a row's lowest state is left when it goes round through a third voxel (Q2081).

Usage: re_seam.py <first row> <last row>
Row n lies in the foam made from the seed n mod 10. Three voxels v, w, x meet at a seam drawn at random. A line crosses from v to w, or
goes round through x. On both sides the row goes on for three more voxels, along walls drawn at random (larger ones more often), or, as a
check for every fifth row, along directions drawn at random in the plane of the seam's three ways. The far ends are silenced by half a unit each, so that each
row has one lowest state. Contacts are all of one strength, and even; added after, for every fifth row: evenness 0.9.
  rolling         L1 . T L2 with T half a turn about the way between the two voxels
  grown together  L1 . L2
x gets its unit
  from the walls  straight across each of its two walls, so along the sum of the two ways (as the test note has it); and, to compare, along
                  the way from v to w
  handed on       along the turning of v, or of w, or of both (sum and difference), turned by the contact if it rolls
"Kept" is the share of the pushed state that is the lowest state of the row through x.
Note, added after: the arrow "from the walls" is the sum of the two ways, so it points along the row. It gives the row a direction by hand. A
row that does not know its direction keeps nothing at an even seam, with either kind of step (re_match.py over, and section 8 of the test note).
"""
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl

import re_common as re
from re_common import L, SIGMA

NOWHERE = re.rw.NOWHERE                                 # one unit along x, y, z in the basis of L


def coupling(n, rolls, even=1.):
    """Even contacts couple the two units as T says. At evenness 0.9 the part along the way is a tenth weaker, as in section 9CB, with what
    that adds for each voxel by itself."""
    T = 2 * np.outer(n, n) - np.eye(3) if rolls else np.eye(3)
    T = T - (1 - even) * np.outer(n, n)
    out = sum(T[a, b] * np.kron(L[a], L[b]) for a in range(3) for b in range(3) if abs(T[a, b]) > 1e-15)
    along = np.tensordot(n, L, 1)
    return out + (1 - even) / 2 * (np.kron(along @ along, np.eye(3)) + np.kron(np.eye(3), along @ along))


def lowest(axes, rolls, even=1.):
    """Lowest state of a row, one unit on each voxel, half a unit at each far end; and the step to the next level."""
    count = len(axes) + 1
    dim = 4 * 3 ** count
    tie = sum(np.kron(s / 2, l) for s, l in zip(SIGMA, L))
    H = sp.kron(sp.csr_matrix(tie), sp.identity(2 * 3 ** (count - 1)), "csr")
    H = H + sp.kron(sp.identity(2 * 3 ** (count - 1)), sp.csr_matrix(sum(np.kron(l, s / 2) for s, l in zip(SIGMA, L))), "csr")
    for i, n in enumerate(axes):
        H = H + sp.kron(sp.kron(sp.identity(2 * 3 ** i), sp.csr_matrix(coupling(n, rolls, even))), sp.identity(2 * 3 ** (count - i - 2)), "csr")
    e, v = spl.eigsh(H, k=3, which="SA", v0=np.random.default_rng(1).normal(size=dim) + 0j)
    o = np.argsort(e)
    return v[:, o[0]].reshape([2] + [3] * count + [2]), float(e[o[1]] - e[o[0]])


def push(state, i, vectors, sites):
    """The row's state with a voxel put in after voxel number i (counted from 1): its unit lies along sum of matrix[a, b] L_b(site)."""
    out = 0
    if sites is None:
        out = np.multiply.outer(state, vectors @ NOWHERE)
    else:
        for M, s in zip(vectors, sites):
            for b in range(3):
                if np.abs(M[:, b]).max() > 1e-15:
                    turned = np.moveaxis(np.tensordot(L[b], state, (1, s)), 0, s)
                    out = out + np.multiply.outer(turned, M[:, b] @ NOWHERE)
    return np.moveaxis(out, -1, i + 1)


def tail(walls, rng, at, forbidden, count):
    out, before = [], None
    for _ in range(count):
        ways = [w for w in walls.of[at] if not any(np.linalg.norm(w[1] - f) < 1e-6 for f in forbidden)]
        p = np.array([w[2] for w in ways])
        to, way, _ = ways[rng.choice(len(ways), p=p / p.sum())]
        out.append(way)
        at, forbidden = to, [-way]
    return out


def row(number):
    f = re.foam(number % 10)
    walls, rng = re.Walls(f), np.random.default_rng(5000 + number)
    # a corner and three of its four voxels: the ways between them as seen from the corner
    c, trio = int(rng.integers(f.nc)), rng.permutation(4)[:3]
    v, w, x = f.voxels[c, trio]
    pv, pw, px = f.around[c, trio]
    vw, vx, xw = pw - pv, px - pv, pw - px
    results = dict(row=number, foam=number % 10, angle_at_x=float(np.degrees(np.arccos(re.straight(vx) @ re.straight(xw)))))
    for case in ("",) + ((", evenness 0.9", ", in the plane") if number % 5 == 0 else ()):
        if case == ", in the plane":
            one = re.straight(vw)
            two = re.straight(vx - (vx @ one) * one)
            flat = lambda: (lambda a: np.cos(a) * one + np.sin(a) * two)(rng.uniform(0, 2 * np.pi))
            before, after = [flat() for _ in range(3)], [flat() for _ in range(3)]
        else:
            back = tail(walls, rng, v, [vw, vx], 3)                # from v outward
            before = [-b for b in back[::-1]]
            after = tail(walls, rng, w, [-vw, -xw], 3)
        n = [re.straight(b) for b in before]
        m = [re.straight(a) for a in after]
        for rolls in (True, False):
            even = 0.9 if "0.9" in case else 1.
            direct, gap = lowest(n + [re.straight(vw)] + m, rolls, even)
            through, gap2 = lowest(n + [re.straight(vx), re.straight(xw)] + m, rolls, even)
            iv = len(n) + 1                                       # axis of v in the direct row; w is the next
            half = lambda a: 2 * np.outer(a, a) - np.eye(3) if rolls else np.eye(3)
            pushes = {"from the walls": push(direct, iv, re.straight(re.straight(vx) + re.straight(xw)), None), "along v to w": push(direct, iv, re.straight(vw), None)}
            A, B = half(re.straight(vx)), half(re.straight(xw))
            for name, (a, b) in {"v": (1, 0), "w": (0, 1), "sum": (1, 1), "difference": (1, -1)}.items():
                pushes["handed on, " + name] = push(direct, iv, [a * A, b * B], [iv, iv + 1])
            kept = {k: float(abs(np.vdot(through, p)) ** 2 / np.vdot(p, p).real) for k, p in pushes.items()}
            results[("rolling" if rolls else "grown together") + case] = dict(kept=kept, gap=min(gap, gap2))
    return results


if __name__ == "__main__":
    first, last = int(sys.argv[1]), int(sys.argv[2])
    out = [row(i) for i in range(first, last + 1)]
    re.save("seam_%d_%d.json" % (first, last), out)
    for kind in ("rolling", "grown together"):
        for where in ("", ", evenness 0.9", ", in the plane"):
            for way in out[0][kind]["kept"]:
                v = [o[kind + where]["kept"][way] for o in out if kind + where in o]
                if not v:
                    continue
                print("%-28s %-24s kept least %.3g mean %.3g most %.3g" % (kind + where, way, min(v), np.mean(v), max(v)))
