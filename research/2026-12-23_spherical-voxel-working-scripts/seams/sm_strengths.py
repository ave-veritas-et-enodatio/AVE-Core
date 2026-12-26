"""How much does an uneven seam keep without exclusion if its three contacts are not equally strong? (Added to section 9CU after an independent check, its point V9.)

One whole unit on each of three voxels, plain rolling contacts. 100 seams without order, no angle over 85 degrees. For each the six orders in which a line can close
round it, taken in the lowest state of the three voxels, added up without exclusion and with it, over the sum of their sizes. First with three contacts of equal
strength, then five draws for each seam with strengths between 0.19 and 1.49 of the mean, the range of walls that count by their area. 45 seconds.
"""
import numpy as np

from sm_common import Piece, contact, triangles

ORDERS = [(0, 1, 2), (1, 2, 0), (2, 0, 1), (0, 2, 1), (1, 0, 2), (2, 1, 0)]
WALLS = [(0, 1), (1, 2), (2, 0)]


def six_orders(ways, strengths):
    P = Piece(3, [(i, j, w) for (i, j), w in zip(WALLS, ways)], 'even')
    H = sum(s * P.two([3, 3, 3], i, j, contact(1, 1, w, 'even')).toarray() for s, (i, j), w in zip(strengths, WALLS, ways))
    levels, states = np.linalg.eigh(H)
    move = {(a, t): (r, c, v) for a, t, r, c, v in P.moves}
    out = []
    for order in ORDERS:
        now, lit = np.array([1.]), 0
        for a in order:
            r, c, v = move[a, lit]
            new = np.zeros(P.dims[lit | 1 << a])
            np.add.at(new, r - P.start[lit | 1 << a], v * now[c - P.start[lit]])
            now, lit = new, lit | 1 << a
        out.append(states[:, 0] @ now)
    return np.array(out), (levels[1] - levels[0]) / np.mean(strengths)


def left(x):
    """What is left of the closed ring, over the sum of the sizes: without exclusion, and with it (the three orders the other way round turned over)."""
    return abs(x.sum()) / np.abs(x).sum(), abs(x[:3].sum() - x[3:].sum()) / np.abs(x).sum()


if __name__ == '__main__':
    rng = np.random.default_rng(5)
    alike, drawn, gaps = [], [], []
    for ways in triangles(100, 85.):
        alike.append(left(six_orders(ways, np.ones(3))[0]))
        for _ in range(5):
            x, gap = six_orders(ways, np.exp(rng.uniform(np.log(.19), np.log(1.49), 3)))
            drawn.append(left(x))
            gaps.append(gap)
    alike, drawn = np.array(alike), np.array(drawn)
    print('100 seams, contacts of equal strength: without exclusion median %.4f, at most %.4f; with it at least %.3f' % (np.median(alike[:, 0]), alike[:, 0].max(), alike[:, 1].min()))
    print('500 draws, strengths 0.19 to 1.49:     without exclusion median %.4f, 9 in 10 under %.4f, at most %.4f; with it at least %.3f'
          % (np.median(drawn[:, 0]), np.quantile(drawn[:, 0], .9), drawn[:, 0].max(), drawn[:, 1].min()))
    print('the three units\' next level lies at least %.2f of the mean contact up' % min(gaps))
