"""Q888 to Q892, Q894 and Q895: which ways of letting lines go know nothing of families, how many families that takes, what kind of likeness does it, what a full voxel looks like,
whether weights and mixing spoil it, how small a favorite has to be, and what a neutrino that is its own opposite would change. Writes counts.json. Lists only; nothing drawn by chance."""
import itertools, json, math, os
from collections import Counter, defaultdict
from importlib import util
import numpy as np
import scipy.sparse as sp

HERE = os.path.dirname(os.path.abspath(__file__))


# ---- shapes: how ends that exclude each other share out family and spin with label
def partitions(n, most_rows, most_columns):
    def go(left, rows, widest):
        if left == 0:
            yield ()
        elif rows:
            for first in range(min(left, widest), 0, -1):
                for rest in go(left - first, rows - 1, first):
                    yield (first,) + rest
    return list(go(n, most_rows, most_columns))


def turned(shape):
    return tuple(sum(r > c for r in shape) for c in range(shape[0])) if shape else ()


def weights(shape, size, cache={}):
    """All fillings of a shape with size letters, as a count of how often each letter is used."""
    if (shape, size) not in cache:
        def strips(shape, letters):
            if letters == 0:
                return Counter({(): 1}) if not any(shape) else Counter()
            got = Counter()                                     # the last letter fills a strip with no two boxes in one column
            rows = list(shape) + [0] * (letters - len(shape))
            if len(rows) > letters:
                return got
            choices = [range(rows[i + 1] if i + 1 < len(rows) else 0, rows[i] + 1) for i in range(len(rows))]
            for inner in itertools.product(*choices):
                if inner[-1]:                                   # the other letters fill one row less
                    continue
                used = sum(rows) - sum(inner)
                for w, many in strips(tuple(inner[:-1]), letters - 1).items():
                    got[w + (used,)] += many
            return got
        cache[shape, size] = strips(tuple(shape), size)
    return cache[shape, size]


def times(shape, other, size):
    """Product of two shapes for size letters: weights of one added to the other, and folded back."""
    got, rho = Counter(), tuple(range(size - 1, -1, -1))
    base = tuple(shape) + (0,) * (size - len(shape))
    for w, many in weights(other, size).items():
        v = [b + x + r for b, x, r in zip(base, w, rho)]
        if len(set(v)) < size or min(v) < 0:
            continue
        order = sorted(range(size), key=lambda i: -v[i])
        sign = 1
        for i, j in itertools.combinations(order, 2):
            sign *= -1 if i > j else 1
        got[tuple(v[i] - r for i, r in zip(order, rho))] += sign * many
    return {tuple(x for x in k if x): c for k, c in got.items() if c}


SPINS = ((1, 1), (1, -1), (-1, 1), (-1, -1))                    # spin and label of the four states of a kind


def spin_table(shape):
    got = Counter()
    for w, many in weights(shape, 4).items():
        got[tuple(sum(n * s[i] for n, s in zip(w, SPINS)) for i in (0, 1))] += many
    return got


def fold(a, b):
    got = Counter()
    for (x, y), m in a.items():
        for (u, v), n in b.items():
            got[x + u, y + v] += m * n
    return got


def nought(table):
    """How many ways have spin and label adding to nought."""
    return table[0, 0] - table[2, 0] - table[0, 2] + table[2, 2]


def ends(families, sets, strands):
    """Shapes in family and the spin table that goes with each, for the ends of so many sets on so many strands."""
    state = {(): Counter({(0, 0): 1})}
    for _ in range(strands):
        new = defaultdict(Counter)
        for shape, table in state.items():
            for one in partitions(sets, families, 4):
                spins = fold(table, spin_table(turned(one)))
                for big, many in times(shape, one, families).items():
                    for k, v in spins.items():
                        new[big][k] += many * v
        state = new
    return state


def level(shape, families):
    return shape == () or (len(shape) == families and len(set(shape)) == 1)


# ---- kinds of likeness of the three families, each by the changes that make it
turn, third = np.roll(np.eye(3), 1, axis=0), np.exp(2j * np.pi / 3)


def closed(makers):
    group, todo = [np.eye(3, dtype=complex)], [np.eye(3, dtype=complex)]
    while todo:
        g = todo.pop()
        for m in makers:
            h = g @ m
            if not any(np.allclose(h, x) for x in group):
                group.append(h); todo.append(h)
    return group


likeness = {
    "none": [np.eye(3)],
    "any swap of the three": [turn, np.eye(3)[[1, 0, 2]]],
    "three directions, the turns of a voxel with four ports": [turn, np.diag([1, -1, -1])],
    "three directions, the turns of a cube": [turn, np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]])],
    "round the three, and a phase of a third of a turn between them": [turn, np.diag([1, third, third ** 2])],
}

# ---- one voxel with twelve kinds, at most one end of each: take the end of kind k
DIM = 1 << 12


