"""Can contacts pay for a row of voxels at any strength? (Q2117)

Usage: rg_leash.py
Each voxel on a row carries one whole unit and costs U = 1. A wall that the row crosses gains by a contact J S.T.S', T half a turn about its
way. Long row: the known value for a chain of units, -1.401484 J a voxel (White and Huse 1993), whichever way it runs, since on an open row
the turns can be renamed away. Closed rings: in full. Kelvin's foam: voxels at the points of a body-centered cube of side 1, six-sided walls
to the eight nearest points, square walls to the next six.
"""
import itertools

import numpy as np

from rg_common import UNIT, save, turned

ROW = 1.401484038971
HEX = [np.array(w) / 2 for w in itertools.product((-1, 1), repeat=3)]
SQUARE = [s * np.eye(3)[a] for a in range(3) for s in (1, -1)]
WAYS = [(w, "h") for w in HEX] + [(w, "s") for w in SQUARE]


def ring(ways, J):
    """Lowest level of a closed ring of units with the contacts J along these ways, one after the other."""
    N = len(ways)
    H = np.zeros((3 ** N,) * 2, complex)
    for k, (w, j) in enumerate(zip(ways, J)):
        T, a, b = turned(w), k, (k + 1) % N
        for x, y in itertools.product(range(3), repeat=2):
            if abs(T[x, y]) > 1e-14:
                m = [np.eye(3)] * N
                m[a], m[b] = UNIT[x], UNIT[y]
                op = m[0]
                for z in m[1:]:
                    op = np.kron(op, z)
                H += j * T[x, y] * op
    return float(np.linalg.eigvalsh(H)[0])


def rings(N):
    """All closed ways of N different voxels from the origin, up to where they start and which way round: by kinds of walls and total twist."""
    out = {}

    def go(at, ways, kinds, seen):
        if len(ways) == N:
            if np.abs(at).max() < 1e-9:
                turn = np.linalg.multi_dot([turned(w) for w in ways])
                angle = round(float(np.degrees(np.arccos(np.clip((np.trace(turn) - 1) / 2, -1, 1)))), 4)
                rolls = ["".join(np.roll(list(q), r)) for q in (kinds, kinds[::-1]) for r in range(N)]
                out.setdefault((min(rolls), angle), ways)
            return
        for w, k in WAYS:
            to = at + w
            left = N - len(ways) - 1
            if np.abs(to).max() > left + 1e-9 or (left and tuple(to) in seen):
                continue
            go(to, ways + [w], kinds + k, seen | {tuple(to)})

    for w, k in (WAYS[-1], WAYS[0]):                    # one way of each kind to start with; the foam has the rest by its turns
        go(w.copy(), [w], k, {tuple(w), (0., 0., 0.)})
    return out


def tiles():
    """Do rings of four six-sided walls fill the foam, each voxel in one ring? Flat rhombs: two voxels one over the other, and two across a
    diagonal of the square between them. Every other square of a plane has one, the planes in turn, the diagonals in turn. Checked on a box of
    4 x 4 x 4 cubes. (Rings of four square walls: every other square of a plane, by eye.)"""
    seen, count = set(), 0
    for l, m, n in itertools.product(range(4), repeat=3):
        if (l + m + n) % 2:
            continue
        mid = np.array([l + .5, m + .5, n])
        flip = ((l + m - (n % 2)) // 2 + (l - m - (n % 2)) // 2) % 2
        across = np.array([.5, -.5 if flip else .5, 0])
        ring4 = (mid - across, mid + [0, 0, .5], mid + across, mid - [0, 0, .5])
        for p, q in zip(ring4, ring4[1:] + ring4[:1]):
            assert np.isclose(np.linalg.norm(p - q), np.sqrt(.75))
        seen |= {tuple(np.mod(p, 4)) for p in ring4}
        count += 4
    return len(seen) == count == 2 * 4 ** 3, [np.array(q, float) for q in ((.5, .5, .5), (.5, .5, -.5), (-.5, -.5, -.5), (-.5, -.5, .5))]


def standing(seed, cells=2):
    """Least energy of units that stand still, one arrow a voxel, on a box of cells^3 cubes: sum over all walls of S.T.S', a voxel. A number for
    certain above the true one (units as whole arrows)."""
    base = np.array(list(itertools.product(range(cells), repeat=3)), float)
    p = np.r_[base, base + .5]
    index = {tuple(np.round(q, 3)): i for i, q in enumerate(p)}
    links = [(i, index[tuple(np.round(np.mod(q + w, cells), 3))], turned(w)) for i, q in enumerate(p) for w, _ in WAYS]
    rng = np.random.default_rng(seed)
    s = rng.normal(size=(len(p), 3))
    s /= np.linalg.norm(s, axis=1)[:, None]
    near = [[(j, T) for a, j, T in links if a == i] for i in range(len(p))]
    for _ in range(400):
        for i in range(len(p)):
            f = sum(T @ s[j] for j, T in near[i])
            s[i] = -f / np.linalg.norm(f)
    return sum(s[i] @ T @ s[j] for i, j, T in links) / 2 / len(p)


def main():
    out = {"long row, J a voxel": -ROW, "rings": [], "chains, to see the row's value come": {}}
    for N in (3, 4, 5, 6):
        found = rings(N)
        for (kinds, angle), ways in sorted(found.items()):
            e = ring(ways, [1.] * N) / N
            out["rings"].append(dict(voxels=N, walls=kinds, twist=angle, J_a_voxel=e))
        best = min((r for r in out["rings"] if r["voxels"] == N), key=lambda r: r["J_a_voxel"])
        print("rings of %d: %2d kinds, best %.4f J a voxel (walls %s, twist %.1f)" % (N, len(found), best["J_a_voxel"], best["walls"], best["twist"]))
    for N in (4, 6):
        out["chains, to see the row's value come"][N] = ring([np.eye(3)[0]] * N, [1.] * N) / N
    ok, four = tiles()
    out["rings of four six-sided walls fill the foam"] = ok
    out["four square walls, J a voxel"] = ring([SQUARE[0], SQUARE[2], SQUARE[1], SQUARE[3]], [1.] * 4) / 4
    out["four six-sided walls, J a voxel"] = ring(four, [1.] * 4) / 4
    rows = {}
    for name, e in (("square walls the stronger, or alike", out["four square walls, J a voxel"]), ("six-sided walls the stronger", out["four six-sided walls, J a voxel"])):
        J = 1 / -e                                      # where rings just pay for themselves the leash is least
        rows[name] = dict(least_leash=1 - ROW * J, at_J=J, joules=(1 - ROW * J) * 903.3)
        print("%s: leash at least %.4f U a voxel, %.1f J, at J = %.4f U" % (name, rows[name]["least_leash"], rows[name]["joules"], rows[name]["at_J"]))
    out["least leash"] = rows
    s = min(standing(k) for k in range(12))
    out["standing units, all walls lit, J a voxel"] = {"alike everywhere (by hand -7/3)": -7 / 3, "best of 12 starts": s}
    J0 = 1 / ROW
    out["where a row just pays"] = dict(J=J0, rings=1 - 1.5 * J0, standing_alike=1 - 7 / 3 * J0, standing_best=1 + s * J0)
    print("standing units: -2.3333 J alike, best found %.4f J a voxel" % s)
    print("where a row just pays (J = %.4f U): nothing 0, rings %.4f, standing %.4f or lower (%.4f) U a voxel" % (J0, 1 - 1.5 * J0, 1 - 7 / 3 * J0, 1 + s * J0))
    save("leash.json", out)


if __name__ == "__main__":
    main()
