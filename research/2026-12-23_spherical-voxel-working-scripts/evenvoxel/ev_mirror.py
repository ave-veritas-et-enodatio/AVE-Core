"""Kelvin's foam along the seams, by mirrors: no pattern of signs lies lower than the one without a wrong wall, whatever its size. (Added after.)

Usage: ev_mirror.py <seams|along> <steps> [draws, 40] [price; else the one at which the thing is light]
By hand. Through the middle of each seam, square to it, goes a mirror plane of the whole foam. No corner lies on it, and every seam that it cuts
stands square on it. For a pattern of signs with a left and a right side (L, R), and L', R' for their mirror images,
        level(L, R) >= half of level(L, L') + level(R', R),        as long as steps are no stronger than pairs,
the seams that are cut being given a plus by turning corners over. (Turn the right side's sea around, empty for full. What the cut seams do is
then a sum of products of one thing on the left with its mirror image on the right, with weights 1 + r and 1 - r for steps r, and none may be
negative. That is Lieb's way of 1994, for things without a half unit.) In a pattern that is its own mirror image every wall that the plane cuts is
right. So wrong walls can be taken out plane by plane, and the level never goes up.
This script tries what that rests on: the three facts about the planes, for every seam, and the inequality itself on a slab of foam that is open
at its two far sides, with signs drawn at random.
"""
import itertools
import sys

import numpy as np

from ev_common import save                                          # first: it knows where the other folders are
from ev_rings import NETS

WAYS = [np.array(n) for n in itertools.product((1, 0, -1), repeat=3) if sum(map(abs, n)) == 2 and next(x for x in n if x) > 0]


def whole(sea):
    """Corners in whole numbers, eight to a side of the box of 16 voxels, and the ways along the seams."""
    unit = float(np.max(sea.f.side)) / 8
    at = np.array(sea.f.pts) / unit
    at -= at[0] - np.round(at[0])
    c, way = np.round(at).astype(int), np.round(np.array(sea.f.way) / unit).astype(int)
    assert np.allclose(c, at) and ((c[sea.i] + way - c[sea.j]) % 8 == 0).all()
    return c, way


def facts(sea):
    """For each of the six ways that seams can take: where its planes are, and whether the three facts hold for all corners and seams."""
    c, way = whole(sea)
    corners, middles = {tuple(x) for x in c % 8}, {tuple(x) for x in (2 * c[sea.i] + way) % 16}
    seams, planes = 0, {}
    for n in WAYS:
        along = np.flatnonzero(np.abs(way @ n) == 2)                                         # seams square to the planes of this family
        middle = (c[sea.i[along]] @ n + way[along] @ n // 2) % 4
        p = int(middle[0])
        assert (middle == p).all()                                                          # all their middles lie on planes four apart
        d = (c @ n - p) % 4
        assert (d != 0).all()                                                               # no corner on a plane
        start = d[sea.i]
        end = start + way @ n
        cut = (end <= 0) | (end >= 4)
        assert set(np.flatnonzero(cut)) == set(along)                                       # what is cut stands square on the plane
        mirror = lambda x, scale: x - np.outer(x @ n - scale * p, n)                         # through the plane at p, |n|^2 = 2
        assert {tuple(x) for x in mirror(c, 1) % 8} == corners and {tuple(x) for x in mirror(2 * c[sea.i] + way, 2) % 16} == middles
        seams, planes[tuple(int(x) for x in n)] = seams + len(along), p
    assert seams == sea.nw                                                                  # every seam has its plane
    return planes


def slab(sea, planes):
    """The box cut open at every second plane of one family: seams on the left, their mirror images on the right, seams cut by the mirror, seams opened."""
    c, way = whole(sea)
    n = WAYS[0]
    p = planes[tuple(int(x) for x in n)]
    d = (c @ n - p + 4) % 8 - 4
    start = d[sea.i]
    end = start + way @ n
    where = {tuple(x): e for e, x in enumerate((2 * c[sea.i] + way) % 16)}
    middle = 2 * c[sea.i] + way
    image = np.array([where[tuple(x)] for x in (middle - np.outer(middle @ n - 2 * p, n)) % 16])
    opened, cut = np.abs(end) >= 4, start * end < 0
    left = np.flatnonzero((start > 0) & (end > 0) & ~opened)
    assert ((start[image[left]] < 0) & (end[image[left]] < 0) & ~opened[image[left]]).all() and 2 * len(left) + cut.sum() + opened.sum() == sea.nw
    return left, image[left], np.flatnonzero(cut), np.flatnonzero(opened)


def tries(net, r, draws, price=None, seed=5):
    sea = NETS[net]("kelvin", 16, False, r)
    E = sea.price if price is None else price
    planes = facts(sea)
    left, right, cut, opened = slab(sea, planes)
    rng, one, margins = np.random.default_rng(seed), np.ones(sea.nw), []

    def level(a, b):
        u = np.ones(sea.nw)
        u[left], u[right], u[opened] = a, b, 0
        return -np.linalg.svd(sea.table(E, u, one), compute_uv=False).sum()

    for k in range(draws):                                          # every second draw with few seams turned over
        few = rng.uniform(.02, .2) if k % 2 else .5
        a, b = (np.where(rng.random(len(left)) < few, -1., 1.) for _ in range(2))
        margins.append(level(a, b) - (level(a, a) + level(b, b)) / 2)
    out = dict(net=net, steps=r, price=E, planes={str(k): v for k, v in planes.items()}, links=[len(left), len(cut), len(opened)], draws=draws,
               least=float(min(margins)), most=float(max(margins)), below=int(sum(m < -1e-9 for m in margins)))
    print("%-5s steps %.2f, price %.2f: all %d seams have their mirror plane. A slab with %d seams a side and %d cut: level(L, R) lies %.4f to %.4f pairs over the mean of its two mirrored ones, under it in %d of %d draws" % (
        net, r, E, sea.nw, len(left), len(cut), out["least"], out["most"], out["below"], draws), flush=True)
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    save("mirror_%s.json" % "_".join(a[:2] + a[3:]), tries(a[0], float(a[1]), int(a[2]) if len(a) > 2 else 40, float(a[3]) if len(a) > 3 else None))
