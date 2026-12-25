"""Three-phase tools on a voxel's three phases: Clarke's zero, alpha and beta, the inverter's eight switch states, wye against delta, and fast flicker.
Test note: research/2026-12-25_which-three-phase-tools-fit-..._prereg.md, lines Q1525, Q1526, Q1528 and Q1529. Writes threephase.json."""
import json
import os
from itertools import permutations, product

import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.csgraph import dijkstra
from scipy.sparse.linalg import cg
from scipy.spatial import cKDTree

import od_walls

HERE = os.path.dirname(os.path.abspath(__file__))
CLARKE = np.array([[1, 1, 1], [2 ** 0.5, -(2 ** -0.5), -(2 ** -0.5)], [0, 1.5 ** 0.5, -(1.5 ** 0.5)]]) / 3 ** 0.5        # zero, alpha, beta; lengths kept
ORDERS = [np.eye(3)[list(p)] for p in permutations(range(3))]


def clarke():
    """The three phasors, their differences, and what each of color's eight waves gives to the pull between two quarks."""
    phase = [CLARKE[1:] @ e for e in np.eye(3)]
    length = [float(np.linalg.norm(p)) for p in phase]
    between = [float(np.linalg.norm(phase[i] - phase[j])) for i, j in ((0, 1), (1, 2), (2, 0))]
    waves = {}
    for k, name in ((1, "alpha"), (2, "beta")):
        waves[name] = np.diag(CLARKE[k]) / 2 ** 0.5 + 0j
    for i, j in ((0, 1), (1, 2), (0, 2)):
        for part, z in (("in step", 1), ("a quarter turn off", 1j)):
            m = np.zeros((3, 3), complex)
            m[i, j], m[j, i] = z / 2, np.conj(z) / 2
            waves["%d and %d, %s" % (i, j, part)] = m
    assert np.allclose([[np.trace(a @ b).real for a in waves.values()] for b in waves.values()], np.eye(8) / 2)        # the usual eight, all of the same length
    opposite = np.eye(3).ravel() / 3 ** 0.5                        # a quark and its opposite, no odd part left
    pair = np.array([[0, 1, 0], [-1, 0, 0], [0, 0, 0]]).ravel() / 2 ** 0.5        # two of the three quarks of a proton
    pull = {"with its opposite": {}, "two among three": {}}
    for name, m in waves.items():
        pull["with its opposite"][name] = float((opposite.conj() @ np.kron(m, m.conj()) @ opposite).real)
        pull["two among three"][name] = -float((pair.conj() @ np.kron(m, m) @ pair).real)
    total = {k: sum(v.values()) for k, v in pull.items()}
    two = {k: v["alpha"] + v["beta"] for k, v in pull.items()}
    return {"length of a phase": length, "phase to phase": between, "ratio": between[0] / length[0], "angles, degrees": [float(np.degrees(np.arctan2(p[1], p[0]))) for p in phase],
            "pull, all eight": total, "of it alpha and beta": two, "of it the six": {k: total[k] - two[k] for k in total}, "two among three over a quark and its opposite": total["two among three"] / total["with its opposite"]}


def switches():
    """The eight states of three half bridges: what a motor feels, and what the common mode is, in parts of the supply."""
    names = {0: "neutrino", 1: "anti-down", 2: "up", 3: "positron"}
    rows = []
    for state in product((0, 1), repeat=3):
        zero, alpha, beta = CLARKE @ np.array(state)
        rows.append({"state": "".join(map(str, state)), "common mode": float(zero / 3 ** 0.5), "alpha": float(alpha), "beta": float(beta), "charge": sum(state) / 3, "name": names[sum(state)]})
    return rows


