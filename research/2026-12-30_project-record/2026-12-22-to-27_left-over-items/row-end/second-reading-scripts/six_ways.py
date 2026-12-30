"""Six ways to make a ring of three voxels round a seam, one whole unit on each voxel (second reading of points A and B).

A wall that takes a line pushes a unit into each of its two voxels that has no loose end there, as an arrow away from the wall.
Three walls round a seam can take their lines in six orders: the first makes a pair, the second lets one end step, the third closes the ring.
For every order: the part of the outcome that lies in the ring's lowest state, once with nothing put in between and once with the row
brought to its lowest states after every move. Contacts roll, even; two kinds: the plain one L.TL, and the one of 1987 (projector on two units).
"""
import itertools
import sys
import numpy as np

s2 = 1 / np.sqrt(2)
# arrows along x, y, z as basis of a whole unit: (L_a)_bc = -i eps_abc
EPS = np.zeros((3, 3, 3))
for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
    EPS[a, b, c], EPS[a, c, b] = 1, -1
L = -1j * EPS


def unit(v):
    return v / np.linalg.norm(v)


def contact(n, kind):
    T = 2 * np.outer(n, n) - np.eye(3)
    LL = sum(T[a, b] * np.kron(L[a], L[b]) for a in range(3) for b in range(3))
    return LL if kind == "plain" else (LL @ LL / 3 + LL) / 2 + np.eye(9) / 3


def on(op, i, j, count=3):
    """a nine by nine table on voxels i < j of three"""
    M = op.reshape([3] * 4)
    full = np.zeros([3] * 6, complex)
    k = ({0, 1, 2} - {i, j}).pop()
    for x in range(3):
        idx = [slice(None)] * 6
        idx[k], idx[k + 3] = x, x
        order = [i, j, i + 3, j + 3]
        rest = [q for q in range(6) if q in order]
        full[tuple(idx)] += M.transpose([order.index(q) for q in rest])
    return full.reshape(27, 27)


def low(H, tol=1e-7):
    e, v = np.linalg.eigh(H)
    return v[:, e < e[0] + tol], e


def run(rng, kind, isosceles=False):
    p = rng.normal(size=(3, 3))
    if isosceles:
        p = np.array([[-.5, 0, 0], [.5, 0, 0], [0, np.sqrt(.5), 0]])
    n = {(i, j): unit(p[j] - p[i]) for i in range(3) for j in range(3) if i != j}
    cos = [n[i, (i + 1) % 3] @ n[i, (i + 2) % 3] for i in range(3)]
    walls = [(0, 1), (1, 2), (0, 2)]
    C = {w: on(contact(n[w], kind), *w) for w in walls}
    ring, e = low(sum(C.values()))
    gap = e[1] - e[0]
    phi = ring[:, 0]
    out = {}
    for order in itertools.permutations(range(3)):
        a, b, c = [walls[q] for q in order]
        # first wall: arrows away from the wall
        third = ({0, 1, 2} - set(a)).pop()
        moving = (set(b) & set(a)).pop()                        # the end that steps
        arrow = n[moving, third]
        parts = [None] * 3
        parts[a[0]], parts[a[1]], parts[third] = n[a[1], a[0]], n[a[0], a[1]], arrow
        bare = np.einsum("a,b,c->abc", *parts).reshape(27)
        # with the row brought to its lowest states after each move
        H1 = contact(n[a], kind).reshape([3] * 4)
        e1, v1 = np.linalg.eigh(contact(n[a], kind))
        keep = v1[:, e1 < e1[0] + (1e-7 if kind != "plain" else 1.01)]      # four states of a row of two (one and three for the plain contact)
        two = keep @ (keep.conj().T @ np.kron(parts[a[0]], parts[a[1]]))
        three = np.einsum("ab,c->abc", two.reshape(3, 3), arrow)
        three = np.moveaxis(three, (0, 1, 2), (a[0], a[1], third)).reshape(27)
        H2 = C[a] + C[b]
        e2, v2 = np.linalg.eigh(H2)
        keep = v2[:, :4]
        three = keep @ (keep.conj().T @ three)
        # sign of the order for ends that exclude, read from the lines: walls that share a voxel count minus when they trade places
        parity = np.linalg.det(np.eye(3)[list(order)])
        out[order] = (np.vdot(phi, bare), np.vdot(phi, three), parity)
    ref = out[(0, 1, 2)][0]
    phase = ref / abs(ref)
    rows = {o: ((x / phase), (y / phase), q) for o, (x, y, q) in out.items()}
    return cos, gap, rows


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    for kind in ("plain", "of 1987"):
        cos, gap, rows = run(rng, kind, True)
        print(kind, "- a seam of Kelvin's foam, cos of the angles", np.round(cos, 3), "gap %.3f" % gap)
        for o, (x, y, q) in rows.items():
            print("   order", o, "bare %+.4f%+.1ei  projected %+.4f%+.1ei  parity of the order %+d" % (x.real, x.imag, y.real, y.imag, q))
        for name, w in (("no exclusion", lambda q: 1), ("exclusion read from the lines", lambda q: q)):
            print("   sum of the six ways, %-30s bare %+.5f projected %+.5f" % (name, sum((x * w(q)).real for x, y, q in rows.values()), sum((y * w(q)).real for x, y, q in rows.values())))
        no, yes, bad = [], [], 0
        for _ in range(300):
            cos, gap, rows = run(rng, kind)
            if gap < 1e-3:
                continue
            a = np.array([(x.real, y.real, q) for x, y, q in rows.values()])
            no.append((abs(a[:, 0].sum()) / np.abs(a[:, 0]).sum(), abs(a[:, 1].sum()) / np.abs(a[:, 1]).sum()))
            s = np.sign((a[:, 0] * a[:, 2]).sum())
            yes.append((abs((a[:, 0] * a[:, 2]).sum()) / np.abs(a[:, 0]).sum(), abs((a[:, 1] * a[:, 2]).sum()) / np.abs(a[:, 1]).sum(), min(cos)))
        no, yes = np.array(no), np.array(yes)
        acute = yes[:, 2] > 0
        print("   300 random triangles: share of the six ways that is left, no exclusion: bare at most %.2g, projected mean %.3f most %.3f" % (no[:, 0].max(), no[:, 1].mean(), no[:, 1].max()))
        print("   with exclusion, triangles with all angles under 90 degrees (%d): bare at least %.4f, projected at least %.4f" % (acute.sum(), yes[acute, 0].min(), yes[acute, 1].min()),
              "| all triangles: bare at least %.3f, projected at least %.3f" % (yes[:, 0].min(), yes[:, 1].min()))
