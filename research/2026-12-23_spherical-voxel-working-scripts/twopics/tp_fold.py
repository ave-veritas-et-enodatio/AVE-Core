"""A closed springy line that lies flat in N loops: which N can come out of one loop, which are steady, and what the folds and links have to do with a rope of three strands.
No net and no simulation: the second-order energy of a line, whole-number bookkeeping of crossings, and matrices of braids.  Prints and writes fold.json"""
import json, math
import numpy as np
from scipy.optimize import brentq

out = {}

# ------------------------------------------------------------------ Q784: only odd numbers
# A closed line drawn flat, with a ribbon that never twists against the paper. How often it goes round and how often it crosses itself are tied, and the ribbon's
# own linking is the sum of the crossings' signs. That sum has to stay nought, as in one loop, so the number of crossings has to be even.
print("Q784. Closed lines drawn at random (seeded): times round, crossings, and whether crossings + 1 is odd or even with the times round")


def drawn(rng, turns, points=4000):
    t = 2 * np.pi * np.arange(points) / points
    z = np.exp(1j * turns * t) * (1 + sum(rng.normal(0, 0.25) * np.exp(1j * (k * t + rng.uniform(0, 2 * np.pi))) for k in (1, 2, 3, -1, -2)))
    return z


def round_and_crossings(z):
    step = np.roll(z, -1) - z
    angle = np.angle(np.roll(step, -1) / step)
    turns = int(round(angle.sum() / (2 * np.pi)))
    a, b = z, np.roll(z, -1)
    n, count = len(z), 0
    side = lambda p, q, r: ((q - p).conjugate() * (r - p)).imag
    for i in range(0, n - 2):
        j = np.arange(i + 2, n if i else n - 1)
        hit = (side(a[i], b[i], a[j]) * side(a[i], b[i], b[j]) < 0) & (side(a[j], b[j], a[i]) * side(a[j], b[j], b[i]) < 0)
        count += int(hit.sum())
    return turns, count


rng, table, good = np.random.default_rng(7), {}, 0
for k in range(60):
    turns, crossings = round_and_crossings(drawn(rng, 1 + k % 4, 900))
    table.setdefault(abs(turns), set()).add(crossings)
    good += (crossings - abs(turns) + 1) % 2 == 0
out["drawn"] = dict(tried=60, tied=good, table={k: sorted(v) for k, v in sorted(table.items())})
print("  %d of 60 keep the tie; crossings seen for each number of times round: %s" % (good, out["drawn"]["table"]))
out["frame"] = {n: int(round(math.cos(math.pi * n))) for n in range(1, 8)}
print("  sign that half a unit of spin gets from N full turns of the frame:", out["frame"])

# ------------------------------------------------------------------ Q785: which are steady
# Stiffnesses against bending: in the plane of the loops 1, out of it b; against twist c. m = 1 - O/N, with O the full turns of the line's own bend. A ripple with j waves
# along the whole line, p = j/N: the line is steady if for every p above 1 bc(p^2-1) + m(b+c-m) > 0, for every p below 1 the same sum is negative, and m < b.


def steady(loops, own, b, c):
    m = 1 - own / loops
    if m >= b:
        return False
    for j in range(1, 6 * loops):
        if j != loops:
            p = j / loops
            s = b * c * (p * p - 1) + m * (b + c - m)
            if (s <= 0) if p > 1 else (s >= 0):
                return False
    return True


def by_matrix(loops, own, b, c):
    """The same without the short form: the two-by-two table of each ripple has to be positive."""
    m = 1 - own / loops
    if b - m <= 0:
        return False
    for j in range(1, 6 * loops):
        if j != loops:
            p = j / loops
            t = np.array([[b * p * p + c - m, -p * (b + c - m)], [-p * (b + c - m), b + c * p * p - m]])
            if np.linalg.eigvalsh(t).min() <= 0:
                return False
    return True


def ranges(loops, b, c, step=0.001, top=9.0):
    own = np.arange(0, top, step)
    ok = np.array([steady(loops, x, b, c) for x in own])
    edges = np.flatnonzero(ok[1:] != ok[:-1])
    found = []
    for e in edges:
        lo, hi = own[e], own[e + 1]
        for _ in range(40):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if steady(loops, mid, b, c) == ok[e] else (lo, mid)
        found.append(float((lo + hi) / 2))
    return dict(starts=bool(ok[0]), edges=found)


POISSON = 1 / 3
ROUND = (1.0, 1 / (1 + POISSON))                               # b, c for a round line
agree = all(steady(n, o, *ROUND) == by_matrix(n, o, *ROUND) for n in (1, 2, 3, 4, 5) for o in np.arange(0.0005, 8, 0.05))
out["round"] = {n: ranges(n, *ROUND) for n in (1, 2, 3, 4, 5)}
print("Q785. a round line; short form and table agree:", agree)
for n, r in out["round"].items():
    print("  %d loops: steady%s %s" % (n, " from 0" if r["starts"] else "", ["%.3f" % x for x in r["edges"]]))
out["agree"] = agree
lone = [(o, [n for n in (1, 3, 5) if steady(n, o, *ROUND)]) for o in np.arange(0, 6, 0.01)]
out["round, ever two odd ones at once"] = any(len(v) > 1 for _, v in lone)
print("  ever two odd numbers steady at once:", out["round, ever two odd ones at once"])
print("  without a bend of its own: three loops steady?", steady(3, 0.0, *ROUND))
out["straight, three loops steady"] = steady(3, 0.0, *ROUND)


def twist_of_strip(aspect):
    """Stiffness against twist of a strip, over modulus times width times thickness cubed (textbook series)."""
    return (1 - 192 / (math.pi ** 5 * aspect) * sum(math.tanh(k * math.pi * aspect / 2) / k ** 5 for k in range(1, 40, 2))) / 3


