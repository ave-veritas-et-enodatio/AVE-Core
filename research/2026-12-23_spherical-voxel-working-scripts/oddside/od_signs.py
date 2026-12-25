"""One whole unit on a seam, seen by the seam's own turns and mirrors (added after the fixed lines, set off by section 9CM of the living document).

A unit hands one of three phases to each of the three voxels round the seam and one of two labels to each of the two voxels at its ends.
Blind to phases and labels it is only with the sign of the order on both. Three questions:
 1. Which sign does a turn or a mirror of the seam give to the sides alone, to the ends alone and to both together?
 2. How many marks does it hand out, and how many line ends are they on the four strands of section 9GD?
 3. Does the vacuum lie lower with signed orders or with all orders alike?
Usage: od_signs.py   (a second, writes signs.json)"""
import itertools
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SIDES = [np.array([np.cos(a), np.sin(a), 0.0]) for a in (0, 2 * np.pi / 3, 4 * np.pi / 3)]
PLACES = SIDES + [np.array([0, 0, 1.0]), np.array([0, 0, -1.0])]


def parity(p):
    return 1 if sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p))) % 2 == 0 else -1


def moves():
    """The twelve turns and mirrors that take the seam to itself, as orders of its five places."""
    c, s = np.cos(2 * np.pi / 3), np.sin(2 * np.pi / 3)
    makers = [np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]]), np.diag([1.0, -1, -1]), np.diag([1.0, 1, -1])]
    found = [np.eye(3)]
    while True:
        new = [m @ f for m in makers for f in found]
        new = [n for n in new if not any(np.allclose(n, f) for f in found)]
        if not new:
            break
        for n in new:
            if not any(np.allclose(n, f) for f in found):
                found.append(n)
    out = []
    for m in found:
        order = tuple(next(j for j, q in enumerate(PLACES) if np.allclose(m @ p, q)) for p in PLACES)
        out.append((round(float(np.linalg.det(m))), order))
    return out


def sides_only():
    return {p: parity(p) for p in itertools.permutations(range(3))}


def ends_only():
    return {p: parity(p) for p in itertools.permutations(range(2))}


def sign_of(amount, order, exclude):
    """What a move does to a unit: the one factor by which all its amounts change."""
    factors = set()
    for marks, value in amount.items():
        moved = [None] * len(marks)
        for i, j in enumerate(order):
            moved[j] = marks[i]
        swap = parity(order) if exclude else 1
        factors.add(swap * amount[tuple(moved)] * value)
    assert len(factors) == 1, factors
    return factors.pop()


def blindness(seed=3):
    """The unit under a random mixture of phases and one of labels: it may only pick up the two determinants."""
    rng = np.random.default_rng(seed)
    worst = 0.0
    for size, amount in ((3, sides_only()), (2, ends_only())):
        for _ in range(20):
            turn = np.linalg.qr(rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size)))[0]
            tensor = np.zeros((size,) * size, complex)
            for marks, value in amount.items():
                tensor[marks] = value
            moved = tensor
            for axis in range(size):
                moved = np.moveaxis(np.tensordot(turn, moved, axes=(1, axis)), 0, axis)
            worst = max(worst, abs(moved - np.linalg.det(turn) * tensor).max())
    return worst


def strands():
    """A voxel's three sides, filled or not, read on the four strands of section 9GD: all alike is the fourth strand, one odd is that one's strand.
    Returns how many line ends one side mark changes, for every filling."""
    def ends(filling):
        odd = [i for i in range(3) if filling.count(filling[i]) == 1]
        strand = 3 if not odd else odd[0]
        outward = (sum(filling) % 2 == 0)
        e = [0, 0, 0, 0]
        e[strand] = 1 if outward else -1
        return np.array(e)
    changes = set()
    for filling in itertools.product((0, 1), repeat=3):
        assert abs(ends(filling)).sum() == 1
        for side in range(3):
            other = list(filling)
            other[side] ^= 1
            changes.add(int(abs(ends(tuple(other)) - ends(filling)).sum()))
    return sorted(changes)


def lowest(signed, cost, strength):
    """One seam by itself with its five voxels, marks that do not exclude one another: the lowest level with signed orders and with all alike.
    A voxel's place holds nothing or one mark of each kind; a mark costs `cost`. The state space is what the units reach from nothing."""
    units = []
    for a in itertools.permutations(range(3)):
        for b in itertools.permutations(range(2)):
            units.append((a, b, parity(a) * parity(b) if signed else 1))
    start = (0,) * 13
    index, todo, rows = {start: 0}, [start], []
    # places 0..8: phase a on side voxel v; 9..12: label b on end voxel v
    while todo:
        state = todo.pop()
        for a, b, sign in units:
            for direction in (1, -1):
                new = list(state)
                for v in range(3):
                    new[3 * v + a[v]] += direction
                for v in range(2):
                    new[9 + 2 * v + b[v]] += direction
                if any(abs(x) > 1 for x in new):
                    continue
                new = tuple(new)
                if new not in index:
                    index[new] = len(index)
                    todo.append(new)
                rows.append((index[new], index[state], -strength * sign))
    n = len(index)
    from scipy.sparse import coo_matrix, diags
    from scipy.sparse.linalg import eigsh
    r, c, v = zip(*rows)
    h = coo_matrix((v, (r, c)), shape=(n, n)).tocsr()
    assert abs(h - h.T).max() < 1e-12
    h = h + diags([cost * sum(x * x for x in s) for s in index])
    return n, float(eigsh(h, k=1, which="SA")[0][0])


if __name__ == "__main__":
    table = []
    for det, order in moves():
        three, two = order[:3], tuple(o - 3 for o in order[3:])
        row = {"turn or mirror": "turn" if det > 0 else "mirror", "order of the places": order}
        for exclude, name in ((False, "marks that share"), (True, "marks that exclude")):
            s, t = sign_of(sides_only(), three, exclude), sign_of(ends_only(), two, exclude)
            row[name] = {"sides": s, "ends": t, "both": s * t}
        table.append(row)
    assert len(table) == 12
    out = {"moves": table, "worst miss of blindness": blindness(), "marks of a whole unit": 5,
           "line ends on the four strands that one side mark changes": strands()}
    levels = []
    for strength in (0.3, 1.0, 3.0):
        n, signed = lowest(True, 1.0, strength)
        n2, alike = lowest(False, 1.0, strength)
        assert n == n2
        levels.append({"strength of a unit over the cost of a mark": strength, "states": n, "signed orders": signed, "all orders alike": alike})
    out["lowest level"] = levels
    json.dump(out, open(os.path.join(HERE, "signs.json"), "w"), indent=1)
    for row in table:
        print(row)
    print({k: v for k, v in out.items() if k != "moves"})
