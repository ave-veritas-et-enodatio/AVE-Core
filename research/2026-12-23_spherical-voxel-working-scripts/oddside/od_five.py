"""The five voxels that a seam touches: what a whole unit on a seam comes apart into if every voxel keeps one book for the units it lies round and one for those that end on it.
Also what becomes of the unit when the seam goes in a swap. Test note: research/2026-12-25_can-a-quarks-odd-side-..._prereg.md, lines Q1520 to Q1523. Counting only. Writes five.json."""
import json
import os
import sys
from collections import Counter
from itertools import permutations, product

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "foam"))
import fo_cells as fo  # noqa: E402
import fo_phases as fp  # noqa: E402

NAMES = ["Kelvin", "Weaire-Phelan", "cubes, shaken", "random 1", "random 2", "random 3", "squashed balls, fcc", "squashed balls, hcp", "cubes", "four-port net, swollen", "three-port net, swollen"]


def touched(foam):
    """For every seam the three voxels round it and the one that closes it at each end, each as (number, box shift)."""
    out = []
    for cells, ends in foam.seams:
        far = []
        for v, h in ends:
            there = [(c, tuple(int(x) for x in np.add(s, h))) for c, s in foam.corners[v]]
            rest = [x for x in there if x not in cells]
            assert len(there) == 4 and len(rest) == 1, (len(there), len(rest))
            far.append(rest[0])
        out.append((list(cells), far))
    return out


def rows_of(five, what, C):
    """What each unit leaves, as rows of marks: sides first, ends after. One row for each way to hand out phases and labels."""
    rows = []
    for sides, ends in five:
        a, b = [c for c, _ in sides], [c for c, _ in ends]
        if what == "one book":
            rows.append(a + b)
        if what == "two books":
            rows.append(a + [C + c for c in b])
        if what == "phases and labels":
            rows += [r + e for r in fp.handed_out(a, 0, 3) for e in fp.handed_out(b, 3 * C, 2)]
    return rows, {"one book": C, "two books": 2 * C, "phases and labels": 5 * C}[what]


def same_everywhere(rows, width, C):
    """The free numbers as sets of charges, and for the case of one of them the charge of a side and of an end, scaled so that a side has -1/3."""
    marks = [("side", c, 0) for c in range(C)] + [("end", c, 0) for c in range(C)]
    basis, _, _ = fp.free_numbers(rows, marks)
    if basis.shape[1] != 1:
        return None
    b = basis[:, 0] / basis[0, 0] * (-1 / 3)
    return {"a side": [float(b[:C].min()), float(b[:C].max())], "an end": [float(b[C:].min()), float(b[C:].max())]}


def one_voxel():
    """The 32 ways to fill one voxel's five places, against the table of one family with its opposites."""
    a, b = fp.family(), fp.patterns()
    alike = {k: n for k, n in b.items() if k[0] == (0, 0, 0)}
    return {"ways": sum(b.values()), "the same list as one family with its opposites": a == b, "ways with the three phases alike, by charge in thirds": dict(sorted(Counter({q: sum(n for (c, l, k), n in alike.items() if k == q) for q in {k[2] for k in alike}}).items())),
            "charges in thirds with a phase odd": sorted({k[2] for k in b if k[0] != (0, 0, 0)})}


def main():
    packed, result = fo.packings(), {}
    for name in NAMES:
        f = fo.Foam(*packed[name])
        C = f.count
        r = {"voxels": C, "seams": len(f.seams)}
        plain = all(len(s[0]) == 3 for s in f.seams) and all(len(c) == 4 for c in f.corners)
        r["three at each seam and four at each corner"] = plain
        if plain:
            five = touched(f)
            r["seams that touch five different voxels"] = sum(len(set(a) | set(b)) == 5 for a, b in five)
            r["of these the two ends touch each other through a wall of their own"] = 0
            walls = {tuple(sorted(((p, (0, 0, 0)), (q, tuple(int(x) for x in np.subtract(t, s)))))) for (p, s), (q, t) in (w[0] for w in f.windows)}
            walls |= {tuple(sorted(((q, (0, 0, 0)), (p, tuple(int(x) for x in np.subtract(s, t)))))) for (p, s), (q, t) in (w[0] for w in f.windows)}
            for _, ((p, s), (q, t)) in five:
                r["of these the two ends touch each other through a wall of their own"] += tuple(sorted(((p, (0, 0, 0)), (q, tuple(int(x) for x in np.subtract(t, s)))))) in walls
            for what in ("two books", "one book", "phases and labels"):
                rows, width = rows_of(five, what, C)
                counted, rank = fo.smith([fo.tally(x) for x in rows], width)
                r[what] = {"free numbers": width - rank, "counts in": counted}
                if what == "two books":
                    r[what]["charges"] = same_everywhere(rows, width, C)
        result[name] = r
        print(name, json.dumps(r), flush=True)
    result["one voxel"] = one_voxel()
    print(result["one voxel"])
    json.dump(result, open(os.path.join(HERE, "five.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