def triangle(a, b, c):
    """Shortest joining of three points, and half the way round."""
    p = [np.array(x, float) for x in (a, b, c)]
    s = [np.linalg.norm(p[i] - p[j]) for i, j in ((1, 2), (2, 0), (0, 1))]
    half = sum(s) / 2
    big = max(range(3), key=lambda i: s[i])
    u, v = p[(big + 1) % 3] - p[big], p[(big + 2) % 3] - p[big]
    if u @ v <= -0.5 * np.linalg.norm(u) * np.linalg.norm(v):
        return sum(s) - s[big], half
    area = np.sqrt(max(half * (half - s[0]) * (half - s[1]) * (half - s[2]), 0))
    return np.sqrt((s[0] ** 2 + s[1] ** 2 + s[2] ** 2) / 2 + 2 * 3 ** 0.5 * area), half


def on_foam(number, side=12, count=40):
    """Whole lines through shut walls: each costs as much as its way is long. Three of them from equal corners to one voxel, against half the way round."""
    points, a, b, area, gap = od_walls.foam(number)
    n = len(points)
    g = coo_matrix((np.concatenate([gap, gap]), (np.concatenate([a, b]), np.concatenate([b, a]))), shape=(n, n)).tocsr()
    tree = cKDTree(points)
    rng = np.random.default_rng(1528 + number)
    ratios, longer, angles, free = [], [], [], []
    box = od_walls.SIDE
    while len(ratios) < count:
        q = np.linalg.qr(rng.normal(size=(3, 3)))[0]
        spots = [side / 3 ** 0.5 * (np.cos(t) * q[0] + np.sin(t) * q[1]) + box / 2 for t in (0, 2 * np.pi / 3, 4 * np.pi / 3)]
        if max(np.abs(spots[i] - spots[j]).max() for i, j in ((0, 1), (1, 2), (0, 2))) > 11.5:
            continue
        ends = [int(tree.query(s)[1]) for s in spots]
        far = dijkstra(g, indices=ends)
        whole = far.sum(axis=0)
        joint = int(whole.argmin())
        half = (far[0, ends[1]] + far[1, ends[2]] + far[2, ends[0]]) / 2
        ratios.append(float(whole[joint] / half))
        longer.append(float(far[0, ends[1]] / np.linalg.norm(points[ends[0]] - points[ends[1]])))
        way = [points[e] - points[joint] for e in ends]
        if min(np.linalg.norm(w) for w in way) > 2:
            way = [w / np.linalg.norm(w) for w in way]
            angles += [float(np.degrees(np.arccos(way[i] @ way[j]))) for i, j in ((0, 1), (1, 2), (0, 2))]
        free.append(int((whole < whole[joint] + 0.5).sum()))
    return {"foam": number, "side in voxels": side, "triangles": count, "wye over half the delta, mean, least, most": [float(np.mean(ratios)), min(ratios), max(ratios)],
            "way through the foam over the straight one": float(np.mean(longer)), "angle between two arms, mean and spread": [float(np.mean(angles)), float(np.std(angles))],
            "voxels where the joint costs less than half a voxel more": float(np.mean(free))}


def plain_three(number=1, side=8):
    """Plain walls: three loads 120 degrees apart in the alpha-beta plane against half the sum over pairs of a load and its opposite."""
    points, a, b, area, gap = od_walls.foam(number)
    n, w = len(points), area / gap
    diagonal = np.bincount(a, w, n) + np.bincount(b, w, n)
    m = coo_matrix((np.concatenate([-w, -w, diagonal]), (np.concatenate([a, b, np.arange(n)]), np.concatenate([b, a, np.arange(n)]))), shape=(n, n)).tocsr()[1:, 1:]
    tree, box = cKDTree(points), od_walls.SIDE
    ends = [int(tree.query([box / 2 + side / 3 ** 0.5 * np.cos(t), box / 2 + side / 3 ** 0.5 * np.sin(t), box / 2])[1]) for t in (0, 2 * np.pi / 3, 4 * np.pi / 3)]

    def cost(load):
        x, info = cg(m, load[1:], rtol=1e-12, atol=0, maxiter=20000, M=diags(1 / diagonal[1:]))
        assert info == 0
        return float(load[1:] @ x / 2)

    one = [np.eye(n)[e] - 1 / n for e in ends]
    alone = [cost(x) for x in one]
    phasors = [np.array([np.cos(t), np.sin(t)]) for t in (0, 2 * np.pi / 3, 4 * np.pi / 3)]
    three = sum(cost(sum(p[k] * x for p, x in zip(phasors, one))) for k in range(2)) - sum(alone)
    pairs = sum(cost(one[i] - one[j]) - alone[i] - alone[j] for i, j in ((0, 1), (1, 2), (2, 0)))
    return {"three loads less each alone": three, "half the sum over pairs": pairs / 2}


