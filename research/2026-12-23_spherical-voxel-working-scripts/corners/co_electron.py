"""The electron on a net of corners: light's cap on its steps, one lowest state, one price for the whole foam (Q1878 to Q1880).

Usage: co_electron.py cap             Kelvin's foam: from which strength of steps on does an electron wave outrun light?
       co_electron.py foams           the bare half, and a charge in a voxel with its half at a corner, on four foams
       co_electron.py whole           added after the lines: charge and half with their pairs, on Kelvin's foam. When is that one light thing?
       co_electron.py whole <seed>    the same on a foam without order: one price for all of it?
Energies in pairs, lengths in mean seams. Two ways to meet: q = price - steps + pairs, the pairs half-turned about the seam; its singular values
are the levels of an electron and its positron. Light's speed is that of the longest waves, the strengths times the lengths over three.
"""
import itertools
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from scipy.optimize import brentq, minimize, minimize_scalar

from co_common import FOAMS, net, save

SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


# ---------------------------------------------------------------- Kelvin's foam, one voxel in the repeating cell

def kelvin_cell():
    """The six corners that a voxel has for itself, and the seams that start there: (from, to, way), each seam once from either end."""
    a_corner = {tuple(np.array(q) * s) for q in itertools.permutations((0, .5, 1)) for s in itertools.product((1, -1), repeat=3)}
    same = lambda p, q: (d := np.array(p) - q, np.allclose(d, np.round(d)) and len({int(x) % 2 for x in np.round(d)}) == 1)[1]        # differ by a step of the body-centered lattice
    kinds = []
    for p in sorted(a_corner):
        if not any(same(p, q) for q in kinds):
            kinds.append(p)
    ways = [np.array(w) for w in itertools.product((-.5, 0, .5), repeat=3) if np.count_nonzero(w) == 2]
    out = []
    for i, p in enumerate(kinds):
        mine = [(i, j, w) for w in ways for j, q in enumerate(kinds) if same(np.array(p) + w, q)]
        assert len(mine) == 4
        out += mine
    return len(kinds), [(i, j, w / np.sqrt(.5)) for i, j, w in out]


N6, SEAMS6 = kelvin_cell()


def table6(k, r):
    q = 4 * r * np.eye(2 * N6, dtype=complex)
    for i, j, w in SEAMS6:                              # from i to j, and each seam comes again from its other end
        x = np.exp(-1j * k @ w)
        q[2 * j:2 * j + 2, 2 * i:2 * i + 2] += x * (np.tensordot(w, SIGMA, 1) - r * np.eye(2))
    return q


def slopes(k, r, h=1e-4):
    """How fast each level climbs with k, over light's speed (4/3 of a pair times a seam)."""
    s = lambda q: np.linalg.svd(table6(q, r), compute_uv=False)[::-1]
    g = np.array([(s(k + h * a) - s(k - h * a)) / (2 * h) for a in np.eye(3)])
    return np.linalg.norm(g, axis=0) / (4 / 3)


def fastest(r, waves, band=0):
    """The fastest wave of one band (0: the lowest), the best of the grid climbed to its top."""
    v = np.array([slopes(k, r)[band] for k in waves])
    best = max(((float(x), tuple(k)) for x, k in zip(v, waves)), key=lambda p: p[0])
    for i in np.argsort(-v)[:4]:
        res = minimize(lambda k: -slopes(k, r)[band] if np.linalg.norm(k) >= .3 else 0., waves[i], method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-8, maxiter=300))
        best = max(best, (float(-res.fun), tuple(res.x)), key=lambda p: p[0])
    return best


def long_cap(way):
    """The r at which the k^4 part of a long wave's energy squared is nought along one way: over it, long waves outrun light."""
    bend = lambda r: slopes(np.array(way) / np.linalg.norm(way) * .04, r, 1e-3)[0] - 1
    return brentq(bend, .3, 1.5, xtol=1e-5)


