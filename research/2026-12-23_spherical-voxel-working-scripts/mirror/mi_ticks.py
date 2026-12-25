"""Added after: what a grain in time asks of the net with four ports. Geometry only, no waves and nothing stepped in time.

1. How many numbers a push can set. A push changes the part of a wave along one direction by an amount that may hang on two directions, so by
   a table of four by four numbers. The net's own moves leave only those tables that they do not change. One such table: all four
   directions alike, one top speed for whatever runs. Two: time has a number of its own, and the top speeds have to be set by hand.
2. The plain net in four directions seen along its long diagonal as time: which places are filled at which tick, and what they are to the
   four-port net of voxels.
3. The same for the published net with five links to a place (Bedaque, Buchoff, Tiburzi, Walker-Loud 2008), seen along one link.
4. How far a pulse gets that is only ever handed on through the four ports, in ticks of real time.
5. The published wave with two parts that hops in ticks of real time and loses nothing (Bialynicki-Birula 1994; D'Ariano and Perinotti
   2014): one tick is three turns of its two parts, one after the other. Between which places does it hop, how fast is it, and does it
   bring twins?

Usage: mi_ticks.py. Writes out/ticks.json."""
import itertools, json, os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PORTS = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)            # a tetrahedron's corners, length 1


def signed(n):
    """All moves that carry the axes of a plain net in n directions into each other."""
    for p in itertools.permutations(range(n)):
        for s in itertools.product((1, -1), repeat=n):
            yield np.eye(n)[list(p)] * np.array(s)[:, None]


def corners(V):
    """All moves that carry the given equal-angled arrows into each other."""
    back = np.linalg.pinv(V)
    for p in itertools.permutations(range(len(V))):
        g = (back @ V[list(p)]).T
        assert np.allclose(g @ g.T, np.eye(V.shape[1])) and np.allclose(V @ g.T, V[list(p)])
        yield g


def with_clock(moves):
    for g in moves:
        for s in (1, -1):
            yield np.block([[g, np.zeros((3, 1))], [np.zeros((1, 3)), np.array([[s]])]])


def tables(moves):
    """How many independent tables of numbers the moves leave as they are, and the same if mirror images are left out."""
    t = np.array([[np.trace(g) ** 2, np.linalg.det(g) > 0] for g in moves])
    return [int(round(t[:, 0].mean())), int(round(t[t[:, 1] == 1, 0].mean())), len(t)]


FIVE = np.vstack([np.c_[np.sqrt(15) / 4 * PORTS, -np.ones(4) / 4], [[0, 0, 0, 1]]])
assert np.allclose(FIVE @ FIVE.T, np.eye(5) * 1.25 - .25) and np.allclose(FIVE.sum(0), 0)


def member(x, n):
    """Is the place x in the set n: the places a whole number of steps between corners away from n times one port?"""
    c = np.linalg.solve((PORTS[1:] - PORTS[0]).T, (x - n * PORTS[0]).T).T
    return np.isclose(c, np.round(c)).all(1)


def diagonal(reach=5):
    """The plain net in four directions, its long diagonal as time."""
    n = np.array(list(itertools.product(range(-reach, reach + 1), repeat=4)))
    up = np.ones(4) / 2
    tick, across = float(up[0]), np.eye(4) - np.outer(up, up)
    hop = across[0]
    d = np.linalg.norm(hop)
    # the four steps across time, turned into three directions: a step along axis i is port i
    to3 = np.linalg.lstsq(across, PORTS * d, rcond=None)[0]
    assert np.allclose(across @ to3, PORTS * d) and np.allclose(to3.T @ across @ to3, np.eye(3))
    place, layer = n @ across @ to3 / d, n.sum(1)
    assert all(member(place[layer == k], k % 4).all() for k in range(-4, 5)) and not any(member(place[layer == 0], k).any() for k in (1, 2, 3))
    return {"a tick, in the time light takes from voxel to voxel": tick / d, "hops": 4, "sets of places before they repeat": 4}


