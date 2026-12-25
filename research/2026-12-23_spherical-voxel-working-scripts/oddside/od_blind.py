"""Which whole units leave no mark when the three phases are turned into one another in any mixture, and which turns does a whole unit not notice?
Test note: research/2026-12-25_can-a-quarks-odd-side-..._prereg.md, lines Q1518 and Q1519. Small tables worked in full. Writes blind.json."""
import json
import os
from itertools import permutations
from math import factorial, prod

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def sign(order):
    return round(np.linalg.det(np.eye(len(order))[list(order)]))


def unit(n, signed):
    """One phase to each of n voxels, in all orders: a table with n places, each of size n."""
    t = np.zeros((n,) * n)
    for order in permutations(range(n)):
        t[order] = sign(order) if signed else 1
    return t


def turned(t, u):
    """The same turn at every voxel."""
    for k in range(t.ndim):
        t = np.moveaxis(np.tensordot(u, t, axes=(1, k)), 0, k)
    return t


def left_alone(t, small):
    """How many directions of small turns, out of all n*n, leave the table as it is; and those directions."""
    n = t.shape[0]
    rows = []
    for a in range(n):
        for b in range(n):
            e = np.zeros((n, n))
            e[a, b] = 1
            rows.append(sum(np.moveaxis(np.tensordot(e, t, axes=(1, k)), 0, k) for k in range(t.ndim)).ravel())
    u, s, _ = np.linalg.svd(np.array(rows), full_matrices=True)
    rank = int((s > small * s.max()).sum())
    return n * n - rank, u[:, rank:].T.reshape(-1, n, n)


def ways(phases, sides):
    """How many blind units there are with this many sides: how often the one that never changes comes in the product. Whole numbers only."""
    if sides % phases:
        return 0
    m, total = sides // phases, 0
    for order in permutations(range(phases)):
        parts = [m + order[i] - i for i in range(phases)]
        if min(parts) >= 0:
            total += sign(order) * factorial(sides) // prod(factorial(p) for p in parts)
    return total


def swapped_with_exclusion(t):
    """Two voxels change places. Marks that exclude one another give a minus sign when two of them pass each other."""
    return -np.swapaxes(t, 0, 1)


def main():
    rng = np.random.default_rng(1518)
    out = {}
    for name, signed in (("with the sign of the order", True), ("all orders alike", False)):
        t = unit(3, signed)
        off = 0.0
        for _ in range(20):
            u = np.linalg.qr(rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)))[0]
            u = u / np.linalg.det(u) ** (1 / 3)
            off = max(off, float(np.abs(turned(t, u) - t).max()))
        swap = swapped_with_exclusion(t)
        out[name] = {"largest change under twenty turns drawn at random": off, "directions of small turns that leave it alone, of 9": left_alone(t, 1e-9)[0],
                     "two voxels change places, marks that exclude": "stays as it is" if np.allclose(swap, t) else "changes its sign" if np.allclose(swap, -t) else "changes"}
    out["blind units by phases and sides"] = {str(n): {str(k): ways(n, k) for k in range(1, 7)} for n in (2, 3, 4, 5)}
    # a whole unit: three sides with phases, two ends with labels, five places in all
    whole = np.einsum("abc,xy->abcxy", np.pad(unit(3, True), ((0, 2),) * 3), np.pad(unit(2, True), ((3, 0),) * 2))
    free, gens = left_alone(whole, 1e-9)
    blocks = max(float(np.abs(g[:3, 3:]).max()) for g in gens), max(float(np.abs(g[3:, :3]).max()) for g in gens)
    # the one that turns with all the others: solve for the combination that commutes with every other direction
    rows = np.array([np.concatenate([(g @ h - h @ g).ravel() for h in gens]) for g in gens])
    u, s, _ = np.linalg.svd(rows, full_matrices=True)
    alone = [np.einsum("i,ijk", u[:, i], gens) for i in range(len(gens)) if i >= len(s) or s[i] < 1e-9]
    charge = np.diag(alone[0]) / alone[0][0, 0] * (-1 / 3)
    inside = lambda block: len([1 for s in np.linalg.svd(np.array([g[block, block].ravel() for g in gens]))[1] if s > 1e-9])
    out["turns of the five places that a whole unit does not notice"] = {
        "directions": free, "of them mix a side with an end": max(blocks) > 1e-9, "directions that turn with all the others": len(alone), "its charges, for the three sides and the two ends": [float(x) for x in charge],
        "parts": [inside(slice(0, 3)) - 1, inside(slice(3, 5)) - 1, len(alone)],
        "if a voxel could mix a side with an end": left_alone(unit(5, True), 1e-9)[0]}
    for k, v in out.items():
        print(k, "|", json.dumps(v), flush=True)
    json.dump(out, open(os.path.join(HERE, "blind.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
