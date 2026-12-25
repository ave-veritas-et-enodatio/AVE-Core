"""Second ways for the step on a quark's odd side and for the one on three-phase tools. Each part shares no working code with the script it checks, but for the law of a wall, the lists of seams and the measured numbers.
Usage: od_check.py <part 1 to 5>. Writes check_<part>.json."""
import json
import os
import sys

import numpy as np
from scipy.linalg import expm, logm
from scipy.optimize import brentq
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve

HERE = os.path.dirname(os.path.abspath(__file__))
HBARC = 0.1973269804


def round_box(name, far, h=0.25, wide=16.0, long=32.0):
    """No foam: the flow between two opposite loads in a round box, from its stream function s(r, z), the load that passes outside the ring at r and z. Newton's way."""
    import od_walls
    nr, nz = int(wide / h), int(long / h)
    r_at, z_at = np.arange(nr + 1) * h, (np.arange(nz + 1) - nz / 2) * h
    fixed = np.zeros((nr + 1, nz + 1), bool)
    fixed[0], fixed[-1], fixed[:, 0], fixed[:, -1] = True, True, True, True
    s = np.zeros((nr + 1, nz + 1))
    s[0] = np.clip((far / 2 + h / 2 - np.abs(z_at)) / h, 0, 1)
    number = -np.ones(s.shape, int)
    number[~fixed] = np.arange((~fixed).sum())
    # a cell takes the flow along z and along r from its four corners
    i, j = np.meshgrid(np.arange(nr), np.arange(nz), indexing="ij")
    i, j = i.ravel(), j.ravel()
    ring = 2 * np.pi * (r_at[i] + h / 2)
    corners = [(i, j), (i + 1, j), (i, j + 1), (i + 1, j + 1)]
    along_z = [1 / (2 * h * ring), -1 / (2 * h * ring), 1 / (2 * h * ring), -1 / (2 * h * ring)]
    along_r = [-1 / (2 * h * ring), -1 / (2 * h * ring), 1 / (2 * h * ring), 1 / (2 * h * ring)]
    volume = ring * h * h
    soft_steps = [1e-1, 1e-2, 1e-3, 1e-4] if name in ("shut", "square root", "fourth root") else [0]
    for soft in soft_steps:
        old = np.inf
        for _ in range(80):
            dz, dr = sum(w * s[c] for w, c in zip(along_z, corners)), sum(w * s[c] for w, c in zip(along_r, corners))
            d = np.sqrt(dz ** 2 + dr ** 2) + 1e-14
            e, slope, w = od_walls.law(name, d, soft)
            energy = float((w * volume).sum())
            if abs(old - energy) < 1e-10 * energy:
                break
            grad = np.zeros(number.max() + 1)
            row, col, val = [], [], []
            for a in range(4):
                ga = (dz * along_z[a] + dr * along_r[a]) / d
                na = number[corners[a]]
                keep = na >= 0
                np.add.at(grad, na[keep], (volume * e * ga)[keep])
                for b in range(4):
                    gb = (dz * along_z[b] + dr * along_r[b]) / d
                    nb = number[corners[b]]
                    both = keep & (nb >= 0)
                    v = volume * (slope * ga * gb + e / d * (along_z[a] * along_z[b] + along_r[a] * along_r[b] - ga * gb))
                    row.append(na[both]); col.append(nb[both]); val.append(v[both])
            m = coo_matrix((np.concatenate(val), (np.concatenate(row), np.concatenate(col)))).tocsc()
            go = -spsolve(m, grad)
            step, new = 1.0, s.copy()
            while True:
                new[~fixed] = s[~fixed] + step * go
                dz, dr = sum(w * new[c] for w, c in zip(along_z, corners)), sum(w * new[c] for w, c in zip(along_r, corners))
                if float((od_walls.law(name, np.sqrt(dz ** 2 + dr ** 2) + 1e-14, soft)[2] * volume).sum()) <= energy * (1 + 1e-12) or step < 1e-4:
                    break
                step /= 2
            s, old = new, energy
    return energy


def part_one():
    """Q1513: the cost of one more voxel of distance, without any foam."""
    out = {}
    for name in ("plain", "closing", "opening", "square root", "fourth root", "shut"):
        e = {far: round_box(name, far) for far in (2, 4, 6, 8)}
        steps = [(e[4] - e[2]) / 2, (e[6] - e[4]) / 2, (e[8] - e[6]) / 2]
        out[name] = {"steps at 2 to 4, 4 to 6, 6 to 8": steps, "share": steps[2] / steps[0]}
        if name in ("shut", "plain"):                # farther out than the foam's box allows
            more = {far: round_box(name, far, 0.4, 24.0, 64.0) for far in (12, 16, 20, 24)}
            out[name]["steps at 12 to 16, 16 to 20, 20 to 24"] = [(more[a + 4] - more[a]) / 4 for a in (12, 16, 20)]
        print(name, out[name], flush=True)
    return out