def sheet(fine=40, turns=4000):
    """Lines that may thin out at will: the least sum of |flow| with three loads 120 degrees apart in the alpha-beta plane at the corners of a triangle with side one, and with two opposite loads.
    The way of Chambolle and Pock; the flow gives a cost from above, the voltage one from below. Lengths in steps of the net, fine steps to a side."""
    n = 2 * fine + 1
    out = {}
    middle = (n - 1) / 2
    at = [(int(round(middle + np.cos(t) / 3 ** 0.5 * fine)), int(round(middle + np.sin(t) / 3 ** 0.5 * fine))) for t in (0, 2 * np.pi / 3, 4 * np.pi / 3)]

    def slope(v):
        d = np.zeros((2, 2, n, n))
        d[0, :, :-1] = v[:, 1:] - v[:, :-1]
        d[1, :, :, :-1] = v[:, :, 1:] - v[:, :, :-1]
        return d

    def load(d):                      # what a flow leaves behind: minus the slope's mirror
        r = np.zeros((2, n, n))
        r[:, :-1] += d[0, :, :-1]
        r[:, 1:] -= d[0, :, :-1]
        r[:, :, :-1] += d[1, :, :, :-1]
        r[:, :, 1:] -= d[1, :, :, :-1]
        return r

    for name in ("two", "three"):
        rho = np.zeros((2, n, n))
        if name == "two":
            rho[0][at[1]], rho[0][at[2]] = 1, -1
            side = np.hypot(at[1][0] - at[2][0], at[1][1] - at[2][1])
        else:
            for p, t in zip(at, (0, 2 * np.pi / 3, 4 * np.pi / 3)):
                rho[:, p[0], p[1]] = np.cos(t), np.sin(t)
            side = np.mean([np.hypot(at[i][0] - at[j][0], at[i][1] - at[j][1]) for i, j in ((1, 2), (0, 1), (0, 2))])
        flow, volt = np.zeros((2, 2, n, n)), np.zeros((2, n, n))
        ahead = volt
        for_flow, for_volt = 0.35 / 20, 0.35 * 20          # their product times 8, the net's stiffest pattern, stays under one
        for _ in range(turns):
            g = flow - for_flow * slope(ahead)
            size = np.sqrt((g ** 2).sum(axis=(0, 1)))
            flow = g * np.maximum(1 - for_flow / np.maximum(size, 1e-300), 0)
            new = volt + for_volt * (rho - load(flow))
            ahead, volt = 2 * new - volt, new
        above = float(np.sqrt((flow ** 2).sum(axis=(0, 1))).sum())
        steep = float(np.sqrt((slope(volt) ** 2).sum(axis=(0, 1))).max())
        out[name] = {"cost, from the flow": float(above / side), "cost, from the voltage": float(abs((rho * volt).sum()) / max(steep, 1) / side), "load not yet carried": float(np.abs(load(flow) - rho).sum())}
        out[name + ", flow"] = np.round(np.sqrt((flow ** 2).sum(axis=(0, 1))), 4).tolist() if name == "three" else None
    return {k: v for k, v in out.items() if v is not None}


