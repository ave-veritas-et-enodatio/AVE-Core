"""The figures of bl_counts.py and bl_node.py a second way. Writes check.json.
Node: six kinds, every kind on its own and not sorted into alike ones, with four plain directions in place of spin and label; and for twelve kinds the squares that can be had by hand.
Counting: in angles, by averages over all mixtures, in place of shapes. Likeness: by the projector on the 81 choices of families."""
import itertools, json, math, os
from collections import Counter
from math import factorial, pi, prod
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh

import bl_counts as shapes
import bl_node as b

HERE = os.path.dirname(os.path.abspath(__file__))
load = lambda n: json.load(open(os.path.join(HERE, n)))
node, counts = load("node.json"), load("counts.json")
out = {}


# ---- the node with every kind on its own. A wave: kind and one of four plain directions. Average over the sphere of u_a u_b ... : product of (n_a - 1)!! over 4 6 8 ...
def odd_product(n):
    return prod(range(n - 1, 0, -2)) if n else 1


def every_kind(kinds, marks, odd, want=3):
    """Lowest levels where the kinds are filled as `marks` says and the first `odd` of the four directions hold an odd number of waves. The node never changes which are odd."""
    n = kinds // 2
    unit = 2 ** n * factorial(n + 1) / factorial(n // 2) / factorial(n - n // 2) / prod(range(4, 4 + kinds, 2))
    held = [sum(k < m for m in marks) for k in range(kinds)]
    parity = lambda filling: tuple(sum(s >> a & 1 for s in filling) % 2 for a in range(4))
    first = (1,) * odd + (0,) * (4 - odd)
    rungs = 5 - len(marks)
    lists = []
    for j in range(rungs):
        lists.append([f for f in itertools.product(*[b.HELD[h + j] for h in held]) if parity(f) == first])
    at, places = np.concatenate([[0], np.cumsum([len(l) for l in lists])]), [{f: i for i, f in enumerate(l)} for l in lists]
    rows, cols, vals = [], [], []
    put = {(s, a): (s | 1 << a, (-1) ** bin(s & (1 << a) - 1).count("1")) for s in range(16) for a in range(4) if not s >> a & 1}
    for j in range(rungs - 1):
        for i, f in enumerate(lists[j]):
            open_ = [[a for a in range(4) if not s >> a & 1] for s in f]
            for pick in itertools.product(*open_):
                times = [pick.count(a) for a in range(4)]
                if any(t % 2 for t in times):
                    continue
                g, sign = [], 1
                for s, a in zip(f, pick):
                    t, q = put[s, a]
                    g.append(t); sign *= q
                rows.append(at[j + 1] + places[j + 1][tuple(g)]); cols.append(at[j] + i); vals.append(sign * unit * prod(map(odd_product, times)))
    H = sp.csr_matrix((vals, (rows, cols)), (at[-1], at[-1]))
    H = H + H.T
    e = np.linalg.eigvalsh(-H.toarray()) if at[-1] < 2500 else np.sort(eigsh(-H, k=want + 3, which="SA", v0=np.ones(at[-1]) + np.cos(np.arange(at[-1])))[0])
    return [float(x) for x in e[:want]], int(at[-1])


def holds(kinds, big, marks):
    """Whether states that mixtures make of the marks `big` also show up where the kinds are filled as `marks` says."""
    gap = sum(marks) - sum(big)
    if gap % kinds:
        return False
    a = [sum(k < m for m in big) + gap // kinds for k in range(kinds)]
    c = [sum(k < m for m in marks) for k in range(kinds)]
    return all(sum(a[:k]) >= sum(c[:k]) for k in range(1, kinds)) and max(a) - min(a) <= 4


side, KINDS = {}, 6
lowest = {m: float(b.sector(KINDS, m)[0][0]) for m in b.all_sectors(KINDS, 3)}
for marks in b.all_sectors(KINDS, 2):
    tried = [every_kind(KINDS, marks, odd) for odd in range(sum(marks) % 2, 5, 2)]
    own, size = min(e[0] for e, _ in tried if e), max(n for _, n in tried)
    best = min(lowest[m] for m in lowest if holds(KINDS, m, marks))
    side[",".join(map(str, marks)) or "none"] = {"every kind on its own": own, "alike kinds sorted, lowest of all that show up there": best, "fillings": size}
    assert abs(own - best) < 1e-6 * abs(best), (marks, own, best)
print("six kinds", len(side), "sectors, most fillings", max(v["fillings"] for v in side.values()), flush=True)
out["node, every kind on its own"] = side

# four kinds against section 9HB as saved
one = dict((round(e, 3), many) for e, many in json.load(open(os.path.join(HERE, "..", "twelve", "node.json")))["one family"]["one family, lowest levels and how many states each"])
mine = Counter()
for marks in b.all_sectors(4, 3):
    if len(marks) > 2:
        continue
    e, _ = b.sector(4, marks)
    mine[round(float(e[0]), 3)] += b.size_of(4, marks)
out["four kinds, saved levels and how many states"] = {str(k): v for k, v in one.items()}
low = sorted(one)
assert abs(low[0] - min(mine)) < 1e-3 and {-17.664, -14.849, -13.249, -10.954} <= set(mine) and one[-17.664] == 1 and one[-14.849] == 6 and mine[-14.849] == 6

# twelve kinds: squares by hand. All ways to put one wave on every kind: 12!/(p! p! q! q!) of them with weight p! q!/36
first = sum(factorial(12) / (factorial(p) * factorial(6 - p)) ** 2 * (factorial(p) * factorial(6 - p) / 36) ** 2 for p in range(7))
out["twelve kinds, first square by hand"] = first
low, high = b.states(b.groups(12, (), 0), (0, 0)), b.states(b.groups(12, (), 1), (0, 0))
assert abs((b.step(b.groups(12, (), 0), low, high) ** 2).sum() - first) < 1e-6
low, high = b.states(b.groups(12, (1,), 0), (1, 1)), b.states(b.groups(12, (1,), 1), (1, 1))
own = float((b.step(b.groups(12, (1,), 0), low, high) ** 2).sum())
out["twelve kinds, first square beside one wave"] = own
assert abs(own - .75 * first) < 1e-6                            # the wave that is there bars one direction in four
rows = {tuple(r["marks"]): r for r in node["twelve kinds, by marks"]}
head = node["by head, no spin and no label"]
for name, marks in (("nothing marked", ()), ("a pair", (10,)), ("a set of four", (8,)), ("three pairs", (6,))):
    assert abs(rows[marks]["lowest"][0] - head[name]["level"]) < 1e-6, name
# turning spin or label must not matter: what shows up at a higher turn shows up at none too
spread = {}
for marks, turns in (((), ((2, 0), (0, 2), (2, 2), (4, 4))), ((2,), ((2, 0), (2, 2), (4, 0))), ((1,), ((3, 1), (3, 3))), ((3,), ((3, 1), (1, 3))), ((4,), ((2, 2), (0, 2), (2, 0))), ((6,), ((2, 0), (0, 2)))):
    base = b.sector(12, marks)[0]
    for turn in turns:
        e = b.sector(12, marks, turn)[0]
        far = max((min(abs(base - x)) for x in e[:20]), default=0.)
        spread["%s, turn %s" % (marks, turn)] = {"lowest": float(e[0]) if len(e) else 0., "farthest from a level without turn": float(far)}
        assert far < 1e-5 and (not len(e) or e[0] > base[0] + 1)  # and the lowest level of each has no turn, or a half of each: that is how many states it stands for
out["twelve kinds, turned"] = spread
total = 0
for cut in itertools.combinations(range(16), 4):                # shapes inside twelve rows of four: where the edge steps
    rows_ = [0] * 12
    path, r, c = set(cut), 0, 4
    for s in range(16):
        if s in path:
            c -= 1
        else:
            rows_[r] = c; r += 1
    cols_ = [sum(x > i for x in rows_) for i in range(4)]
    big = small = down = under = 1
    for i, j in itertools.combinations(range(12), 2):
        big *= rows_[i] - rows_[j] + j - i; down *= j - i
    for i, j in itertools.combinations(range(4), 2):
        small *= cols_[i] - cols_[j] + j - i; under *= j - i
    total += big // down * (small // under)
out["fillings, sum over all marks"] = total
assert total == 2 ** 48


# ---- counting in angles: what no mixture changes is an average over all mixtures
def average(families, sets, strands_together):
    """Ways with family, spin and label at nought for so many sets, for two or three families. Every strand holds `sets` ends."""
    G = 2 * (4 * sets + 4)                                      # enough steps for every power that occurs
    ang = 2 * pi * np.arange(G) / G
    fam = np.meshgrid(*[ang] * (families - 1), indexing="ij")
    fam = [x.ravel() for x in fam]; fam.append(-sum(fam))
    y = np.exp(1j * np.array(fam))                              # families, points
    measure = np.prod([abs(y[i] - y[j]) ** 2 for i, j in itertools.combinations(range(families), 2)], axis=0) / factorial(families)
    s, t = np.meshgrid(ang, ang, indexing="ij"); s, t = s.ravel(), t.ravel()
    turn = np.array([np.exp(1j * (x * s + z * t)) for x, z in shapes.SPINS])
    spin = (2 * np.sin(s) ** 2) * (2 * np.sin(t) ** 2)
    # ends of one strand: coefficient of z^sets in the product of (1 + z y w), over families and turns
    poly = np.zeros((sets + 1, y.shape[1], turn.shape[1]), complex); poly[0] = 1
    for f in range(families):
        for w in range(4):
            poly[1:] = poly[1:] + poly[:-1] * (y[f][:, None] * turn[w][None, :])
    one = poly[sets]
    if strands_together:
        return float(((one ** 4 * measure[:, None]).mean(0) * spin).mean().real)
    return float((((one ** 3 * measure[:, None]).mean(0)) * ((one * measure[:, None]).mean(0)) * spin).mean().real)


angles = {}
for families, sets in ((2, 1), (2, 2), (3, 1), (3, 2), (3, 3)):
    row = {"one mixture for all four strands": average(families, sets, True), "quark strands and the electron's mixed separately": average(families, sets, False)}
    angles["%d families, %d sets" % (families, sets)] = row
    for k, v in row.items():
        assert abs(v - counts["ways that no mixture of families changes, by families and sets"][str(families)][str(sets)][k]) < 1e-3, (families, sets, k, v)
    print(families, sets, row, flush=True)
out["counting in angles"] = angles

# ---- likeness, by the projector on the 81 choices
keep = {}
for name, makers in shapes.likeness.items():
    # what every maker leaves alone: the common null space
    stack = [np.kron(np.kron(m, m), np.kron(m, m)) - np.eye(81) for m in makers]
    val = np.linalg.svd(np.vstack(stack), compute_uv=False)
    keep[name] = int(81 - (val > 1e-9).sum())
    assert keep[name] == counts["family part, by likeness and sets"][name]["ways"]["1"], name
small = [np.array([[0, -1, 0], [1, 0, 0], [0, 0, 0]], float), np.array([[0, 0, 0], [0, 0, -1], [0, 1, 0]], float)]     # small turns about two axes: all turns
mixes = small + [1j * np.diag([1, -1, 0]), 1j * (np.eye(3)[[1, 0, 2]] - np.diag([0, 0, 1]))]
for name, makers in (("three directions, all directions alike", small), ("any mixture", mixes)):
    I = np.eye(3)
    stack = [sum(np.kron(np.kron(np.kron(m if k == 0 else I, m if k == 1 else I), m if k == 2 else I), m if k == 3 else I) for k in range(4)) for m in makers]
    val = np.linalg.svd(np.vstack(stack), compute_uv=False)
    keep[name] = int(81 - (val > 1e-9).sum())
    assert keep[name] == counts["family part, by likeness and sets"][name]["ways"]["1"], name
out["one set, ways left, by projector"] = keep

# ---- the lifetime with the strength per proton in place of the pion form, as in section 9GL
old = json.load(open(os.path.join(HERE, "..", "twelve", "check.json")))["one at a time, life at 5e-28 m from the strength per proton, years"]
other = old * (5e-28 / 3.5e-29) ** 4
out["life at 3.5e-29 m by the other way, years"] = other
out["largest share by the other way"] = math.sqrt(other / 2.4e34)
json.dump(out, open(os.path.join(HERE, "check.json"), "w"), indent=1, default=float)
print(json.dumps({k: v for k, v in out.items() if k not in ("node, every kind on its own",)}, indent=1, default=float))