def cap():
    edge = 2 * np.pi / (2 * np.sqrt(2))                 # the cube's side is 2 sqrt 2 seams
    g = np.linspace(0, 2, 13)[1:] * edge
    waves = np.array([(x, y, z) for x in g for y in np.r_[0, g] for z in np.r_[0, g] if x >= y >= z and x + y <= 2 * edge + 1e-9])      # one piece of the zone of 48
    long = {str(d): long_cap(d) for d in ((1, 0, 0), (1, 1, 0), (1, 1, 1), (2, 1, 0), (2, 1, 1), (3, 2, 1))}
    print("  long waves outrun light from steps of", {k: round(v, 4) for k, v in long.items()}, "of a pair on, by their way")
    rows = []
    for r in (.5, .6, .7, .75, .8, .85, .9, 1., 1.5):
        v, k = fastest(r, waves)
        rows.append(dict(r=r, lowest_band=v, k=k))
        print(f"  steps {r:.2f} of a pair: fastest wave under 21 seams {v:.5f} of light's speed (k = {np.round(k, 2)})", flush=True)
    short = brentq(lambda r: fastest(r, waves)[0] - 1, .6, 1., xtol=1e-3)
    c = min(short, *long.values())
    print(f"  shorter waves outrun it from {short:.4f} on; cap: steps under {c:.4f} of a pair")
    save("cap.json", dict(rows=rows, long=long, short=short, cap=c))


# ---------------------------------------------------------------- whole foams

def lowest(M, k=8):
    """The highest numbers of ways that add up: levels are price less these."""
    v, s = spl.eigsh(M, k=k, which="LA", v0=np.random.default_rng(4).normal(size=M.shape[0]))
    o = np.argsort(-v)
    return v[o], s[:, o]


def both(x):
    """Charge in a voxel, half at one of its corners: three seams with the charge left where it is, three walls with the half left where it is."""
    f = x.foam
    flag = {(int(v), c): i for i, (c, v) in enumerate((c, v) for c in range(x.n) for v in f.voxels[c])}
    assert len(flag) == 4 * x.n
    r, c, kind = [], [], []
    for (v, a), i in flag.items():
        for e, b, _ in x.ports[a]:
            if v in f.voxels[b] and (v, b) in flag and v in seam_voxels(x)[e]:
                r.append(flag[v, b]), c.append(i), kind.append(0)
        for u in f.voxels[a]:
            if u != v:
                r.append(flag[int(u), a]), c.append(i), kind.append(1)
    m = lambda k: sp.csr_matrix(([1. for x in kind if x == k], ([a for a, x in zip(r, kind) if x == k], [a for a, x in zip(c, kind) if x == k])), shape=(len(flag),) * 2)
    return m(0), m(1)


def seam_voxels(x, memo={}):
    if id(x) not in memo:
        memo[id(x)] = [set(map(int, x.foam.voxels[a])) & set(map(int, x.foam.voxels[b])) for a, b in x.ends]
    return memo[id(x)]


def table(x, k, r):
    """q for one wave k of the whole box."""
    i, j = x.ends.T
    ph = np.exp(-1j * x.way @ k)
    far = np.linalg.norm(x.way, axis=1)
    turn = np.tensordot(x.way / far[:, None], SIGMA, 1)
    n = x.n
    step, pair = np.zeros((n, n), complex), np.zeros((n, n, 2, 2), complex)
    np.add.at(step, (j, i), ph)
    np.add.at(pair, (j, i), ph[:, None, None] * turn)
    p = pair.transpose(0, 2, 1, 3).reshape(2 * n, 2 * n)
    return 4 * r * np.eye(2 * n) - r * np.kron(step + step.conj().T, np.eye(2)) + p - p.conj().T


