"""One unit on a foam's seam as a three-phase load: each voxel around it gets another phase, in any order, and every voxel keeps its count of each phase by itself.
Test note: research/2026-12-25_if-voxels-fill-space-like-foam-..._prereg.md, addendum, lines Q1509 to Q1512. Counting only. Writes phases.json."""
import json
import os
from collections import Counter
from itertools import permutations, product

import numpy as np

import fo_cells as fo


def handed_out(places, first, kinds):
    """Rows of marks for all ways to give the kinds to the places, one to each. The mark (place n, kind k) has the number first + kinds * n + k."""
    return [[first + kinds * n + k for n, k in zip(places, order)] for order in permutations(range(kinds))]


def units(foam, what):
    """All units of one sort: what each of them leaves, as a row of marks. Also how many marks there are, and what each mark is."""
    C, V = foam.count, len(foam.corners)
    rows = []
    if what == "phases on seams":
        for cells, _ in foam.seams:
            rows += handed_out([c for c, _ in cells], 0, 3)
        marks = [("side", c, p) for c in range(C) for p in range(3)]
    if what == "phases on corners":
        for cells in foam.corners:
            rows += handed_out([c for c, _ in cells], 0, 4)
        marks = [("voxel", c, p) for c in range(C) for p in range(4)]
    if what == "phases on sides, ends without":
        for cells, ends in foam.seams:
            rows += [r + [3 * C + v for v, _ in ends] for r in handed_out([c for c, _ in cells], 0, 3)]
        marks = [("side", c, p) for c in range(C) for p in range(3)] + [("end", v, 0) for v in range(V)]
    if what == "phases on sides, labels on ends":
        for cells, ends in foam.seams:
            rows += [r + e for r in handed_out([c for c, _ in cells], 0, 3) for e in handed_out([v for v, _ in ends], 3 * C, 2)]
        marks = [("side", c, p) for c in range(C) for p in range(3)] + [("end", v, a) for v in range(V) for a in range(2)]
    return rows, marks


def free_numbers(rows, marks):
    """An even basis of all sets of charges that add to nought on every unit, one column for each free number, and how well it does."""
    n = len(marks)
    m = np.zeros((n, n))
    for r in rows:                       # normal form, built row by row, so that all units count
        for a in r:
            for b in r:
                m[a, b] += 1
    w, v = np.linalg.eigh(m)
    keep = w < 1e-8 * w[-1]
    return v[:, keep], float(w[keep].max() / w[-1]) if keep.any() else 0.0, float(w[~keep].min() / w[-1])


def pushes(basis, marks):
    """How the kinds answer each other: the free numbers of each kind of mark, first checked to be the same wherever the mark is, then multiplied together."""
    kinds = sorted({(m[0], m[2]) for m in marks})
    lines, spread = [], 0.0
    for k in kinds:
        here = basis[[i for i, m in enumerate(marks) if (m[0], m[2]) == k]]
        lines.append(here.mean(axis=0))
        spread = max(spread, float(np.abs(here - here.mean(axis=0)).max()))
    lines = np.array(lines)
    if spread > 1e-7:
        return kinds, None, spread
    # even measure: every kind counts once, whatever the number of its places
    return kinds, lines @ np.linalg.inv(lines.T @ lines) @ lines.T, spread


def differences(basis, marks):
    """How far the difference between two kinds on one and the same voxel or corner changes from place to place."""
    at = {}
    for i, (sort, n, k) in enumerate(marks):
        at.setdefault(sort, {}).setdefault(n, {})[k] = basis[i]
    worst = 0.0
    for places in at.values():
        d = np.array([[p[k] - p[0] for k in sorted(p)] for p in places.values()])
        worst = max(worst, float(np.abs(d - d.mean(axis=0)).max()))
    return worst


FAMILY = [  # name, how many colors, charge in thirds, weak label in halves of a unit; left halves and the opposites of right halves, from the tables
    ("neutrino, left", 1, 0, 1), ("electron, left", 1, -3, -1), ("up quark, left", 3, 2, 1), ("down quark, left", 3, -1, -1),
    ("opposite of the electron's right", 1, 3, 0), ("opposite of the up quark's right", -3, -2, 0), ("opposite of the down quark's right", -3, 1, 0),
    ("opposite of a neutrino's right", 1, 0, 0)]
STAR = [(2, -1, -1), (-1, 2, -1), (-1, -1, 2)]  # the three colors, in thirds


def family():
    """All members with their opposites: (three color numbers in thirds, weak label in halves, charge in thirds), each with how often it comes."""
    out = Counter()
    for _, colors, charge, label in FAMILY:
        for c in ([(0, 0, 0)] if colors == 1 else [tuple((1 if colors > 0 else -1) * x for x in s) for s in STAR]):
            out[(c, label, charge)] += 1
            out[(tuple(-x for x in c), -label, -charge)] += 1
    return out


def patterns():
    """The 32 ways to mark a seam's five places. A side carries its color and -1/3, an end its label and 1/2 more: charge 1 and 0."""
    out = Counter()
    for bits in product((0, 1), repeat=5):
        sides, ends = bits[:3], bits[3:]
        color = tuple(sum(b * s[i] for b, s in zip(sides, STAR)) for i in range(3))
        label = ends[0] - ends[1]
        charge = -sum(sides) + 3 * ends[0]
        out[(color, label, charge)] += 1
    return out


def main():
    result = {}
    names = ["Kelvin", "Weaire-Phelan", "cubes, shaken", "random 1", "random 2", "random 3"]
    packed = fo.packings()
    for name in names + ["squashed balls, fcc", "squashed balls, hcp", "three-port net, swollen"]:
        f = fo.Foam(*packed[name])
        r = {}
        for what in ("phases on seams", "phases on corners", "phases on sides, ends without", "phases on sides, labels on ends"):
            if what == "phases on corners" and any(len(c) != 4 for c in f.corners):
                continue
            rows, marks = units(f, what)
            counted, rank = fo.smith([fo.tally(x) for x in rows], len(marks))
            e = {"units": len(rows), "marks": len(marks), "free numbers": len(marks) - rank, "counts in": counted}
            basis, worst, gap = free_numbers(rows, marks)
            assert basis.shape[1] == len(marks) - rank, (name, what, basis.shape, len(marks) - rank)
            e["second way, free numbers"] = basis.shape[1]
            e["second way, worst kept and least dropped"] = [worst, gap]
            kinds, g, spread = pushes(basis, marks)
            e["differences between kinds the same at every place, worst"] = differences(basis, marks)
            on = lambda sort: [i for i, m in enumerate(marks) if m[0] == sort]
            if on("end"):
                left = lambda sort: basis.shape[1] - int(np.linalg.matrix_rank(basis[on(sort)], tol=1e-7))
                e["free numbers that no end carries"], e["free numbers that no side carries"] = left("end"), left("side")
            e["the same at every place, worst"] = spread
            if g is not None:
                e["kinds"] = ["%s %d" % k for k in kinds]
                e["pushes"] = [[round(float(x), 6) for x in line] for line in g]
            r[what] = e
            print(name, "|", what, "|", {k: v for k, v in e.items()}, flush=True)
        result[name] = r
    a, b = family(), patterns()
    result["one family"] = {"members with opposites": sum(a.values()), "patterns on five places": sum(b.values()), "lists agree": a == b,
                            "charges in thirds": {str(q): sum(n for (c, l, k), n in b.items() if k == q) for q in range(-3, 4)}}
    print(result["one family"])
    here = os.path.dirname(os.path.abspath(__file__))
    json.dump(result, open(os.path.join(here, "phases.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