def reach(kicks):
    """How many directions small turns in these kicks add up to, done one after another in any order; the turn of all three phases alike is left out."""
    kept, todo, every = [], [], []

    def add(m):
        m = m - np.trace(m) / 3 * np.eye(3)
        v = np.concatenate([m.real.ravel(), m.imag.ravel()])
        for k in kept:
            v = v - (v @ k) * k
        if np.linalg.norm(v) < 1e-9:
            return False
        kept.append(v / np.linalg.norm(v))
        return True

    for k in kicks:
        if add(k):
            todo.append(k)
    every = list(todo)
    while todo:
        fresh = []
        for x in todo:
            for y in list(every):
                c = x @ y - y @ x
                if np.linalg.norm(c) > 1e-9 and add(c / np.linalg.norm(c)):
                    fresh.append(c / np.linalg.norm(c))
        every += fresh
        todo = fresh
    return len(kept)


def turn(h):
    """The turn that a kick h, kept on, adds up to."""
    e, u = np.linalg.eigh(h)
    return (u * np.exp(-1j * e)) @ u.conj().T


def flicker():
    swap = {(i, j): np.eye(3)[[{i: j, j: i}.get(k, k) for k in range(3)]] for i, j in ((0, 1), (1, 2), (0, 2))}
    couple = {k: np.where(np.eye(3) == 1, 0, m) for k, m in swap.items()}
    ahead = np.diag([1.0, 0, 0])
    sets = {"three swaps": list(swap.values()), "two swaps": list(swap.values())[:2], "three swaps, one side's phase free to run ahead": [*swap.values(), ahead], "three couplers": list(couple.values()), "two couplers": list(couple.values())[:2],
            "two couplers, one side's phase free to run ahead": [*list(couple.values())[:2], ahead], "alpha and beta alone": [np.diag(CLARKE[1]), np.diag(CLARKE[2])]}
    out = {"directions reached, of 8": {k: reach([1j * m for m in v]) for k, v in sets.items()}}
    # by chance: what is left of zero, alpha and beta after an average over orders
    rows = {}
    for name, chance in (("all six alike", np.full(6, 1 / 6)), ("nine times in ten as it was", np.array([0.9, 0.02, 0.02, 0.02, 0.02, 0.02])), ("half the time two sides traded", np.array([0.5, 0.5, 0, 0, 0, 0]))):
        m = CLARKE @ sum(p * o for p, o in zip(chance, ORDERS)) @ CLARKE.T
        rows[name] = {"zero": float(m[0, 0]), "alpha and beta, longest and shortest": [float(x) for x in np.linalg.svd(m[1:, 1:])[1]]}
    out["by chance"] = rows
    # with the phase kept: a turn in a direction drawn at random, put together from moments of the four kicks
    rng = np.random.default_rng(1529)
    parts, kicks = rng.normal(size=4), [*swap.values(), ahead]
    aim = turn(sum(p * k for p, k in zip(parts, kicks)))
    miss = {}
    for moments in (1, 10, 100, 1000):
        step = np.eye(3)
        for p, k in zip(parts, kicks):
            step = turn(p * k / moments) @ step
        miss[str(moments)] = float(np.linalg.norm(np.linalg.matrix_power(step, moments) - aim))
    out["with the phase kept, how far off by the number of rounds"] = miss
    return out


def main():
    out = {"clarke": clarke(), "switch states": switches()}
    rng = np.random.default_rng(3)
    many = [triangle(*rng.normal(size=(3, 3))) for _ in range(20000)]
    equal = triangle((0, 0, 0), (1, 0, 0), (0.5, 0.75 ** 0.5, 0))
    out["wye over half the delta"] = {"equal sides": float(equal[0] / equal[1]), "most and least of 20,000 triangles drawn at random": [float(max(a / b for a, b in many)), float(min(a / b for a, b in many))], "three in a row": 1.0}
    out["whole lines on the foam"] = [on_foam(1), on_foam(2)]
    out["plain walls"] = plain_three()
    out["lines that may thin out, in sides"] = {"net of 40 steps to a side": sheet(40, 4000), "net of 20": {k: v for k, v in sheet(20, 6000).items() if k in ("two", "three")}}
    out["flicker"] = flicker()
    for k, v in out.items():
        print(k, "|", json.dumps(v)[:1500], flush=True)
    json.dump(out, open(os.path.join(HERE, "threephase.json"), "w"))


if __name__ == "__main__":
    main()
