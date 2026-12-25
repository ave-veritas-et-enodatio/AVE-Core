"""A swap in a foam: a seam shrinks away, the two voxels at its ends touch, and the unit on it has to be handed on. Can it be, and how many units shift for it?
Test note: research/2026-12-25_can-a-quarks-odd-side-..._prereg.md, line Q1523. Counting only. Usage: od_swap.py <random foam 1, 2 or 3>. Writes swap_<n>.json."""
import json
import os
import sys
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import lil_matrix

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import od_five as five  # noqa: E402
from od_five import fo, fp  # noqa: E402

less = lambda s, h: tuple(int(a) - int(b) for a, b in zip(s, h))


def seams_of(corners):
    """Every seam from the list of corners alone: the three voxels round it, and the voxel that closes it at each end."""
    found = {}
    for four in corners:
        for out in range(4):
            side = sorted(four[:out] + four[out + 1:])
            h = side[0][1]
            key = tuple((c, less(s, h)) for c, s in side)
            found.setdefault(key, []).append((four[out][0], less(four[out][1], h)))
    assert all(len(v) == 2 for v in found.values())
    return [(list(k), v) for k, v in sorted(found.items())]


def swap(corners, sides, ends):
    """The seam with these three voxels round it goes, and a wall with three sides comes between the two at its ends."""
    home = lambda four: tuple(sorted((c, less(s, min(four)[1])) for c, s in four))
    names = {home(four): i for i, four in enumerate(corners)}
    gone = [names[home(sides + [e])] for e in ends]
    kept = [four for i, four in enumerate(corners) if i not in gone]
    return kept + [[ends[0], ends[1]] + [x for x in sides if x != y] for y in sides]


def fewest(rows, width, mark, seconds):
    """The fewest units, put on or taken off, one at most to a seam, that leave just these marks."""
    m = lil_matrix((width, 2 * len(rows)))
    for i, r in enumerate(rows):
        for c in r:
            m[c, i] += 1
            m[c, len(rows) + i] -= 1
    s = milp(np.ones(2 * len(rows)), constraints=LinearConstraint(m.tocsr(), mark, mark), integrality=np.ones(2 * len(rows)), bounds=Bounds(0, 1), options={"time_limit": seconds})
    return (None, None) if s.x is None else (int(round(s.fun)), float(s.mip_dual_bound))


def main():
    n = int(sys.argv[1])
    f = fo.Foam(*fo.packings()["random %d" % n])
    C = f.count
    corners = [list(c) for c in f.corners]
    listed = seams_of(corners)
    before = five.touched(f)
    same = lambda group: sorted((sorted((c, less(s, min(a)[1])) for c, s in a), sorted((c, less(s, min(a)[1])) for c, s in b)) for a, b in group)
    assert same(listed) == same(before), "the two ways to list the seams differ"
    touch = {(p, q, less(t, s)) for (p, s), (q, t) in (w[0] for w in f.windows)}
    touch |= {(q, p, less(s, t)) for (p, s), (q, t) in (w[0] for w in f.windows)}
    # the shortest seams whose end voxels do not touch yet: these go first when voxels move
    share = f.places
    where = lambda x: share[x[0]] + np.array(x[1]) @ f.box
    middle = {}

    def length(sides, ends):
        out = []
        for e in ends:
            p = np.array([where(x) for x in sides + [e]])
            out.append(np.linalg.solve(2 * (p[1:] - p[0]), (p[1:] ** 2).sum(axis=1) - (p[0] ** 2).sum()))
        return float(np.linalg.norm(out[0] - out[1]))

    able = sorted((length(a, b), i) for i, (a, b) in enumerate(listed) if (b[0][0], b[1][0], less(b[1][1], b[0][1])) not in touch)
    out = {"foam": "random %d" % n, "seams": len(listed), "seams whose ends do not touch": len(able), "swaps": []}
    began = time.time()
    for k, (far, i) in enumerate(able[:6]):
        sides, ends = listed[i]
        after = seams_of(swap(corners, sides, ends))
        a, b = [c for c, _ in sides], [c for c, _ in ends]
        r = {"length of the seam": round(far, 4), "seams after": len(after)}
        # the ends of the seams round about change as well: a unit that ended on one of the three now ends on one of the two
        for what in ("two books", "phases and labels"):
            rows, width = five.rows_of(after, what, C)
            table = [fo.tally(x) for x in rows]
            first = fo.smith(table, width)
            lost = a + [C + c for c in b] if what == "two books" else [3 * c + j for j, c in enumerate(a)] + [3 * C + 2 * c + j for j, c in enumerate(b)]
            moved = {C + a[2]: 1, C + b[0]: -1} if what == "two books" else {3 * C + 2 * a[2]: 1, 3 * C + 2 * b[0]: -1}
            r[what] = {"free numbers after": width - first[1], "counts in": first[0],
                       "the unit of the lost seam can be handed on": fo.smith(table + [fo.tally(lost)], width) == first, "an end that moves to another voxel can be mended": fo.smith(table + [moved], width) == first}
            if what == "two books" and k < 3:
                mark = np.zeros(width)
                for c in lost:
                    mark[c] += 1
                r["units that shift to hand it on, fewest found and proven lower bound"] = fewest(rows, width, mark, 12)
        out["swaps"].append(r)
        print(n, json.dumps(r), flush=True)
    out["seconds"] = round(time.time() - began, 1)
    json.dump(out, open(os.path.join(HERE, "swap_%d.json" % n), "w"), indent=1)


if __name__ == "__main__":
    main()