def part_two():
    """Q1514, Q1515, Q1516, Q1524, Q1527 by other ways."""
    import od_mix
    import od_numbers
    import od_rungs
    out = {}
    # one doubling of shut walls: sums over a table of whole numbers against the turn-by-turn sum
    three, (loads, table) = od_mix.Three(192), od_mix.small_products()
    c = three.plain(0.35)
    by_sum = three.twice(c)
    by_table = od_mix.shut_walls({r: c[three.at[r]] for r in loads}, 1, loads, table)[0]
    out["one doubling, cost of one line and of two alike, two ways"] = [[float(-np.log(by_sum[three.at[r]])), float(-np.log(by_table[r]))] for r in ((1, 0), (2, 0))]
    # the loss for stiff walls from turns drawn at random near the start: four laws side by side sharpen, four in a row blunt
    h, x = [], 12.0
    c = od_mix.Two(900).plain(x)
    t = (np.arange(200000) + 0.5) / 200000 * np.pi
    law = sum(c[n] * (n + 1) * np.sin((n + 1) * t) for n in range(120)) / np.sin(t)
    many = np.maximum(law, 0) ** 4 * np.sin(t) ** 2
    one = (many * 2 * np.cos(t)).sum() / 2 / many.sum()                      # the share that is left of the plain load, side by side
    out["two labels, stiffness lost at a doubling from 12, by adding up over the turn"] = float(12 - 0.75 / (-2 * 4 * np.log(one)))
    # the running in closed form
    def closed(a, lo, hi, n):
        b0, k = (11 - 2 * n / 3) / (2 * np.pi), (51 - 19 * n / 3) / (4 * np.pi ** 2) / ((11 - 2 * n / 3) / (2 * np.pi))
        g = lambda a: 1 / (b0 * a) + k / b0 * np.log(a / (1 + k * a))
        return brentq(lambda y: g(y) - g(a) - np.log(hi / lo), 1e-4, 5)
    a = closed(closed(od_numbers.STRONG, od_numbers.Z, od_numbers.TOP, 5), od_numbers.TOP, od_numbers.VOXEL_GEV, 6)
    out["one over the strong push's strength at the voxel, closed form"] = 1 / a
    first = lambda y, b: y - b / (2 * np.pi) * np.log(od_numbers.VOXEL_GEV / od_numbers.Z)
    s, L = od_numbers.SPLIT, od_numbers.LIGHT
    at = first(0.6 * (1 - s) * L, 4.1), first(s * L, -19 / 6), first(1 / od_numbers.STRONG, -7)
    ratio = ((at[0] - 0.6 * at[1]) / 0.4) / at[2]
    out["the three at the voxel to first order"] = [float(x) for x in at]
    out["mutual over self to first order"] = float((ratio - 1) / (ratio + 2))
    x = (L - (5 / 3 * -4.1 + 19 / 6) / (2 * np.pi) * -np.log(od_numbers.VOXEL_GEV / od_numbers.Z)) * 3 / 8
    out["five alike places, color at the Z to first order"] = float(1 / (x - 7 / (2 * np.pi) * np.log(od_numbers.VOXEL_GEV / od_numbers.Z)))
    # the bottom levels by stepping outward and counting where the wave crosses zero
    rung = json.load(open(os.path.join(HERE, "rungs.json")))["both"][1]
    q, strength, pull = rung["quark weight, GeV"], rung["strength close in"], rung["pull, GeV per fm"] * HBARC

    def crossings(e, step=0.002, far=24.0):
        r = np.arange(1, int(far / step)) * step
        k = q * (e + 4 / 3 * strength / r - pull * r)
        u0, u1, n = r[0] * (1 - q * strength / 3 * 2 * r[0]), r[1] * (1 - q * strength / 3 * 2 * r[1]), 0
        w = 1 + step ** 2 * k / 12
        for i in range(1, len(r) - 1):
            u2 = ((12 - 10 * w[i]) * u1 - w[i - 1] * u0) / w[i + 1]
            n += u2 * u1 < 0
            if abs(u2) > 1e200:
                break
            u0, u1 = u1, u2
        return n
    found = []
    for k in range(3):
        lo, hi = -3.0, 3.0
        for _ in range(30):
            mid = (lo + hi) / 2
            lo, hi = (lo, mid) if crossings(mid) > k else (mid, hi)
        found.append(lo)
    out["bottom steps by stepping outward, MeV"] = [1000 * (found[1] - found[0]), 1000 * (found[2] - found[1])]
    out["screening in closed form, two spin directions: charge, strong wave, halves"] = [2 * (0 - 1 / 6), 2 * (2 - 1 / 6), -2 * (0.5 - 1 / 6)]
    for k, v in out.items():
        print(k, v, flush=True)
    return out