def foams(r):
    out = {}
    for which in FOAMS:
        x = net(which, 54)
        bare = sp.csr_matrix((np.ones(2 * x.nw), (np.r_[x.ends[:, 0], x.ends[:, 1]], np.r_[x.ends[:, 1], x.ends[:, 0]])), shape=(x.n,) * 2)
        seams, walls = both(x)
        row = dict(corners=x.n)
        for name, M, ways in (("bare half", bare, 4), ("charge and half", seams + walls, 6)):
            v, s = lowest(M)
            assert set(np.asarray(M.sum(1)).ravel()) == {float(ways)}
            row[name] = dict(ways=ways, lowest=float(v[0]), next=[float(ways - y) for y in v[1:4]], unevenness=float(np.ptp(np.abs(s[:, 0])) / np.abs(s[:, 0]).mean()))
        voxel_ways = np.bincount(x.foam.ends.ravel())
        row["walls of a voxel"] = [int(voxel_ways.min()), int(voxel_ways.max())]
        far = np.linalg.norm(x.way, axis=1)
        speed = 2 * np.einsum("ea,eb->ab", x.way / far[:, None], x.way) / x.n       # of the longest waves, in all directions
        row["speed"] = (np.linalg.eigvalsh((speed + speed.T) / 2) / (4 / 3)).tolist()
        waves = []
        for d in np.eye(3):                             # a third of a wave over the box, so that no other wave of the box lies near it
            k = d * 2 * np.pi / 3 / x.side
            W, s, Vh = np.linalg.svd(table(x, k, r))
            plane = np.kron(np.ones(x.n) / np.sqrt(x.n), np.eye(2))              # the wave k itself: its phases stand in the ways already
            waves.append((float(s[-1] / np.linalg.norm(k) / (4 / 3)), float((np.abs(plane @ Vh.conj().T[:, -2:]) ** 2).sum() / 2), float(s[-3] / s[-1])))
        row["longest waves"] = waves
        out[which] = row
        print(f"  {which:7s} {x.n} corners. Bare half: {row['bare half']['ways']} ways everywhere, lowest state even to {row['bare half']['unevenness']:.1e}, next {np.round(row['bare half']['next'], 3)} steps up."
              f" Charge and half: {row['charge and half']['ways']} ways everywhere, even to {row['charge and half']['unevenness']:.1e}, next {np.round(row['charge and half']['next'], 3)} up. Voxels have {row['walls of a voxel'][0]} to {row['walls of a voxel'][1]} walls.")
        print(f"          speed along its three axes, over light's: {np.round(row['speed'], 3)}; waves of {3 * x.side.max():.0f} seams: speed, share that keeps its momentum, next level over this one: {[tuple(round(y, 3) for y in w) for w in waves]}", flush=True)
    save("foams.json", dict(steps=r, rows=out))


# ---------------------------------------------------------------- charge and half together, with pairs (no line was fixed for this)

def whole_cell():
    """Kelvin's voxel with its 24 corners. A place is a corner of a voxel: the half sits at the corner, the charge in the voxel. Seams: the half goes
    on, and the charge stays (True) or goes to one of the other two voxels round that seam (from, to, way, stays). Walls: the half stays, the charge
    goes to one of the other three voxels there (from, to)."""
    pts = sorted({tuple(np.array(q) * z) for q in itertools.permutations((0, .5, 1)) for z in itertools.product((1, -1), repeat=3)})
    where = {tuple(np.round(p, 3) + 0.): i for i, p in enumerate(pts)}
    pts, at = np.array(pts), lambda p: where.get(tuple(np.round(p, 3) + 0.))
    voxels = [np.array(v) for v in itertools.product(range(-2, 3), repeat=3) if len({x % 2 for x in v}) == 1]
    seams = [(i, at(pts[j] - v), (pts[j] - pts[i]) / np.sqrt(.5), not v.any()) for i in range(24) for j in range(24)
             if abs(np.linalg.norm(pts[i] - pts[j]) - np.sqrt(.5)) < 1e-9 for v in voxels if at(pts[i] - v) is not None and at(pts[j] - v) is not None]
    walls = [(i, at(pts[i] - v)) for i in range(24) for v in voxels if v.any() and at(pts[i] - v) is not None]
    assert len(seams) == 3 * 72 and len(walls) == 72
    return seams, walls


SEAMS24, WALLS24 = whole_cell()


def table24(k, E, r, w, along=0., apart=0.):
    """q in the electron's own pairs, for price E, seam steps r, wall steps w; the phase goes with the half, which is what the pairs move.
    along: 0, the charge stays in its voxel when the half steps; 1, it goes to any of the three voxels round the seam alike. apart: the same for
    the two charges of a pair."""
    q = np.zeros((24, 2, 24, 2), complex)
    for i, j, d, stays in SEAMS24:
        q[j, :, i, :] += np.exp(-1j * k @ d) * ((apart / 3 + (1 - apart) * stays) * np.tensordot(d, SIGMA, 1) - r * (along / 3 + (1 - along) * stays) * np.eye(2))
    for i, j in WALLS24:
        q[j, :, i, :] -= w * np.eye(2)
    return q.reshape(48, 48) + E * np.eye(48)


def levels24(k, *a):
    return np.linalg.svd(table24(np.asarray(k, float), *a), compute_uv=False)[::-1]


