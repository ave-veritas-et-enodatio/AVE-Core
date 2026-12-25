"""All open groups of joined voxels on the net with four fixed ports, how often each occurs, and the sum that takes their levels to the endless net.

A contact is (x, k): x is the place of its voxel of the first kind, four whole numbers that add up to nought, and k its port. The voxel of the second kind sits at x + e_k.
Two groups have one shape if a turn or a mirror image of the net takes one to the other. If up and down are read along a direction, only those count that keep the direction."""
import functools, itertools
import numpy as np

SAME = {None: list(itertools.permutations(range(4)))}                                     # what may be done to the four ports without a change of the levels
SAME["cube axis"] = [p for p in SAME[None] if {p[0], p[3]} in ({0, 3}, {1, 2})]           # the cube axis lies between ports 0 and 3 on one side and 1 and 2 on the other
SAME["port"] = [p for p in SAME[None] if p[0] == 0]                                       # the direction (1, 1, 1) is that of port 0


def add(x, y, sign=1):
    return tuple(a + sign * b for a, b in zip(x, y))


def port(k):
    return tuple(int(i == k) for i in range(4))


def moved(group):
    """The same group with its first voxel at the origin."""
    origin = min(x for x, _ in group)
    return tuple(sorted((add(x, origin, -1), k) for x, k in group))


def ends(contact):
    x, k = contact
    return ("first", x), ("second", add(x, port(k)))


def next_to(group):
    out = set()
    for x, k in group:
        y = add(x, port(k))
        out |= {(x, j) for j in range(4)} | {(add(y, port(j), -1), j) for j in range(4)}
    return out - set(group)


@functools.lru_cache(None)
def shape(group, axis):
    best = None
    for mirrored in (False, True):
        g = [(add(tuple(-a for a in add(x, port(k))), port(0)), k) for x, k in group] if mirrored else group
        for p in SAME[axis]:
            other = moved([(tuple(x[p[i]] for i in range(4)), p.index(k)) for x, k in g])
            best = other if best is None else min(best, other)
    return best


@functools.lru_cache(None)
def all_groups(most):
    """For 1 to `most` contacts, all groups with that many, each named once wherever it sits in the net."""
    out = [{moved([((0, 0, 0, 0), k)]) for k in range(4)}]
    for _ in range(most - 1):
        out.append({moved(g + (c,)) for g in out[-1] for c in next_to(g)})
    return out


def closed_rings():
    """The closed rings of six contacts, the smallest that the net has."""
    out = set()
    for g in all_groups(5)[4]:
        there = {v for c in g for v in ends(c)}
        out |= {moved(g + (c,)) for c in next_to(g) if set(ends(c)) <= there and len(there) == 6}
    return out


def table(most, axis, rings=False):
    """How often each shape occurs for one voxel, by number of contacts; the closed rings of six come last if asked for."""
    out = []
    for level in all_groups(most) + ([closed_rings()] if rings else []):
        often = {}
        for g in level:
            often[shape(g, axis)] = often.get(shape(g, axis), 0) + 0.5                    # two voxels to a cell
        out.append(often)
    return out


def voxels(group):
    """The voxels of a group by numbers, those of the first kind first, and its contacts (a, b, k)."""
    number = {v: i for i, v in enumerate(sorted({v for c in group for v in ends(c)}))}
    return len(number), [(number[ends(c)[0]], number[ends(c)[1]], c[1]) for c in group]


def joined(group):
    left, todo = set(group[1:]), [group[0]]
    while todo:
        c = todo.pop()
        near = {d for d in left if set(ends(c)) & set(ends(d))}
        left -= near
        todo += near
    return not left


@functools.lru_cache(None)
def parts(group, axis):
    """All smaller joined groups inside a group, as shapes with how often."""
    out = {}
    for m in range(1, len(group)):
        for g in itertools.combinations(group, m):
            if joined(g):
                f = shape(moved(g), axis)
                out[f] = out.get(f, 0) + 1
    return out


def add_up(often, level, single, axis):
    """What each group adds is its level less what all smaller groups inside it add. Gives the level for one voxel of the endless net after groups of 0, 1, 2 ... contacts."""
    adds, total = {}, [single]
    for shapes in often:
        for f in shapes:
            adds[f] = level[f] - voxels(f)[0] * single - sum(m * adds[g] for g, m in parts(f, axis).items())
        total.append(total[-1] + sum(n * adds[f] for f, n in shapes.items()))
    return total