def rank_mod(rows, p=2 ** 31 - 1):
    """Rank of a table of whole numbers with the arithmetic of a clock with p hours."""
    m = np.array(rows, dtype=np.int64) % p
    rank = 0
    for col in range(m.shape[1]):
        hit = np.nonzero(m[rank:, col])[0]
        if len(hit) == 0:
            continue
        k = rank + hit[0]
        m[[rank, k]] = m[[k, rank]]
        m[rank] = m[rank] * pow(int(m[rank, col]), p - 2, p) % p
        others = np.nonzero(m[:, col])[0]
        others = others[others != rank]
        m[others] = (m[others] - m[others, col][:, None] * m[rank][None] % p) % p
        rank += 1
        if rank == len(m):
            break
    return rank


def part_three():
    """Q1520 to Q1523: ranks with another arithmetic, and the units that shift by looking through all pairs."""
    import od_five as five
    import od_swap as sw
    packed, out = five.fo.packings(), {}
    for name in ("Kelvin", "random 1", "random 3"):
        f = five.fo.Foam(*packed[name])
        C = f.count
        r = {}
        for what in ("one book", "two books", "phases and labels"):
            rows, width = five.rows_of(five.touched(f), what, C)
            table = np.zeros((len(rows), width), dtype=np.int64)
            for i, row in enumerate(rows):
                np.add.at(table[i], row, 1)
            if what == "phases and labels" and name != "Kelvin":
                table = np.unique(table, axis=0)
                rng = np.random.default_rng(1)
                mix = rng.integers(-3, 4, size=(width + 40, len(table)))
                table = mix @ table
            r[what] = width - rank_mod(table)
        out[name] = r
        print(name, r, flush=True)
    for n in (1, 2, 3):
        f = five.fo.Foam(*packed["random %d" % n])
        C, corners = f.count, [list(c) for c in f.corners]
        done = json.load(open(os.path.join(HERE, "swap_%d.json" % n)))["swaps"][:3]
        listed = sw.seams_of(corners)
        rng = np.random.default_rng(7)
        key = rng.integers(-2 ** 61, 2 ** 61, size=2 * C, dtype=np.int64)          # one large number to a book; a set of marks has the sum
        got = []
        for r in done:
            for a, b in listed:                 # find the seam again by its length
                pts = []
                for e in b:
                    q = np.array([f.places[c] + np.array(s) @ f.box for c, s in a + [e]])
                    pts.append(np.linalg.solve(2 * (q[1:] - q[0]), (q[1:] ** 2).sum(axis=1) - (q[0] ** 2).sum()))
                if abs(np.linalg.norm(pts[0] - pts[1]) - r["length of the seam"]) < 6e-5:
                    try:
                        after = sw.seams_of(sw.swap(corners, a, b))
                    except (AssertionError, KeyError):
                        continue
                    break
            unit = np.array([sum(int(key[c]) for c, _ in x) + sum(int(key[C + c]) for c, _ in y) for x, y in after], dtype=object)
            unit = np.array([((int(u) + 2 ** 63) % 2 ** 64) - 2 ** 63 for u in unit], dtype=np.int64)
            aim = ((sum(int(key[c]) for c, _ in a) + sum(int(key[C + c]) for c, _ in b) + 2 ** 63) % 2 ** 64) - 2 ** 63
            signed = np.concatenate([unit, -unit])
            with np.errstate(over="ignore"):
                i, j = np.triu_indices(len(signed), 1)
                pairs = np.sort(signed[i] + signed[j])
                aim = np.int64(aim)
                hit = lambda want: bool(np.isin(want, pairs, assume_unique=False).any())
                fewest = 1 if (signed == aim).any() else 2 if hit(np.array([aim])) else 3 if hit(aim - signed) else None
                if fewest is None:
                    first = np.isin(aim - pairs, pairs)
                    fewest = 4 if first.any() else "more than 4"
            got.append([r["units that shift to hand it on, fewest found and proven lower bound"][0], fewest])
        out["fewest units, by the program and by looking through all pairs, foam %d" % n] = got
        print(n, got, flush=True)
    return out