def light_at(w, r=.75, along=0., apart=0.):
    """The highest price at which the whole electron costs nothing at rest, or None. Also the least that it costs at any price."""
    grid = np.linspace(-.5, 3 * r + 3 * w + .05, 400)
    v = np.array([levels24((0, 0, 0), E, r, w, along, apart)[0] for E in grid])
    for i in range(len(grid) - 2, 0, -1):
        if v[i] < v[i - 1] and v[i] <= v[i + 1]:
            f = minimize_scalar(lambda E: levels24((0, 0, 0), E, r, w, along, apart)[0], bounds=(grid[i - 1], grid[i + 1]), method="bounded", options=dict(xatol=1e-11))
            if f.fun < 1e-6:
                return float(f.x), float(v.min())
    return None, float(v.min())


def from_where(light, lo, hi):
    """The least at which it is light, by halving."""
    while hi - lo > 1e-3:
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if light(mid) else (mid, hi)
    return hi


def second_light(*a, n=9):
    """Is there another wave that costs nothing? The lowest level over light's line k, on n^3 waves of the whole zone, away from rest."""
    side = 2 * np.sqrt(2)                               # of Kelvin's cube, in seams
    back = 2 * np.pi * np.linalg.inv(np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]]) * side / 2).T
    out = []
    for p in itertools.product(range(n), repeat=3):
        k = np.array(p) / n @ back
        off = min(np.linalg.norm(k - np.array(m) @ back) for m in itertools.product((0, 1), repeat=3))
        if off > .45:
            out.append((levels24(k, *a)[0], off))
    low, off = np.array(out).T
    return float(low.min()), float((low / off).min())


def light_electron(w, along=0., apart=0., r=.75):
    """Everything about the electron that is light at these steps; all in pairs of a bare half, so that its long waves run at light's speed."""
    E = light_at(w, r, along, apart)[0]
    a = (E, r, w, along, apart)
    edge = 2 * np.pi / (2 * np.sqrt(2))
    g = np.linspace(0, 2, 7) * edge
    waves = [(x, y, z) for x in g[1:] for y in g for z in g if x >= y >= z and x + y <= 2 * edge + 1e-9] + [(a, 0, 0) for a in (.05, .2)] + [(a, a, a) for a in (.05, .2)]
    run = lambda k, h=1e-4: np.linalg.norm([(levels24(np.array(k) + h * n, *a)[0] - levels24(np.array(k) - h * n, *a)[0]) / (2 * h) for n in np.eye(3)])
    speed = [levels24(np.array(d) / np.linalg.norm(d) * .02, *a)[0] / .02 for d in ((1, 0, 0), (1, 1, 0), (1, 1, 1))]
    pair = 4 / 3 / np.mean(speed)
    far, line = second_light(*a)
    x = dict(along=along, apart=apart, own_wall_step=w, pair=pair, wall_step=w * pair, price=E * pair, next_level=levels24((0, 0, 0), *a)[2] * pair, speed_spread=float(np.ptp(speed) / np.mean(speed)),
             fastest=max(run(k) for k in waves) / np.mean(speed), glue=3 + 28 * WALL - E * pair, away_from_rest=far * pair, over_lights_line=line / np.mean(speed))
    print(f"  charge along {along:g}, apart {apart:g}, wall steps {x['wall_step']:.2f} (in pairs of a bare half): its own pairs {pair:.2f}, light at a price of {x['price']:.2f}, next level {x['next_level']:.2f}, speed alike every way to {x['speed_spread']:.0e},"
          f" fastest wave {x['fastest']:.4f} of light's; away from rest never under {x['away_from_rest']:.2f} or {x['over_lights_line']:.2f} of light's line; a contact has to give {x['glue']:.2f}", flush=True)
    return x


def whole():
    out = dict(steps=.75, still=light_at(0.)[1])
    print(f"  the charge still in one voxel: the half on that voxel's skin costs at least {out['still']:.3f} of its own pair, at any price")
    out["threshold"] = hi = from_where(lambda w: light_at(w)[0] is not None, .2, .6)                     # in the electron's own pairs
    out["rows"] = [light_electron(w) for w in (hi + .002, .45, .6, .8, 1.2, 3.)] + [light_electron(0., 1.), light_electron(.3, 1.), light_electron(0., 1., 1.)]
    out["along_from"] = from_where(lambda b: light_at(0., along=b)[0] is not None, .5, 1.)
    out["between"] = [dict(along=b, own_wall_step=from_where(lambda w: light_at(w, along=b)[0] is not None, 0., .4)) for b in (.25, .5)]
    print(f"  no steps of its own: light once the charge goes along at {out['along_from']:.3f} or more (1: any of the three voxels round the seam alike); at {', '.join(str(x['along']) for x in out['between'])} wall steps from "
          + ", ".join(f"{x['own_wall_step']:.3f}" for x in out["between"]) + " of its own pairs on")
    save("whole.json", out)


