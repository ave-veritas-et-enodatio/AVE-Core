"""What if the ring current switches the lines only and leaves the units where they are? (Q2122)

Usage: rg_blind.py
The same four voxels as in rg_corner.py, a whole unit on every voxel, a contact J S.T.S' on every lit wall, and a ring current -K X X X that
turns lit walls dark and dark ones lit, whatever the units do. Levels of the units with no end there, and with two.
"""
import itertools

import numpy as np

from rg_common import UNIT, save, te, turned
from rg_corner import corner, costs


def levels(ends, J, K, line, ways):
    lines = [lit for lit in itertools.product((0, 1), repeat=6) if all((sum(lit[k] for k, q in enumerate(te.PAIRS) if v in q) % 2 == 1) == (v in ends) for v in range(4))]
    where = {lit: a for a, lit in enumerate(lines)}
    touch = []
    for w, (i, j) in enumerate(te.PAIRS):
        T, H = turned(ways[w]), 0
        for a, b in itertools.product(range(3), repeat=2):
            m = [np.eye(3)] * 4
            m[i], m[j] = UNIT[a], UNIT[b]
            H = H + T[a, b] * np.kron(np.kron(m[0], m[1]), np.kron(m[2], m[3]))
        touch.append(H)
    n = len(lines)
    H = np.zeros((81 * n, 81 * n), complex)
    for a, lit in enumerate(lines):
        H[81 * a:81 * a + 81, 81 * a:81 * a + 81] = J * sum(touch[w] for w in range(6) if lit[w]) + sum(line[w] for w in range(6) if lit[w]) * np.eye(81)
        for s in te.TRIPLES:
            to = list(lit)
            for q in itertools.combinations(s, 2):
                to[te.PAIRS.index(q)] ^= 1
            b = where[tuple(to)]
            H[81 * b:81 * b + 81, 81 * a:81 * a + 81] -= K * np.eye(81)
    return np.linalg.eigvalsh(H)


def main():
    ways, square, _ = corner()
    K, (six, four) = costs()
    line, out = np.where(square, four, six), []
    for J in (1.4, 2., 3.):
        for hold in (K, 0.):
            none = levels((), J, hold, line, ways)
            for ends in ((0, 1), (0, 2)):
                two = levels(ends, J, hold, line, ways)
                worst = abs(two[:10] - none[:10]).max()
                out.append(dict(contact=J, hold=hold, ends=ends, wall_between="square" if square[te.PAIRS.index(ends)] else "six-sided", none=none[:12], two=two[:12], worst_of_ten=worst))
                print("contact %.1f hops, hold %4.1f, wall between %-9s: ten lowest levels with two ends and with none differ by at most %.4f hop;" % (J, hold, out[-1]["wall_between"], worst),
                      "none", np.round(none[1:6] - none[0], 3), "two", np.round(two[1:6] - two[0], 3))
    save("blind.json", out)


if __name__ == "__main__":
    main()
