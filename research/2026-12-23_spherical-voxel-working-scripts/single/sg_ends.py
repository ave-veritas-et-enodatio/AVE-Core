"""The end of a two-wire line, free to stand any way in space, on a cubic grain finer than a voxel: how many electrons without weight does it leave?

Usage: sg_ends.py <command> [arguments] <folder for the output>
  states                            the four lowest states of an end and what its directions do in them (Q429)
  random <media> <part>             media drawn at random: the whole number, for a shared flow and for an electric current (Q430)
  first <media> <part>              plain media: which weightless wave comes first as the cost of an end falls (Q431)
  wall <flow> <points> <deep> <keep>  a flat wall between two costs, each side <deep> grains thick; flow: shared, electric, or still (shared, no sliding or stepping) (Q432)
  window                            at which costs more waves without weight would come (added after)
  net <m> <keep> <flow> <reach>     the balanced four-port surface, all levels within reach (in v/R) of nought at the middle (Q433, Q434)
  zone <m> <q> <part> <of>          the lowest level at the other places of a grid of q x q x q (Q433)
  skin <m> <share> <core> <reach>   an end costs less than nothing only in a skin under the voxels' surface; core is the share of space inside it (Q435)
  thickness <m>                     how thick such skins are, in grains (added after)
  flows <part> <of>                 a shared flow and an electric current at once (Q436)
m is twice the number of grains in a voxel radius. keep: full (all 24 ways to stand) or short (the four lowest).
Energies are in units of D/3, lengths in grains, levels on the net also in v/R with v = 1.

An end stands as a frame with three directions: m (axis 1, the strip's normal), f (axis 2, the way the flow runs where it turns round), N (axis 3, the way
its line leaves), m = f x N. Frames are kept as 2 x 2 matrices g of the rotation group taken twice, and a state changes sign when g does: that is the rule that
a full twist counts minus. A move takes an end from place x and frame g to x + g.b and g.h."""
import itertools, json, math, os, sys
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import LinearOperator, eigsh