def strip(aspect):
    return aspect ** 2, 12 * twist_of_strip(aspect) / (2 * (1 + POISSON))


top_one = lambda x: ranges(1, *strip(x))["edges"][-1]
low_three = lambda x: ranges(3, *strip(x))["edges"][0]
out["strip"] = {}
for aspect in (1.0, 1.1, 1.2, 1.3, 1.5, 2.0, 5.0, 20.0):
    one, three = ranges(1, *strip(aspect)), ranges(3, *strip(aspect))
    out["strip"][str(aspect)] = dict(one=one, three=three, straight_three=steady(3, 0.0, *strip(aspect)))
    print("  strip %4.1f times as wide as thick: one loop to %s, three loops from%s %s; three steady without a bend of its own: %s" % (
        aspect, ["%.3f" % x for x in one["edges"]], " 0" if three["starts"] else "", ["%.3f" % x for x in three["edges"]], steady(3, 0.0, *strip(aspect))))
out["strip holds both from"] = brentq(lambda x: top_one(x) - low_three(x), 1.0, 1.5, xtol=1e-6)
print("  a strip holds one loop and three from a width of %.4f times its thickness" % out["strip holds both from"])
flat = [x for x in np.arange(1.0, 12, 0.05) if steady(3, 0.0, *strip(x))]
out["strip, three loops without a bend of its own"] = flat[0] if flat else None
print("  a strip without a bend of its own holds three loops from a width of", flat[0] if flat else "never, up to 12 times its thickness")

# ------------------------------------------------------------------ added after: one rope of three strands, twisted or plaited, closed into a ring
print("Added after. A rope of three strands closed into a ring after k steps; each step moves every strand on by one place")


def plus(*terms):
    """Sum of whole-number polynomials in t and 1/t, each a table from power to number."""
    s = {}
    for term in terms:
        for power, number in term.items():
            s[power] = s.get(power, 0) + number
    return {p: x for p, x in sorted(s.items()) if x}


def product(a, b):
    return plus(*({p + q: x * y} for p, x in a.items() for q, y in b.items()))


def after(a, b):
    """Product of two tables of two by two such polynomials."""
    return [[plus(product(a[i][0], b[0][j]), product(a[i][1], b[1][j])) for j in range(2)] for i in range(2)]


def alexander(table):
    """The knot's polynomial: the determinant of 1 - table, over 1 + t + t^2, with its lowest power set to 0."""
    less = [[plus({0: int(i == j)}, {p: -x for p, x in table[i][j].items()}) for j in range(2)] for i in range(2)]
    top = plus(product(less[0][0], less[1][1]), {p: -x for p, x in product(less[0][1], less[1][0]).items()})
    result = {}
    while top:
        power = max(top)
        result[power - 2] = top[power]
        top = plus(top, {power - k: -top[power] for k in range(3)})
        assert len(result) < 40
    low = min(result) if result else 0
    return {p - low: x for p, x in sorted(result.items())}


# Burau's tables for the two crossings of three strands, and the second one run backwards
one, two = [[{1: -1}, {0: 1}], [{}, {0: 1}]], [[{0: 1}, {}], [{1: 1}, {1: -1}]]
back = [[{0: 1}, {}], [{0: 1}, {-1: -1}]]
assert after(two, back) == [[{0: 1}, {}], [{}, {0: 1}]]
STEPS = {"twisted": after(one, two), "plaited": after(one, back)}
SIGNS = {"twisted": (1, 1), "plaited": (1, -1)}
NAMES = {("twisted", 1): "one line laid in three, with two turns of twist to make up", ("twisted", 2): "the trefoil, (2,3)", ("twisted", 3): "three loops, each threaded once by the two others",
         ("plaited", 1): "one line laid in three without a twist: the window shade", ("plaited", 2): "the figure-eight knot", ("plaited", 3): "three loops of which no two are linked: AVE-Core's proton"}
out["rope"] = {}
for kind, step in STEPS.items():
    for k in range(1, 4):
        places = list(range(3))
        crossings, links, table = [], np.zeros((3, 3)), [[{0: 1}, {}], [{}, {0: 1}]]
        for _ in range(k):
            table = after(table, step)
            for position, sign in zip((0, 1), SIGNS[kind]):
                a, b = places[position], places[position + 1]
                crossings.append((a, b, sign))
                places[position], places[position + 1] = b, a
        lines, seen = [], set()                                                            # strand that ends in place x goes on as the strand that began there
        for start in range(3):
            if start not in seen:
                line, here = [], start
                while here not in line:
                    line.append(here)
                    here = places.index(here)
                seen |= set(line)
                lines.append(line)
        home = {s: i for i, line in enumerate(lines) for s in line}
        for a, b, sign in crossings:
            if home[a] != home[b]:
                links[home[a], home[b]] += sign / 2
                links[home[b], home[a]] += sign / 2
        own = sum(sign for a, b, sign in crossings if home[a] == home[b])
        whole = alexander(table)
        size = abs(sum(x * (-1) ** p for p, x in whole.items()))
        pair = sorted({float(links[i, j]) for i in range(len(lines)) for j in range(i)})
        out["rope"]["%s %d" % (kind, k)] = dict(lines=len(lines), signs=int(own), linked=[int(x) for x in pair], polynomial=whole, determinant=int(size), name=NAMES[kind, k])
        print("  %s, %d of 3: %d line(s); signs of a line's crossings with itself add to %d; two lines linked %s times; Alexander's polynomial, power to number, %s, determinant %s: %s" % (kind, k, len(lines), own, [int(x) for x in pair] or "-", whole, size, NAMES[kind, k]))
json.dump(out, open("fold.json", "w"), indent=1)