def part_four():
    """Q1518, Q1519, Q1525, Q1528, Q1529: finite turns drawn at random in place of small ones, and lengths in the plane by search."""
    import od_blind
    rng = np.random.default_rng(4)
    out = {}
    whole = np.einsum("abc,xy->abcxy", np.pad(od_blind.unit(3, True), ((0, 2),) * 3), np.pad(od_blind.unit(2, True), ((3, 0),) * 2)).astype(complex)

    def drawn(blocks, alike):
        u = np.zeros((5, 5), complex)
        for k, n in blocks:
            u[k:k + n, k:k + n] = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))[0]
        return u / np.linalg.det(u) ** (1 / 5) if alike else u
    off = {"three with three, two with two, no turn of all in all": max(float(np.abs(od_blind.turned(whole, drawn(((0, 3), (3, 2)), True)) - whole).max()) for _ in range(10)),
           "the same with a turn of all left in": max(float(np.abs(od_blind.turned(whole, drawn(((0, 3), (3, 2)), False)) - whole).max()) for _ in range(10)),
           "sides mixed with ends": max(float(np.abs(od_blind.turned(whole, drawn(((0, 5),), True)) - whole).max()) for _ in range(10))}
    out["largest change of a whole unit under finite turns"] = off
    # reach, from the logarithms of long random products
    swap = [np.eye(3)[[1, 0, 2]], np.eye(3)[[0, 2, 1]], np.eye(3)[[2, 1, 0]]]
    couple = [np.where(np.eye(3) == 1, 0, m) for m in swap]
    ahead = np.diag([1.0, 0, 0])

    def reach(kicks):
        rows = []
        for _ in range(60):
            g = np.eye(3, dtype=complex)
            for _ in range(8):
                for k in rng.permutation(len(kicks)):
                    g = expm(-1j * rng.normal() * 0.12 * kicks[k]) @ g
            m = logm(g)
            m = m - np.trace(m) / 3 * np.eye(3)
            rows.append(np.concatenate([m.real.ravel(), m.imag.ravel()]))
        return int(np.linalg.matrix_rank(np.array(rows), tol=1e-6))
    out["directions reached, from long products"] = {"three swaps": reach(swap), "three swaps and one side's phase": reach(swap + [ahead]), "three couplers": reach(couple), "two couplers": reach(couple[:2]), "two couplers and one side's phase": reach(couple[:2] + [ahead])}
    # the shortest wye by search
    corner = np.array([[0, 0], [1, 0], [0.5, 0.75 ** 0.5]])
    p = corner.mean(axis=0) + 0.1
    for _ in range(500):
        d = np.linalg.norm(corner - p, axis=1)
        p = (corner / d[:, None]).sum(axis=0) / (1 / d).sum()
    out["wye at equal sides, by search"] = float(np.linalg.norm(corner - p, axis=1).sum())
    # the plain foam: half of the three pair costs, from the smooth law 1/r
    for k, v in out.items():
        print(k, v, flush=True)
    return out


def part_five(rounds=60):
    """One seam by itself, on all 3^13 fillings of its thirteen places (a place holds a mark, none, or the opposite of one), stepped from the empty seam: the lowest level with signed orders and with all alike.
    The other script lists only what can be reached and uses a library's search."""
    import itertools
    out = {}
    filled = sum(np.arange(-1, 2).reshape([3 if k == place else 1 for k in range(13)]) ** 2 for place in range(13)).astype(float)

    def shifted(v, places, up):
        """Puts one mark more (or less) on each of the places. What would leave the range is dropped."""
        take, put = [slice(None)] * 13, [slice(None)] * 13
        for place in places:
            take[place], put[place] = (slice(0, 2), slice(1, 3)) if up else (slice(1, 3), slice(0, 2))
        new = np.zeros_like(v)
        new[tuple(put)] = v[tuple(take)]
        return new

    def even(order):
        return np.linalg.det(np.eye(len(order))[list(order)]) > 0

    units = [([3 * v + a[v] for v in range(3)] + [9 + 2 * v + b[v] for v in range(2)], 1 if even(a) == even(b) else -1) for a in itertools.permutations(range(3)) for b in itertools.permutations(range(2))]
    for name in ("signed orders", "all orders alike"):
        for strength in (0.3, 1.0, 3.0):
            v = np.zeros((3,) * 13)
            v[(1,) * 13] = 1
            last, size, a, b = np.zeros_like(v), 0.0, [], []
            for _ in range(rounds):
                new = filled * v - size * last
                for places, sign in units:
                    amount = strength * (sign if name == "signed orders" else 1)
                    new -= amount * (shifted(v, places, True) + shifted(v, places, False))
                a.append(float((new * v).sum()))
                new -= a[-1] * v
                size = float(np.sqrt((new * new).sum()))
                if size < 1e-9:
                    break
                b.append(size)
                last, v = v, new / size
            t = np.diag(a) + np.diag(b[:len(a) - 1], 1) + np.diag(b[:len(a) - 1], -1)
            out["%s, strength %s" % (name, strength)] = float(np.linalg.eigvalsh(t)[0])
    return out


if __name__ == "__main__":
    part = int(sys.argv[1])
    json.dump([part_one, part_two, part_three, part_four, part_five][part - 1](), open(os.path.join(HERE, "check_%d.json" % part), "w"), indent=1)
