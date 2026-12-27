"""A second road to the endless net of question 157p: one small box, closed on itself with every twist there is, and the mean over them.

A box that is closed on itself knows its own size, since a charge that runs once round it meets itself. Let a charge that runs along seam e, whose way is d, gain a phase K.d. Rounds that
end where they began in space don't notice, rounds through the box do. The mean over all K does away with most of what the box's size does. For free ends it does so exactly.

Usage: co_pair_twist.py patterns net                                         which sets of ring signs give all rounds of six seams the same sign (nets of four ports)
       co_pair_twist.py net most way mirror signs grid price:closed:open ... mean over grid^3 twists; twists that no level can tell apart are worked once
way, mirror, most, price:closed:open and signs (a number, the place in net.choices()): as in co_pair.py and co_pair_box.py. Unit: a pair. Levels for one corner.
"""
import itertools
import sys

import numpy as np

from co_angle import NETS
from co_common import OUT, load, save
from co_pair_box import Box


def lattice(net):
    """Three shortest ways through the box and back to the same corner that span the smallest room."""
    way, at, tree = np.array(net.way, float), {0: np.zeros(3)}, set()
    while len(at) < net.n:
        for e, (a, b) in enumerate(net.seams):
            if (a in at) != (b in at):
                at[b if a in at else a] = at[a] + way[e] if a in at else at[b] - way[e]
                tree.add(e)
    through = [at[a] + way[e] - at[b] for e, (a, b) in enumerate(net.seams) if e not in tree]
    short = np.unique(np.round([np.dot(k, through) for k in itertools.product((-1, 0, 1), repeat=len(through))], 6), axis=0)
    short = sorted((x for x in short if np.linalg.norm(x) > 1e-6), key=np.linalg.norm)[:30]
    room = {t: abs(np.linalg.det(np.array([short[i] for i in t]))) for t in itertools.combinations(range(len(short)), 3)}
    least = min(v for v in room.values() if v > 1e-6)
    return np.array([short[i] for i in next(t for t, v in room.items() if 1e-6 < v < least + 1e-6)])


def twists(net, grid):
    """The middles of grid^3 even cells of all twists, one of each two that run opposite ways, with how much each counts."""
    turn, out = 2 * np.pi * np.linalg.inv(lattice(net)).T, {}
    for n in itertools.product(range(grid), repeat=3):
        x = (np.array(n) + .5) / grid
        key = min(tuple(np.round(x, 9)), tuple(np.round(1 - x, 9)))
        out[key] = out.get(key, 0) + 1 / grid ** 3
    return [(np.array(k) @ turn, w) for k, w in out.items()]


def signs(net, s, K):
    return np.array(s) * np.exp(1j * (np.array(net.way, float) @ K))


def different(net, name, way, mirror, which, s, grid):
    """Twists that differ in the level without open pairs at price 3, each with the number of all it stands for. Stored, since on Kelvin's voxel it takes some minutes."""
    file = f"pairtwist_apart_{name}_{way.replace('+', 'p').replace('-', 'm')}_{mirror}_{which}_{grid}.json"
    if not (OUT / file).exists():
        box, out = Box(net, way, 0, 0, 1., mirror), []
        for K, w in twists(net, grid):
            E = box.level(signs(net, s, K), 3., 0., 0.) / net.n
            same = next((o for o in out if abs(o[0] - E) < 1e-6), None)
            if same:
                same[2] += w
            else:
                out.append([E, K.tolist(), w])
        save(file, out)
    return [(E, np.array(K), w) for E, K, w in load(file)]


def sixes(net):
    """All rounds of six seams on a net of four ports, as lists of seams."""
    half, out = net.n // 2, {}
    for a, (i, j, k) in itertools.product(range(half), itertools.permutations(range(4), 3)):
        at, walk = a, []
        for out_by, back_by in ((i, j), (k, i), (j, k)):
            b = net.seams[4 * at + out_by][1]
            back = next(4 * x + back_by for x in range(half) if net.seams[4 * x + back_by][1] == b)
            walk += [4 * at + out_by, back]
            at = net.seams[back][0]
        assert at == a
        out[tuple(sorted(walk))] = walk
    return list(out.values())


if __name__ == "__main__":
    if sys.argv[1] == "patterns":
        net, found = NETS[sys.argv[2]](), {}
        rounds = sixes(net)
        for i, s in enumerate(net.choices()):
            found.setdefault("".join("+" if np.prod([s[e] for e in r]) > 0 else "-" for r in rounds), []).append(i)
        for pattern, sets in sorted(found.items()):
            print(sys.argv[2], pattern, len(sets), sets)
    else:
        name, most, way, mirror, which, grid = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
        net = NETS[name]()
        s = next(itertools.islice(net.choices(), which, None))
        apart, rows = different(net, name, way, mirror, which, s, grid), []
        print(f"{name}, {way} {mirror:+d}, ring signs {which}, {grid}^3 twists, {len(apart)} of them different: open pairs barred, price 3: {sum(w * k for k, _, w in apart):.5f} a corner", flush=True)
        box = Box(net, way, most, 0, 1., mirror)
        begin = [None] * len(apart)
        if box.N > 1e7:                                 # a large net: begin with its vacuum without open pairs, and stop where the level is good to some 1e-5
            none = Box(net, way, 0, 0, 1., mirror)
            begin = [none.level(signs(net, s, K), 3., 0., 0., 1e-2, state=True)[1] for _, K, _ in apart]
        for case in sys.argv[7:]:
            price, closed, open_ = map(float, case.split(":"))
            E = [box.level(signs(net, s, K), price, closed, open_, *((1e-4,) if v is None else (2e-2, 400, box.taken_over(none, v)))) / net.n for v, (_, K, _) in zip(begin, apart)]
            rows.append(dict(price=price, closed=closed, open=open_, level=sum(w * e for e, (_, _, w) in zip(E, apart)), each=E, count=[w for *_, w in apart]))
            print(f"    at most {most} open: price {price:g}, closed {closed:g}, open {open_:g}: {rows[-1]['level']:.5f} a corner, from {min(E):.5f} to {max(E):.5f}", flush=True)
        save("pairtwist_" + "_".join(sys.argv[1:]).replace(":", "-").replace("+", "p").replace("_--_", "_mm_").replace("_-p_", "_mp_").replace("_p-_", "_pm_") + ".json", rows)