def gaps():
    """Sets 0 and 1 are the four-port net of voxels. Are sets 2 and 3 the places farthest from every voxel, and a four-port net as well?"""
    m = np.array(list(itertools.product(range(-3, 4), repeat=3)))
    base = m @ (PORTS[1:] - PORTS[0])
    sets = [base + k * PORTS[0] for k in range(4)]
    voxels = np.concatenate(sets[:2])
    far = lambda x: np.linalg.norm(x[:, None] - voxels[None], axis=2).min(1)
    cell = np.random.default_rng(9).random((4000, 3)) @ (PORTS[1:] - PORTS[0])
    four = [int(np.isclose(np.linalg.norm(sets[(k + 1) % 4] - sets[k][len(m) // 2], axis=1), 1).sum()) for k in (0, 2)]
    return {"from a voxel to the next, in hops": 1., "from the middle of sets 2 and 3 to the nearest voxel": [float(far(s[len(m) // 2][None])[0]) for s in sets[2:]],
            "farthest of 4,000 random places": float(far(cell).max()), "neighbors one hop away in the next set, for sets 0 and 2": four}


def five(reach=3):
    """The net with five links to a place, one link as time. One kind of place sits at whole steps, the other one link further."""
    n = np.array([x for x in itertools.product(range(-reach, reach + 1), repeat=5) if sum(x) == 0])
    x = n @ FIVE
    d = np.sqrt(15) / 4
    turn = n[:, 4]
    assert np.allclose(x[:, 3], 1.25 * turn) and all(member(x[turn == k, :3] / d, -k % 4).all() for k in range(-2, 3))
    return {"a voxel lasts, in the time light takes from voxel to voxel": 1 / d, "from the end of one voxel to the start of the next four, in the same time": .25 / d,
            "links from a voxel's start back to the ends of old ones": 4, "sets of places before they repeat": 4}


def walk():
    """One tick of the published wave at every wave k: exp(i x X) exp(i y Y) exp(i z Z), with x, y, z = k over root 3, in hops of length 1."""
    X, Y, Z, one = np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1.]), np.eye(2)
    turn = lambda a, S: np.cos(a) * one + 1j * np.sin(a) * S
    tick = lambda k: turn(k[0] / np.sqrt(3), X) @ turn(k[1] / np.sqrt(3), Y) @ turn(k[2] / np.sqrt(3), Z)
    rng = np.random.default_rng(5)
    beat = lambda k: abs(np.angle(np.linalg.eigvals(tick(k)))).max()
    ways = [w / np.linalg.norm(w) for w in rng.normal(size=(200, 3))]
    speeds = [beat(1e-4 * w) / 1e-4 for w in ways]
    # its hops: the part of a tick that goes along one of the eight corners of a cube, and how much of the wave's two parts it moves
    corner = np.array(list(itertools.product((1, -1), repeat=3))) / np.sqrt(3)
    part = [(one + s[0] * np.sqrt(3) * X) @ (one + s[1] * np.sqrt(3) * Y) @ (one + s[2] * np.sqrt(3) * Z) / 8 for s in corner]
    k = rng.normal(size=3) * 3
    assert np.allclose(sum(np.exp(1j * k @ s) * m for s, m in zip(corner, part)), tick(k)) and np.allclose(tick(k) @ tick(k).conj().T, one)
    ahead = [any(np.allclose(s, p) for p in PORTS) for s in corner]; back = [any(np.allclose(s, -p) for p in PORTS) for s in corner]
    assert sum(ahead) == sum(back) == 4 and all(a != b for a, b in zip(ahead, back))
    # light waves: the tick is a whole turn, or half a turn, only if x, y, z are all whole or all half multiples of pi
    found = {}
    for m in itertools.product(range(-2, 3), repeat=3):
        k0 = np.array(m) * np.pi / 2 * np.sqrt(3)
        u = tick(k0)
        if not (np.allclose(u, one) or np.allclose(u, -one)):
            continue
        s = u[0, 0].real
        # one and the same wave if every hop gives the same phase
        name = (round(s), tuple(np.round(np.exp(1j * corner @ k0), 6)))
        grad = np.array([[np.trace(S @ (tick(k0 + 1e-6 * e) - tick(k0 - 1e-6 * e)) * s / 2e-6 / 2j).real for S in (X, Y, Z)] for e in np.eye(3)])
        found[name] = int(np.sign(np.linalg.det(grad)))
    here = np.ones(8)
    kinds = sorted((n[0], v, bool(np.allclose(n[1], here))) for n, v in found.items())
    return {"top speed, in hops a tick, slowest and fastest of 200 directions": [min(speeds), max(speeds)], "hops through the four ports, and straight back from them": [sum(ahead), sum(back)],
            "light waves: the tick on them (1 or half a turn, -1), their hand, is it the wave itself": kinds}


if __name__ == "__main__":
    # a pulse that is only handed on stays inside the tetrahedron of its ports: the shortest way out is opposite a port
    way = np.random.default_rng(3).normal(size=(200000, 3)); way /= np.linalg.norm(way, axis=1)[:, None]
    least = float((way @ PORTS.T).max(1).min())
    out = {"tables a push can set, the same without mirror images, number of moves": {
               "net with four ports that stands still, and a clock": tables(with_clock(corners(PORTS))), "plain cubes that stand still, and a clock": tables(with_clock(signed(3))),
               "plain net in four directions": tables(signed(4)), "five links to a place": tables(list(corners(FIVE)) + [-g for g in corners(FIVE)])},
           "plain net in four directions, its long diagonal as time": diagonal(), "voxels and gaps": gaps(), "five links to a place, one of them as time": five(),
           "a pulse only handed on gets, away from a port, at the most, in hops a tick": [least, 1 / 3], "light in the plain net along its diagonal, in hops a tick": 1 / np.sqrt(3),
           "published wave in ticks of real time": walk()}
    json.dump(out, open(os.path.join(HERE, "out", "ticks.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))