def lower(k):
    rows, cols, vals = [], [], []
    for x in range(DIM):
        if x >> k & 1:
            rows.append(x ^ (1 << k)); cols.append(x); vals.append(-1. if bin(x & ((1 << k) - 1)).count("1") % 2 else 1.)
    return sp.csr_matrix((vals, (rows, cols)), (DIM, DIM))


if __name__ == "__main__":
    out = {}
    # Q888 and Q889: ways to let go of n sets that no mixture of families can change, with spin and label adding to nought
    table = {}
    for families in range(1, 7):
        row = {}
        for sets in range(1, families + 1):
            one_mixture = sum(nought(t) for s, t in ends(families, sets, 4).items() if level(s, families))
            quarks = [t for s, t in ends(families, sets, 3).items() if level(s, families)]
            last = [t for s, t in ends(families, sets, 1).items() if level(s, families)]
            row[sets] = {"one mixture for all four strands": int(one_mixture), "quark strands and the electron's mixed separately": int(sum(nought(fold(a, b)) for a in quarks for b in last))}
        table[families] = row
    out["ways that no mixture of families changes, by families and sets"] = table
    least = {f: {k: min((n for n in table[f] if table[f][n][k]), default=None) for k in table[f][1]} for f in table}
    out["least number of sets"] = least

    # Q890: the family part of one set, two sets, three sets, for one and the same likeness on all four strands
    ways = {}
    for name, makers in likeness.items():
        group = closed(makers)
        ways[name] = {"members": len(group), "ways": {n: int(round(np.mean([np.trace(g) ** (4 * n) for g in group]).real)) for n in (1, 2, 3)}}
        assert abs(np.mean([np.trace(g) ** 4 for g in group]) - ways[name]["ways"][1]) < 1e-9
    step = np.array([1, 1, 1], dtype=object)
    flat = np.array([1], dtype=object)
    for k in range(12):
        flat = np.convolve(flat, step)
        if k + 1 in (4, 8, 12):
            mid = len(flat) // 2
            ways.setdefault("three directions, all directions alike", {"ways": {}})["ways"][(k + 1) // 4] = int(flat[mid] - flat[mid + 1])
    shapes = {(): 1}
    for k in range(12):                                             # one end more at a time, any mixture
        new = Counter()
        for s, many in shapes.items():
            for big, c in times(s, (1,), 3).items():
                new[big] += many * c
        shapes = new
        if k + 1 in (1, 3):                                         # the electron's one end by itself, and a proton's three quark ends
            out.setdefault("family part of a few ends, any mixture", {})[k + 1] = sum(c for s, c in shapes.items() if level(s, 3))
        if k + 1 in (4, 8, 12):
            ways.setdefault("any mixture", {"ways": {}})["ways"][(k + 1) // 4] = sum(c for s, c in shapes.items() if level(s, 3))
    out["family part, by likeness and sets"] = ways
    out["ways for spin and label of one set"] = nought(fold(fold(spin_table((1,)), spin_table((1,))), fold(spin_table((1,)), spin_table((1,)))))

    out["ways to take twelve ends that treat all twelve kinds alike"] = nought(spin_table((12,)))

    # Q891: twelve kinds with at most one end each, by strand and family
    size = lambda shape, letters: sum(weights(shape, letters).values())
    sorts = [(k, s, turned(s), size(s, 4), size(turned(s), 3)) for k in range(13) for s in partitions(k, 4, 3)]
    assert sum(a * b for *_, a, b in sorts) == 4096
    out["twelve kinds, at most one end each"] = {"states": 4096, "sorts by strand and family": len(sorts), "ends in the ones that no mixture changes": [k for k, s, t, a, b in sorts if a == b == 1]}
    lines = {}
    for lanes in (3, 4):
        places = 4 * lanes
        lines[lanes] = sorted({places - a - b for a in range(places + 1) for b in range(places + 1 - a) if a - b == 12})
    out["places left empty on a voxel that has let go of twelve lines, by lanes"] = lines

    # Q892: one voxel with twelve kinds, one state each: strong mixing of families on every strand, a blind rule that takes all twelve, and a favorite that takes one set
    c = [lower(k) for k in range(12)]
    mixing = sp.csr_matrix((DIM, DIM), dtype=complex)
    for s in range(4):
        for f, g in itertools.product(range(3), repeat=2):
            value = math.cos(1 + s + 2 * f * g + f + g) + 1j * (math.sin(2 + s + f + g) * (f - g))
            mixing = mixing + value * (c[3 * s + f].T @ c[3 * s + g])
    mixing = mixing.tocsr()
    assert abs(mixing - mixing.conj().T).max() < 1e-12
    take = c[0]
    for k in range(1, 12):
        take = take @ c[k]
    favorite = c[0] @ c[3] @ c[6] @ c[9]                            # one set, all of the first family
    trace = sum(mixing[1 << k, 1 << k].real for k in range(12))
    turns_with = lambda rule, rate: float(abs(mixing @ rule.T - rule.T @ mixing - rate * rule.T).max())
    own = sum(mixing[1 << k, 1 << k].real for k in (0, 3, 6, 9))
    start = sum(1 << (3 * s) for s in range(4))                     # four ends, all of the first family
    row = {"mixing of families only turns the blind rule's phase, difference": turns_with(take, trace), "the same for a favorite": turns_with(favorite, own)}
    for name, extra in (("blind", 0.), ("with a favorite of a hundredth", .01)):
        H = (mixing + take + take.T + extra * (favorite + favorite.T)).tocsr()
        seen, todo = {start}, [start]                                # every filling that can be reached from there, by any number of steps
        while todo:
            x = todo.pop()
            for y, v in zip(H.indices[H.indptr[x]:H.indptr[x + 1]], H.data[H.indptr[x]:H.indptr[x + 1]]):
                if v != 0 and y not in seen:
                    seen.add(int(y)); todo.append(int(y))
        seen = sorted(seen)
        e, v = np.linalg.eigh(H[seen][:, seen].toarray())
        a = v[seen.index(start)]
        first = np.array([sum(x >> (3 * s) & 1 for s in range(4)) for x in seen])
        row[name] = {"fillings that can be reached": len(seen), "numbers of ends among them": sorted({bin(x).count("1") for x in seen}), "numbers of ends of the first family among them": sorted({int(n) for n in first}),
                     "ends of the first family, long-time average": float((abs(a) ** 2 * (first[:, None] * abs(v) ** 2).sum(0)).sum()),
                     "the empty voxel, most it can ever hold": float((abs(a) * abs(v[seen.index(0)])).sum() ** 2) if 0 in seen else 0.}
    out["one voxel, from four ends of the first family on"] = row
    out["what each term does to the number of ends"] = {"a hop": 0, "a push": 0, "a weight, left half to right half": 0, "a change of family": 0, "a round of the weak push": 12, "a neutrino that is its own opposite": 2, "a favorite": 4}
    WEIGHTS = {"electron": 0.51099895, "muon": 105.6583755, "tau": 1776.93}
    out["weights over the electron's"] = {k: v / WEIGHTS["electron"] for k, v in WEIGHTS.items()}

    # Q894: how small a favorite has to be
    HBARC, HBAR, YEAR, MP = 0.1973269804e-15, 6.582119569e-25, 3.15576e7, 0.93827208816     # GeV m, GeV s, s, GeV
    spec = util.spec_from_file_location("pa_paper", os.path.join(HERE, "..", "partner", "pa_paper.py")); paper = util.module_from_spec(spec); spec.loader.exec_module(paper)
    KNOWN = 2.4e34
    life = {d: paper.proton(d, .11, 1.) for d in (5e-28, 3.5e-29)}
    out["a favorite"] = {"%g m" % d: {"life at full strength, years": v, "largest share": math.sqrt(v / KNOWN)} for d, v in life.items()}
    # by head, added after: favorites that differ from voxel to voxel. A proton averages over the voxels within its wavelength, but what differs from voxel to voxel also throws an electron about.
    d = 3.5e-29
    crowd = (HBARC / (MP * d)) ** 3
    ring, hours = 100., 10 * 3600.                                  # GeV, s: electrons kept in a storage ring
    shift = math.sqrt(2 * math.pi * HBAR / hours / (d / HBARC) / ring ** 2)   # largest difference from voxel to voxel, in units of the voxel's level
    out["favorites without a pattern"] = {"voxels a proton averages over": crowd, "life at full strength, years": life[d] * crowd, "largest shift from voxel to voxel that lets electrons run ten hours at 100 GeV": shift, "largest share, if the shift goes as its square": math.sqrt(shift)}

    # Q895: changes that a blind voxel allows, if ends on the electron's strand may also go in pairs
    found = [(b, l) for b in range(-2, 3) for l in range(-6, 7) if (b, l) != (0, 0) and (3 * b + l) % 3 == 0 and (b - l) % 2 == 0]
    smallest = sorted({(abs(b), abs(l)) for b, l in found if 3 * abs(b) + abs(l) <= 6})
    d = 3.5e-29
    rate = MP / HBAR * (MP * d / HBARC) ** 10                       # a proton that ends with three light ends
    swing = 1. * (d / HBARC) ** 5                                   # GeV: two neutrons' worth of quark ends, with 1 GeV for the strong push's scale
    nucleus = 5e22 * (HBAR / swing) ** 2                            # s, by the usual factor for a neutron in a nucleus
    out["neutrinos as their own opposites"] = {"smallest changes in protons and neutrons, and in leptons": smallest, "without them": sorted({(abs(b), abs(l)) for b in range(-3, 4) for l in [b] if b and (3 * b + l) % 3 == 0}),
                                              "a proton that ends with three light ends, years": 1 / rate / YEAR, "a neutron that turns into its opposite in a nucleus, years": nucleus / YEAR}
    json.dump(out, open(os.path.join(HERE, "counts.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))