HERE = os.path.dirname(os.path.abspath(__file__))
SIGMA = [np.array(s, complex) for s in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
SPOTS = {"at rest": (0, 0, 0), "three with one half wave": (1, 0, 0), "three with two": (1, 1, 0), "shortest": (1, 1, 1)}  # places that turning inside out leaves alone, times pi
STEPS = [(0, 0, 0)] + [tuple(int(s * (i == a)) for i in range(3)) for a in range(3) for s in (1, -1)]
PLAIN = dict(turn=(6.0, 6.0, 6.0), slide=1.0, step=(1.0, 1.0), pair=3.0, shared=0.5, electric=0.0)  # turning about m, f, N; stepping along m, f


# ---------------------------------------------------------------- frames

def turn(axis, degrees):
    a = math.radians(degrees) / 2
    return math.cos(a) * np.eye(2) - 1j * math.sin(a) * SIGMA[axis - 1]


def solid(g):
    """The turn of space that a 2 x 2 matrix stands for."""
    return np.array([[(np.trace(SIGMA[i] @ g @ SIGMA[a] @ g.conj().T) / 2).real for a in range(3)] for i in range(3)])


def all_frames():
    """The 48 matrices of the turns of a cube, taken twice, and one of each pair g, -g to stand for the 24 frames."""
    todo, found = [np.eye(2, dtype=complex)], [np.eye(2, dtype=complex)]
    while todo:
        g = todo.pop()
        for axis in (1, 2, 3):
            n = g @ turn(axis, 90)
            if not any(abs(n - o).max() < 1e-9 for o in found):
                found.append(n)
                todo.append(n)
    keep = []
    for g in found:
        if not any(abs(g + o).max() < 1e-9 for o in keep):
            keep.append(g)
    assert len(found) == 48 and len(keep) == 24
    return keep


FRAMES = all_frames()
TURNS = [np.rint(solid(g)).astype(int) for g in FRAMES]


def look(g):
    """Number of a frame and the sign it carries."""
    for i, o in enumerate(FRAMES):
        if abs(g - o).max() < 1e-9:
            return i, 1
        if abs(g + o).max() < 1e-9:
            return i, -1
    raise ValueError


TIMES = [[look(g @ h) for h in FRAMES] for g in FRAMES]                                         # g.h for all pairs
IN_PLANE = turn(1, 180)                                                                         # inside out: N and f reverse, m stays
ALONG = turn(3, 180)                                                                            # time backward: f and m reverse, N stays


def right(h):
    """What a turn of the frame about its own directions does to the 24 states."""
    out = np.zeros((24, 24))
    for i, g in enumerate(FRAMES):
        j, s = look(g @ h)
        out[j, i] = s
    return out


FOUR = np.array([[g[s, u] for s in range(2) for u in range(2)] for g in FRAMES]) / math.sqrt(12)  # the four states of spin one half; rows: frames


# ---------------------------------------------------------------- media

def moves_of(medium, sign):
    """The plain moves of an end of one charge: (step in the end's own directions, turn, strength)."""
    phase = math.radians(90) * (medium["shared"] + sign * medium["electric"])
    out = []
    for axis, strength in zip((1, 2, 3), medium["turn"]):
        for way in (1, -1):
            out.append(((0, 0, 0), turn(axis, 90 * way), strength * (np.exp(1j * way * phase) if axis == 1 else 1)))
    for axis, strength in ((3, medium["slide"]), (1, medium["step"][0]), (2, medium["step"][1])):
        for way in (1, -1):
            out.append((tuple(way * (i == axis - 1) for i in range(3)), np.eye(2), strength))
    return out


def pieces(medium, keep="full"):
    """The medium as blocks: for each step d the matrix that takes the states at x to those at x + d. First the minus ends, then the plus ends read as
    places that a minus end has left. The cost of an end is left out; it enters as plus on the first half and minus on the second."""
    out = {d: np.zeros((48, 48), complex) for d in STEPS}
    for b, h, t in moves_of(medium, 1):                                                         # minus ends
        for i, R in enumerate(TURNS):
            j, s = look(FRAMES[i] @ h)
            out[tuple(R @ b)][j, i] -= t * s
    for b, h, t in moves_of(medium, -1):                                                        # plus ends: the transposed moves, with the other sign
        for i, R in enumerate(TURNS):
            j, s = look(FRAMES[i] @ h)
            out[tuple(-(R @ b))][24 + i, 24 + j] += t * s
    for i, R in enumerate(TURNS):                                                               # a straight strip one step long, minus end in frame g, plus end in g turned by half in the plane
        j, s = look(FRAMES[i] @ IN_PLANE)
        d = R @ (0, 0, 1)
        out[tuple(-d)][i, 24 + j] -= medium["pair"] * s
        out[tuple(d)][24 + j, i] -= medium["pair"] * s
    if keep == "short":
        W = np.kron(np.eye(2), FOUR)
        out = {d: W.conj().T @ B @ W for d, B in out.items()}
    return out


def at(blocks, k, cost=0.0):
    """The medium for one wave number, with one cost everywhere."""
    n = len(blocks[(0, 0, 0)])
    return sum(B * np.exp(-1j * np.dot(k, d)) for d, B in blocks.items()) + cost * np.kron(np.diag([1, -1]), np.eye(n // 2))


def hold(medium):
    """The hold of a minus and of a plus end's spin on the flow."""
    return [math.sqrt(2) * medium["turn"][0] * math.sin(math.radians(90) * (medium["shared"] + s * medium["electric"])) for s in (1, -1)]


def bottom(medium):
    """What has to be added to the cost so that it is counted from an end at rest without pair-making (shared flow only)."""
    a = math.radians(90) * medium["shared"]
    T = medium["turn"]
    return math.sqrt(2) * (T[1] + T[2] + T[0] * (math.cos(a) + math.sin(a))) + 2 * (medium["slide"] + sum(medium["step"]))


def cost_for(medium, level):
    """The cost without pair-making, counted from the frames' own zero, at which an end at rest costs `level` with pair-making; for a shared flow, worked by hand in the test note."""
    M, D = hold(medium)[0], medium["pair"]
    return math.sqrt((M + level) ** 2 - D ** 2) - M + bottom(medium)


# ---------------------------------------------------------------- Q429

def run_states(folder):
    free = dict(PLAIN, shared=0.0)
    e, u = np.linalg.eigh(sum(-t * right(h) for b, h, t in moves_of(free, 1) if b == (0, 0, 0)))
    four = u[:, abs(e - e[0]) < 1e-9]
    same = float(abs(four @ four.conj().T - FOUR @ FOUR.conj().T).max())
    act = lambda axis, i: 3 * FOUR.conj().T @ (np.array([R[i, axis - 1] for R in TURNS])[:, None] * FOUR)  # three times a direction of the end, within the four
    flow, normal, line = [[act(a, i) for i in range(3)] for a in (2, 1, 3)]
    beta = FOUR.conj().T @ (1j * right(IN_PLANE)) @ FOUR                                          # inside out, with the factor that makes its square one
    spin = [-0.5j * sum(np.sign((j - i) * (l - i) * (l - j)) * flow[j] @ flow[l] for j in range(3) for l in range(3) if len({i, j, l}) == 3) for i in range(3)]
    one = np.eye(4)
    miss = {"directions of the flow anticommute and square to one": max(abs(flow[i] @ flow[j] + flow[j] @ flow[i] - 2 * (i == j) * one).max() for i in range(3) for j in range(3)),
            "inside out anticommutes with them and squares to one": max([abs(beta @ beta - one).max()] + [abs(beta @ f + f @ beta).max() for f in flow])}
    best = lambda want, have: min((max(abs(c * w - h).max() for w, h in zip(want, have)), c) for c in (1, -1))
    miss["normal is the magnetic moment, beta times spin"], _ = best([beta @ s for s in spin], normal)
    miss["line is an electric moment, i beta times velocity"], _ = best([1j * beta @ f for f in flow], line)
    whole = []                                                                                    # the same spin read off a turn of space by a quarter
    for i in range(3):
        L = np.zeros((24, 24))
        for n, g in enumerate(FRAMES):
            j, s = look(turn(i + 1, 90) @ g)
            L[j, n] = s
        Q = FOUR.conj().T @ L @ FOUR
        whole.append(min(abs(Q - (math.cos(math.pi / 4) * one - c * 1j * math.sin(math.pi / 4) * spin[i])).max() for c in (1, -1)))
    miss["a turn of space acts as this spin of one half"] = max(whole)
    back = right(ALONG)
    miss["time backward twice is minus one"] = abs(back @ back + np.eye(24)).max()
    pairs = {}
    for name, medium in (("shared flow", PLAIN), ("electric current", dict(PLAIN, shared=0.0, electric=0.5))):
        sign = 1
        for charge in (1, -1):
            e1, u1 = np.linalg.eigh(sum(-t * right(h) for b, h, t in moves_of(medium, charge)))
            low = u1[:, abs(e1 - e1[0]) < 1e-9]
            assert low.shape[1] == 2
            p = low.conj().T @ right(IN_PLANE) @ low
            assert abs(p - p[0, 0] * np.eye(2)).max() < 1e-9 and abs(abs(p[0, 0]) - 1) < 1e-9
            sign = sign * p[0, 0]
        pairs[name] = [float(sign.real), float(sign.imag)]
    # the strip that comes out of nothing is the same strip after turning inside out, so a pair counts by the product of its two ends
    r = {"levels of an end that turns freely": np.unique(e.round(9)).tolist(), "states at the lowest": int(four.shape[1]), "they are the four of spin one half": same,
         "worst miss": {k: float(v) for k, v in miss.items()}, "two lightest ends at rest, turned inside out": pairs, "medium against the formulas of the test note, worst of 200 waves and costs": against_the_formulas()}
    save(folder, "states", r)


def against_the_formulas():
    """The four lowest states of both charges: levels of the medium against the two formulas worked by hand."""
    rng, worst = np.random.default_rng(1), {}
    for name, flow in (("shared flow", "shared"), ("electric current", "electric")):
        medium = flow_of(flow)
        blocks, D, reach, worst[name] = pieces(medium, "short"), medium["pair"], medium["slide"] + sum(medium["step"]), 0.0
        M = hold(PLAIN)[0]
        for _ in range(200):
            k, K = rng.uniform(-math.pi, math.pi, 3), rng.uniform(-8, 3)
            A, c, s2 = M + K + 2 / 3 * reach * (1 - np.cos(k)).sum(), np.cos(k).sum() / 3, (np.sin(k) ** 2).sum() * (D / 3) ** 2
            one, two = (D ** 2 * c ** 2, s2) if flow == "shared" else (s2, D ** 2 * c ** 2)
            want = [s * math.sqrt((M - w * math.sqrt(A * A + one)) ** 2 + two) for w in (1, -1) for s in (1, -1) for _ in range(2)]
            worst[name] = max(worst[name], float(abs(np.linalg.eigvalsh(at(blocks, k, K + bottom(PLAIN))) - np.sort(want)).max()))
    return worst


# ---------------------------------------------------------------- Q430

def random_lists(rng):
    """Strengths for every step and every turn: a list for moves and one for pairs, before any likeness is imposed. Entry [step][frame], with minus for minus the frame."""
    size = np.array([1.0] + [math.exp(-1)] * 6)[:, None]
    return [(rng.normal(size=(7, 24)) + 1j * rng.normal(size=(7, 24))) * size for _ in range(2)]


def shuffle(make):
    """The change of a list under (b, h) -> make(b, h), as places and signs."""
    where = np.zeros((7, 24, 2), int)
    sign = np.zeros((7, 24))
    for a, b in enumerate(STEPS):
        for i, h in enumerate(FRAMES):
            c, g = make(np.array(b), h)
            j, s = look(g)
            where[a, i] = STEPS.index(tuple(int(x) for x in np.rint(c))), j
            sign[a, i] = s
    return lambda t: sign * t[where[..., 0], where[..., 1]]


def likenesses():
    back = lambda b, h: (-solid(h).T @ b, h.conj().T)
    time = shuffle(lambda b, h: (solid(ALONG).T @ b, ALONG.conj().T @ h @ ALONG))
    out = shuffle(lambda b, h: (-solid(IN_PLANE).T @ b, IN_PLANE.conj().T @ h @ IN_PLANE))
    both = shuffle(back)
    swap = shuffle(lambda b, h: (lambda c, g: (solid(ALONG).T @ c, ALONG.conj().T @ g @ ALONG))(*back(b, h)))
    # an untwisted strip is left as it is by all of them; that fixes the signs for pairs
    move = [lambda t: both(t).conj(), lambda t: time(t).conj(), out]
    pair = {"shared flow": [lambda t: -time(t).conj(), out, lambda t: -both(t)], "electric current": [lambda t: -time(t).conj(), out, lambda t: swap(t)]}
    return move, pair


def fold():
    """For each of the four places, the matrices that turn a list of moves, and a list of pairs, into a 24 x 24 block."""
    maps = {}
    for name, spot in SPOTS.items():
        M = np.zeros((24, 24, 7, 24))
        for i, R in enumerate(TURNS):
            for h in range(24):
                j, s = TIMES[i][h]
                for a, b in enumerate(STEPS):
                    M[j, i, a, h] += s * (-1) ** int(np.dot(spot, R @ b))
        maps[name] = M.reshape(576, 168)
    return maps


def filled_signs(H):
    """Pairs of filled levels that change sign when turned inside out; the gap at this place."""
    P = np.kron(np.eye(2), 1j * right(IN_PLANE))
    e, u = np.linalg.eigh(H)
    f = u[:, :24]
    n = (24 - np.trace(f.conj().T @ P @ f).real) / 2
    return n / 2, float(e[24] - e[23])


def run_random(media, part, folder):
    rng = np.random.default_rng([20261224, 9, part])
    move, pair = likenesses()
    maps = fold()
    P = np.kron(np.eye(2), right(IN_PLANE))
    out = {}
    pair["plus and minus not alike"] = pair["shared flow"][:2]                                    # added after: only time backward and inside out are kept
    for flow in pair:
        odd, open_, gaps, worst = 0, 0, [], 0.0
        for n in range(media):
            t, d = random_lists(rng)
            for f in move:
                t = (t + f(t)) / 2
            for f in pair[flow]:
                d = (d + f(d)) / 2
            worst = max([worst] + [abs(t - f(t)).max() for f in move] + [abs(d - f(d)).max() for f in pair[flow]])
            plus = t if flow == "shared flow" else t.conj()
            if flow == "plus and minus not alike":
                plus, _ = random_lists(rng)                                                       # the plus ends get strengths of their own
                for f in move:
                    plus = (plus + f(plus)) / 2
            signs, here = {}, []
            for name in SPOTS:
                E, F, X = [(maps[name] @ v.reshape(-1)).reshape(24, 24) for v in (t, plus, d)]
                H = np.block([[E, X.T], [X.conj(), -F.T]])                                       # X as a list maps frame g of the minus end to g.h of the plus end
                worst = max(worst, abs(H - H.conj().T).max(), abs(P @ H @ P.T - H).max())
                signs[name], gap = filled_signs(H)
                assert abs(signs[name] - round(signs[name])) < 1e-6, (signs[name], gap)
                here.append(gap)
            gaps.append(min(here))
            if gaps[-1] < 1e-9:                                                                   # a level with room for four is half full: no whole number (only where plus and minus are not alike)
                open_ += 1
                continue
            total = signs["at rest"] + 3 * signs["three with one half wave"] + 3 * signs["three with two"] + signs["shortest"]
            odd += int(round(total)) % 2
        out[flow] = {"media": media, "without a gap": open_, "odd": odd, "least gap of the others at the places used": min(g for g in gaps if g >= 1e-9), "worst miss of a likeness": float(worst)}
    save(folder, "random_%d" % part, out)


# ---------------------------------------------------------------- Q431

def rule(medium):
    """The rule of the test note: which weightless wave comes first as the cost falls."""
    M, D, reach = hold(medium)[0], medium["pair"], medium["slide"] + sum(medium["step"])
    came = {}
    for n, name in enumerate(SPOTS):
        c = 1 - 2 * n / 3
        if M > D * abs(c):
            came[name] = math.sqrt(M ** 2 - (D * c) ** 2) - M - 4 * n * reach / 3
    return max(came, key=came.get) if came else "none", came


def crossings(blocks, spot, zero):
    """All costs at which a level passes nought at this place (counted as `zero` says), the largest first."""
    H = at(blocks, math.pi * np.array(spot))
    n = len(H) // 2
    w = np.linalg.eigvals(-np.kron(np.diag([1, -1]), np.eye(n)) @ H)
    return np.sort(w[abs(w.imag) < 1e-5 * (1 + abs(w))].real)[::-1] - zero


def run_first(media, part, folder):
    rng = np.random.default_rng([20261224, 31, part])
    rows, right_ones = [], 0
    for n in range(media):
        f = 3.0 ** rng.uniform(-1, 1, 7)
        medium = dict(turn=tuple(6 * f[:3]), slide=f[3], step=tuple(f[4:6]), pair=3 * f[6], shared=rng.uniform(0.1, 0.9), electric=0.0)
        blocks, zero = pieces(medium), bottom(medium)
        said, _ = rule(medium)
        seen = {}
        for name, spot in SPOTS.items():
            c = crossings(blocks, spot, zero)
            if len(c):
                above, below = (filled_signs(at(blocks, math.pi * np.array(spot), c[0] + way * max(1e-3, 1e-3 * abs(c[0])) + zero))[0] for way in (1, -1))
                seen[name] = (float(c[0]), abs(above - below))                                    # one pair of levels changes sign at a single wave
        found = max(seen, key=lambda s: seen[s][0]) if seen else "none"
        good = found == said and (found == "none" or round(seen[found][1]) == 1)
        right_ones += good
        rows.append(dict({k: (list(v) if isinstance(v, tuple) else v) for k, v in medium.items()}, hold=hold(medium)[0], rule=said, found=found, pairs_of_levels_that_change=(seen[found][1] if seen else 0),
                         cost_there=(seen[found][0] if seen else None), agree=bool(good)))
    kinds = {}
    for r in rows:
        key = r["rule"] + " / " + r["found"]
        kinds[key] = kinds.get(key, 0) + 1
    save(folder, "first_%d" % part, {"media": media, "agree": right_ones, "rule / found": kinds, "rows": rows})


# ---------------------------------------------------------------- Q432

def run_wall(flow, points, deep, keep, folder):
    """A layer of each side by turns, so there are two walls, alike but for their hand."""
    medium = dict(PLAIN)
    costs = [cost_for(PLAIN, level) for level in (0.5, -0.5)]
    if flow == "electric":
        medium.update(shared=0.0, electric=PLAIN["shared"])                                      # the same strengths, the same costs without pair-making
    if flow == "still":
        medium.update(slide=0.0, step=(0.0, 0.0))
        costs = [cost_for(medium, level) for level in (0.5, -0.5)]
    layers = 2 * deep
    ring = sp.csr_matrix(np.roll(np.eye(layers), 1, axis=0))
    along = {0: sp.identity(layers), 1: ring, -1: ring.T}
    blocks = pieces(medium, keep)
    parts = [(d, sp.csr_matrix(sp.kron(along[d[2]], sp.csr_matrix(B)))) for d, B in blocks.items()]
    cost = sp.kron(sp.diags(np.repeat(costs, deep)), sp.diags(np.repeat([1, -1], len(blocks[(0, 0, 0)]) // 2)))

    medium_at = lambda kx, ky: cost + sum(B * np.exp(-1j * (kx * d[0] + ky * d[1])) for d, B in parts)

    def near(kx, ky, n):
        """The n levels nearest nought. All levels are worked if the layers are thin, only those near nought if they are thick."""
        H = medium_at(kx, ky)
        e = np.linalg.eigvalsh(H.toarray()) if deep <= 24 else eigsh(sp.csc_matrix(H), 12, sigma=1e-4, tol=1e-10, v0=np.random.default_rng(1).normal(size=H.shape[0]), return_eigenvectors=False)
        return sorted(abs(e))[:n]

    out = {"flow": flow, "costs without pair-making, as with a shared flow": [float(c - bottom(PLAIN if flow == "electric" else medium)) for c in costs], "grains to each side": deep, "ways to stand": keep}
    out["at rest"] = near(0, 0, 10)
    out["at the shortest wave"] = near(math.pi, math.pi, 10)
    out["with one half wave"] = near(math.pi, 0, 10)
    if flow != "electric":                                                                        # there no wave without weight is there to have a top speed
        out["speed along 0, 22.5, 45 degrees"] = [near(0.1 * math.cos(a), 0.1 * math.sin(a), 1)[0] / 0.1 for a in np.radians((0, 22.5, 45))]
    if deep <= 24:
        e, u = np.linalg.eigh(medium_at(0, 0).toarray())
        four = u[:, np.argsort(abs(e))[:4]]
        out["where the four waves nearest nought sit at rest, grain by grain, for each wall"] = ((abs(four) ** 2).reshape(layers, -1).sum(1) / 2).tolist()
    rows = []
    for i in range(points // 2 + 1):
        for j in range(i + 1):                                                                    # the rest follows from the turns and mirrors of the wall
            k = 2 * math.pi / points * np.array((i, j))
            rows.append((float(np.linalg.norm(k)), near(*k, 1)[0], i, j))
    out["points a side"] = points
    out["the least level along the slant, from rest to the shortest wave"] = [(math.sqrt(2) * t, near(t, t, 1)[0]) for t in np.linspace(0, math.pi, 46)]
    out["least level anywhere"] = min(r[1] for r in rows)
    out["least level further than 0.5 from rest"] = min(r[1] for r in rows if r[0] > 0.5)
    out["places with a level within 0.02 of nought"] = [[r[2], r[3]] for r in rows if r[1] < 0.02]
    out["rows"] = rows
    save(folder, "wall_%s_%d_%d_%s" % (flow, points, deep, keep), out)


def run_window(folder):
    """Added after: the first cost, as it falls, at which a weightless wave comes at each of the four kinds of place."""
    out = {}
    for name, medium in (("as used", dict(PLAIN)), ("no sliding or stepping", dict(PLAIN, slide=0.0, step=(0.0, 0.0)))):
        M, D = hold(medium)[0], medium["pair"]
        for keep in ("full", "short"):
            first = {spot: float(crossings(pieces(medium, keep), place, bottom(medium))[0]) for spot, place in SPOTS.items()}
            out["%s, %s" % (name, keep)] = {spot: {"cost without pair-making": K, "cost at rest": math.sqrt((M + K) ** 2 + D ** 2) - M if M + K > 0 else None} for spot, K in first.items()}
    # a lone end at rest gains twice the sliding strength, so this much more of it on one side makes the difference between plus and minus one half
    out["more sliding strength that takes the cost from plus to minus one half"] = (cost_for(PLAIN, 0.5) - cost_for(PLAIN, -0.5)) / 2
    save(folder, "window", out)


# ---------------------------------------------------------------- the four-port net

def grain_points(m):
    """The net's grain points and its balanced surface, from the folder of another step."""
    sys.path.insert(0, os.path.join(HERE, "..", "sides"))
    from sd_medium import Medium
    return Medium(m, 1.0)


class Net:
    """A medium whose cost of an end changes from place to place on the four-port net, split by the operator that turns every level over (time backward and
    plus for minus together). Its levels are then plus and minus the singular values of one block, half as large as the medium."""

    def __init__(self, m, medium, keep):
        self.s, self.m, self.R = grain_points(m), m, m / 2
        self.medium, blocks = medium, pieces(medium, keep)
        n = len(blocks[(0, 0, 0)])
        flip = self.turned_over(blocks, n)
        w, V = np.linalg.eigh(flip)
        assert abs(abs(w) - 1).max() < 1e-9
        self.up, self.down = [self.sparse_basis(V[:, abs(w - s) < 1e-9], flip, s) for s in (1, -1)]
        charge = np.kron(np.diag([1.0, -1]), np.eye(n // 2))
        assert max(max(abs(self.up.conj().T @ B @ self.up).max(), abs(self.down.conj().T @ B @ self.down).max()) for B in list(blocks.values()) + [charge]) < 1e-9
        clean = lambda B: np.where(abs(B) < 1e-12, 0, B)
        self.blocks = {d: sp.csr_matrix(clean(self.down.conj().T @ B @ self.up)) for d, B in blocks.items()}
        self.charge = sp.csr_matrix(clean(self.down.conj().T @ charge @ self.up))
        inside = np.kron(np.eye(2), 1j * right(IN_PLANE))
        if keep == "short":
            W = np.kron(np.eye(2), FOUR)
            inside = W.conj().T @ inside @ W
        self.mirror = clean(self.up.conj().T @ inside @ self.down)                                # turned inside out trades the two halves, if the flow is shared
        self.trades = abs(self.mirror @ self.mirror.conj().T - np.eye(n // 2)).max() < 1e-9
        places = self.s.index(-m // 2 - self.s.n)
        self.places = sp.csr_matrix((np.ones(self.s.N), (np.arange(self.s.N), places)), (self.s.N, self.s.N))

    def turned_over(self, blocks, n):
        """The matrix U with U B U* = -B for every block and for the charge, found from the medium's own likenesses: time backward, then plus for minus."""
        back = np.kron(np.diag([1, -1]), right(ALONG))                                            # time backward on both charges
        shared = np.kron([[0, 1], [1, 0]], np.eye(24))
        electric = np.kron(np.array([[0, 1], [-1, 0]]), right(ALONG))
        for swap in (shared, electric):
            U = swap @ back.conj()
            if n == 8:
                W = np.kron(np.eye(2), FOUR)
                U = W.conj().T @ U @ W
            if max(abs(U @ B @ U.conj().T + B).max() for B in blocks.values()) < 1e-9:
                q = U @ U
                assert abs(q - q[0, 0] * np.eye(n)).max() < 1e-9
                return U / np.sqrt(complex(q[0, 0]))
        raise ValueError("no such likeness")

    @staticmethod
    def sparse_basis(V, flip, s):
        """States with few parts that span the same half: a plain state plus or minus the one it is turned into."""
        n = len(flip)
        out = []
        for i in range(n):
            v = (np.eye(n)[:, i] + s * flip[:, i]).astype(complex)
            for o in out:
                v = v - o * (o.conj() @ v)
            if np.linalg.norm(v) > 1e-6:
                out.append(v / np.linalg.norm(v))
        out = np.array(out).T
        assert out.shape == V.shape and abs(out @ out.conj().T - V @ V.conj().T).max() < 1e-9
        return out

    def cost(self, level):
        """The cost to enter in the medium for a wanted cost at rest, place by place."""
        M, D = hold(self.medium)[0], self.medium["pair"]
        like = dict(self.medium, shared=self.medium["shared"] + self.medium["electric"], electric=0.0)  # an electric current gets the costs of the shared flow of the same strength
        return np.sqrt((M + level) ** 2 - D ** 2) - M + bottom(like)

    def rate(self, level, k=(0, 0, 0)):
        """The block for one wave number."""
        N = self.s.N
        out = sp.kron(sp.identity(N), self.blocks[(0, 0, 0)]) + sp.kron(sp.diags(self.cost(level)), self.charge)
        for a in range(3):
            d = tuple(int(i == a) for i in range(3))
            hop = self.s.step[a].T * np.exp(-1j * k[a])
            out = out + sp.kron(hop, self.blocks[d]) + sp.kron(hop.conj().T, self.blocks[tuple(-x for x in d)])
        out = sp.csr_matrix(out)
        out.eliminate_zeros()
        return out

    def signed(self, level, cut):
        """All levels within `cut` of nought at the middle, with their sign under turning inside out; each stands for one level up and one down. Needs a shared flow."""
        assert self.trades
        K = sp.csr_matrix(sp.kron(self.places, sp.csr_matrix(self.mirror)) @ self.rate(level))
        K.eliminate_zeros()
        assert abs(K - K.conj().T).max() < 1e-9
        return within(K, K, K, cut)

    def least(self, level, k):
        """The level nearest nought at any place, without sign, by Lanczos on the square."""
        D = self.rate(level, k)
        B = sp.csr_matrix(D.conj().T)
        n, g = D.shape[1], np.random.default_rng(0)
        lift = 0.04                                                                               # the search stops at a miss of tol times the level, so it is lifted off nought
        e = eigsh(LinearOperator((n, n), matvec=lambda v: B @ (D @ v) + lift * v, dtype=complex), 1, which="SA", ncv=30, tol=1e-6, maxiter=20000,
                  v0=g.normal(size=n) + 1j * g.normal(size=n), return_eigenvectors=False)[0]
        return math.sqrt(max(0.0, float(e) - lift))

    def inside(self, level, cut):
        """How many levels lie within `cut` of nought at the middle, counted from above only, whatever the flow."""
        D = self.rate(level)
        return len(within(sp.csr_matrix(D.conj().T), D, None, cut)[0])


def within(left, right_, sort, cut, block=12, seed=0):
    """All levels of a medium within `cut` of nought, nearest first, and the worst miss of the waves found. `left @ right_` is the medium squared. A block of random
    waves goes through a filter that lifts what lies inside the cut above what lies beyond 1.25 cuts, by e to the 9 near nought and to the 5 near the cut, again and
    again until the waves inside no longer change. `sort` tells levels above nought from those below it, once the squares have been told apart."""
    n = right_.shape[1]
    square = lambda v: left @ (right_ @ v)
    top = 1.05 * float(eigsh(LinearOperator((n, n), matvec=square, dtype=complex), 1, which="LA", tol=1e-2, return_eigenvectors=False)[0])
    edge = (1.25 * cut) ** 2
    middle, half = (edge + top) / 2, (top - edge) / 2
    degree = math.ceil(9 / (2 * math.sqrt(edge / top)))
    rough = [sp.csr_matrix(part, dtype=np.complex64) for part in (left, right_)]                  # the first rounds need no more than six figures
    g = np.random.default_rng(seed)
    x = g.normal(size=(n, block)) + 1j * g.normal(size=(n, block))
    for turn_ in range(12):
        one, two = rough if turn_ < 2 else (left, right_)
        old, _ = np.linalg.qr(x)
        old = old.astype(one.dtype)
        new = one @ (two @ old)
        new -= middle * old
        new /= half
        for _ in range(degree - 1):
            y = one @ (two @ new)
            y -= middle * new
            y *= 2 / half
            y -= old
            old, new = new, y
        q, _ = np.linalg.qr(new.astype(complex))
        e, w = np.linalg.eigh(q.conj().T @ square(q))
        x = q @ w
        inside = e < cut ** 2
        if inside.sum() > block - 3:                                                              # the block could be too small to hold them all
            return within(left, right_, sort, cut, 2 * block, seed)
        u = x[:, inside]
        miss = float(max(np.linalg.norm(square(u) - u * e[inside], axis=0), default=0))
        if turn_ >= 2 and miss < 1e-6 * top ** 0.5 * cut:
            break
    else:
        raise RuntimeError("the search did not settle", miss)
    if sort is None:
        return np.sqrt(np.clip(e[inside], 0, None)), miss
    e, w = np.linalg.eigh(u.conj().T @ (sort @ u))
    miss = float(max(np.linalg.norm(sort @ (u @ w) - u @ w * e, axis=0), default=0))
    return e[np.argsort(abs(e))], miss


def flow_of(name):
    return dict(PLAIN) if name == "shared" else dict(PLAIN, shared=0.0, electric=PLAIN["shared"])


def run_net(m, keep, flow, reach, folder):
    net = Net(m, flow_of(flow), keep)
    level, share = net.s.state(0.0)
    level = level / 2                                                                             # minus one half inside voxels, plus one half in gaps
    out = {"radius in grains": net.R, "share of the voxels": share, "states at a grain": 2 * net.charge.shape[0], "flow": flow}
    if flow == "shared":
        e, miss = net.signed(level, reach / net.R)
        out.update({"looked within, in v/R": reach, "levels there in v/R, each up and down": (e * net.R).tolist(), "miss": miss,
                    "how many within 0.3 v/R, up and down together": int(2 * (abs(e) * net.R < 0.3).sum()), "next one in v/R": float(min(abs(e)[abs(e) * net.R >= 0.3], default=reach / net.R) * net.R)})
    else:
        out.update({"looked within, in v/R": reach, "levels there": net.inside(level, reach / net.R), "level nearest nought in v/R": net.least(level, (0, 0, 0)) * net.R})
    save(folder, "net_%d_%s_%s_%s" % (m, keep, flow, ("%g" % reach).replace(".", "p")), out)


def run_zone(m, q, part, of, folder):
    net = Net(m, flow_of("shared"), "short")
    level = net.s.state(0.0)[0] / 2
    A = m * np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1.0]])
    B = 2 * math.pi * np.linalg.inv(A).T
    shifts = np.array(list(itertools.product((-2, -1, 0, 1, 2), repeat=3))) @ B
    seen, todo = set(), []
    for a in itertools.product(range(q), repeat=3):
        b = tuple((-x) % q for x in a)                                                            # a place and its opposite have the same levels
        if a in seen or b in seen:
            continue
        seen.add(a)
        k = (np.array(a) / q) @ B
        far = float(np.sqrt(((k - shifts) ** 2).sum(1)).min()) * net.R
        if far > 0.4:
            todo.append((k, far, a))
    rows = [[net.least(level, k) * net.R, far, list(a)] for k, far, a in todo[part::of]]
    save(folder, "zone_%d_%d_%d_%d" % (m, q, part, of), {"radius in grains": net.R, "places": len(rows), "level in v/R, distance from the middle times R, place": sorted(rows)})


def run_skin(m, share, core, reach, folder):
    """The cost at rest is minus one in the skin, plus one in the gaps and in the core."""
    net = Net(m, flow_of("shared"), "short")
    outer, got = net.s.state(net.s.at_share(share))                                               # minus one inside voxels, plus one in gaps
    level, held = outer, 0.0
    if core > 0:
        inner, held = net.s.state(net.s.at_share(core))                                           # minus one inside the core, plus one outside it
        level = np.maximum(outer, -inner)
    e, miss = net.signed(level, reach / net.R)
    save(folder, "skin_%d_%s_%s_%s" % (m, ("%.4f" % share).replace(".", "p"), ("%.2f" % core).replace(".", "p"), ("%g" % reach).replace(".", "p")),
         {"radius in grains": net.R, "share of the voxels": got, "share of the core": held, "looked within, in v/R": reach, "levels there in v/R, each up and down": (e * net.R).tolist(), "miss": miss})


def run_thickness(m, folder):
    """Added after: the space between the two faces of a skin over their mean surface. The surface is read off the faces between grains, of which a smooth surface shows 3/2 times its size."""
    s = grain_points(m)
    side = lambda share: s.state(s.at_share(share))[0] < 0
    face = lambda a: sum(int((a != (step.T @ a.astype(float) > 0.5)).sum()) for step in s.step) / 1.5
    rows = []
    for share, core in ((0.5, 0.2), (0.524, 0.2), (0.5, 0.3), (0.5, 0.35), (0.5, 0.4)):
        a, b = side(share), side(core)
        rows.append({"share of the voxels": share, "share of the core": core, "thickness in grains": float((a.sum() - b.sum()) / ((face(a) + face(b)) / 2))})
    save(folder, "thickness_%d" % m, {"skins": rows})


# ---------------------------------------------------------------- Q436

def run_flows(part, of, folder):
    """For each pair of turnings: lower the cost and see at which place the filled levels first change."""
    grid = np.arange(0.025, 1, 0.05)
    costs = np.arange(44.0, -4.0, -0.25)
    P = np.kron(np.eye(2), 1j * right(IN_PLANE))
    lift = np.kron(np.diag([1, -1]), np.eye(24))
    rows = []

    def signs(H):
        e, u = np.linalg.eigh(H)
        f = u[..., :24]
        return np.rint((24 - np.einsum("...ia,ij,...ja->...", f.conj(), P, f).real) / 4).astype(int)

    for n, (S, C) in enumerate(itertools.product(grid, grid)):
        if n % of != part:
            continue
        blocks = pieces(dict(PLAIN, shared=float(S), electric=float(C)))
        first = {}
        for name, spot in SPOTS.items():
            H = at(blocks, math.pi * np.array(spot))
            s = signs(H + costs[:, None, None] * lift)
            change = np.nonzero(s[1:] != s[:-1])[0]
            if len(change):
                hi, lo = costs[change[0]], costs[change[0] + 1]
                top = s[change[0]]
                for _ in range(16):
                    mid = (hi + lo) / 2
                    if signs(H + mid * lift) == top:
                        hi = mid
                    else:
                        lo = mid
                first[name] = (float(hi), int(abs(signs(H + lo * lift) - top)))
        found = max(first, key=lambda k: first[k][0]) if first else "none"
        one = found == "at rest" and first[found][1] == 1
        said = math.sin(math.radians(90 * S)) ** 2 - math.sin(math.radians(90 * C)) ** 2 > PLAIN["pair"] ** 2 / 2 / PLAIN["turn"][0] ** 2
        lone = np.linalg.eigvalsh(at(pieces(dict(PLAIN, shared=float(S), electric=float(C), pair=0.0)), (0, 0, 0))[:24, :24])  # added after: how many ways the lightest minus end can stand
        rows.append({"shared": round(float(S), 3), "electric": round(float(C), 3), "rule says one at rest": bool(said), "found": found, "pairs of levels that change": first[found][1] if first else 0,
                     "one at rest": bool(one), "states of the lightest minus end": int((lone < lone[0] + 1e-6).sum())})
    wrong = [r for r in rows if r["rule says one at rest"] != r["one at rest"]]
    halves = lambda some: {name: sum(r["states of the lightest minus end"] == n for r in some) for name, n in (("one half", 2), ("three halves", 4))}
    save(folder, "flows_%d_%d" % (part, of), {"places": len(rows), "wrong": len(wrong), "places by the spin of the lightest minus end": halves(rows), "wrong by that spin": halves(wrong), "rows": rows})


# ----------------------------------------------------------------

def save(folder, name, data):
    with open(os.path.join(folder, name + ".json"), "w") as f:
        json.dump(data, f, indent=1)
    print(name, json.dumps({k: v for k, v in data.items() if k != "rows" and "slant" not in k})[:1800])


if __name__ == "__main__":
    a = sys.argv[1:]
    number = lambda x: float(x) if "." in x else int(x) if x.lstrip("-").isdigit() else x
    known = {"states": run_states, "random": run_random, "first": run_first, "wall": run_wall, "window": run_window, "net": run_net, "zone": run_zone, "skin": run_skin, "thickness": run_thickness, "flows": run_flows}
    if len(a) < 2 or a[0] not in known:
        sys.exit(__doc__)
    known[a[0]](*[number(x) for x in a[1:-1]], a[-1])