WALL = .0447                                            # step of a charge by itself over a wall, if its price is 28 of them and its speed light's: root(3/392) h-bar c / d, in pairs


def whole_foam(which, w, along, r=.75):
    x = net(which, 54)
    f, sv = x.foam, seam_voxels(x)
    place = {(int(v), c): i for i, (c, v) in enumerate((c, v) for c in range(x.n) for v in f.voxels[c])}
    n, far = len(place), np.linalg.norm(x.way, axis=1)
    seams = [(place[u, a], place[v, b], e, u == v) for e, (a, b) in enumerate(x.ends) for u in sv[e] for v in sv[e]]
    walls = [(place[int(u), c], place[int(v), c]) for c in range(x.n) for u in f.voxels[c] for v in f.voxels[c] if u != v]

    def q(k, E):
        i, j, e, stays = np.array(seams).T
        step = r * (along / 3 + (1 - along) * stays)
        ph = np.exp(-1j * x.way @ k)[e]
        t = np.tensordot(x.way / far[:, None], SIGMA, 1)[e]
        rows, cols, vals = [], [], []
        for a in range(2):
            for b in range(2):
                rows += [2 * j + a, 2 * i + a]
                cols += [2 * i + b, 2 * j + b]
                vals += [ph * (stays * t[:, a, b] - step * (a == b)), ph.conj() * (-stays * t[:, a, b] - step * (a == b))]
        i, j = np.array(walls).T
        for a in range(2):
            rows.append(2 * j + a), cols.append(2 * i + a), vals.append(np.full(len(walls), -w, complex))
        return sp.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(2 * n, 2 * n)) + E * sp.identity(2 * n, format="csc")

    def small(M, k=4):
        lu = spl.splu(M)
        op = spl.LinearOperator(M.shape, matvec=lambda v: lu.solve(lu.solve(v, "H")), dtype=complex)
        v, s = spl.eigsh(op, k=k, which="LM", v0=np.random.default_rng(1).normal(size=2 * n) + 0j)
        o = np.argsort(-v)
        return 1 / np.sqrt(v[o]), s[:, o]

    kelvin = light_at(w, r, along)[0]
    E = minimize_scalar(lambda E: small(q(np.zeros(3), E))[0][0], bounds=(kelvin - .12, kelvin + .12), method="bounded", options=dict(xatol=1e-4)).x
    rest = small(q(np.zeros(3), E))[0]
    even = np.kron(np.ones((n, 1)) / np.sqrt(n), np.eye(2))
    rows = []
    for d in np.eye(3):
        k = d * 2 * np.pi / 3 / x.side
        s, v = small(q(k, E))
        rows.append((float(s[0] / np.linalg.norm(k)), (s / s[0]).tolist(), float((np.abs(even.T @ v[:, :2]) ** 2).sum() / 2)))
    print(f"  {which:7s} wall steps {w} of its own pair, charge along {along:g}: light at a price of {E:.4f} ({kelvin:.4f} on Kelvin's foam); at rest {rest[0]:.4f}, {rest[1]:.4f}, next {rest[2]:.3f};"
          f" waves of {3 * x.side.max():.0f} seams: speed, levels over the first, share in the plain wave: {[(round(a, 3), np.round(b, 3).tolist(), round(c, 3)) for a, b, c in rows]}")
    return dict(foam=which, wall_step=w, along=along, price=float(E), kelvin=kelvin, rest=rest.tolist(), rows=rows)


if __name__ == "__main__":
    what, more = sys.argv[1], sys.argv[2:]
    if what == "whole":
        save(f"whole_{more[0]}.json", [whole_foam(more[0], .6, 0.), whole_foam(more[0], 0., 1.)]) if more else whole()
    else:
        cap() if what == "cap" else foams(float(more[0]) if more else .75)
