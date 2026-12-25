"""Q883: a node on one voxel that takes only three sets at once, one from each family, worked exactly on all 48 waves of three families. Writes node.json.
One family has 16 waves: strand 1 to 4, label up or down, spin up or down. Its own node (section 9HB, grip/gr_node.py) takes one wave from every strand in the one way that treats the
strands alike and leaves label and spin at nought. Here the 65,536 fillings of one family are first taken apart into ladders: in each, the node climbs by one set at a time, and turning
strands, label or spin leads out of it to an equal one. The node of three sets climbs three such ladders at once, one step on each. So its levels come from small tables."""
import itertools, json, os
from collections import Counter, defaultdict
from math import cos, pi, sqrt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
wave = lambda strand, label, spin: 4 * strand + 2 * label + spin          # label 0 up, 1 down; spin the same
eps = {(0, 1): 1, (1, 0): -1}
pair = {(a, b): eps[a[0], b[0]] * eps[a[1], b[1]] for a in itertools.product((0, 1), repeat=2) for b in itertools.product((0, 1), repeat=2) if (a[0], b[0]) in eps and (a[1], b[1]) in eps}
terms = Counter()
for (p, q), (r, s) in (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))):
    for (a, b), x in pair.items():
        for (c, d), y in pair.items():
            who = {p: a, q: b, r: c, s: d}
            terms[tuple(who[k] for k in range(4))] += x * y
terms = {k: v for k, v in terms.items() if v}
least = min(map(abs, terms.values()))


def take(state, w):
    return (state ^ 1 << w, (-1) ** bin(state & (1 << w) - 1).count("1")) if state >> w & 1 else (None, 0)


def put(state, w):
    return (state | 1 << w, (-1) ** bin(state & (1 << w) - 1).count("1")) if not state >> w & 1 else (None, 0)


def weight(s):
    """Fillings of the four strands, and label and spin counted in halves."""
    n = [bin(s >> 4 * k & 15).count("1") for k in range(4)]
    bits = [w for w in range(16) if s >> w & 1]
    return tuple(n), sum(1 - 2 * (w // 2 % 2) for w in bits), sum(1 - 2 * (w % 2) for w in bits)


by = defaultdict(list)
for s in range(1 << 16):
    by[weight(s)].append(s)
place = {s: (k, i) for k, v in by.items() for i, s in enumerate(v)}
raise_by = [[(wave(k, l, m), wave(k + 1, l, m)) for l in (0, 1) for m in (0, 1)] for k in range(3)] + [[(wave(k, 0, m), wave(k, 1, m)) for k in range(4) for m in (0, 1)], [(wave(k, l, 0), wave(k, l, 1)) for k in range(4) for l in (0, 1)]]


def tops(key):
    """States of this weight that no raising turn moves: one for each equal family of states, as columns."""
    states, rows = by[key], []
    for moves in raise_by:
        hit = defaultdict(float)
        for j, s in enumerate(states):
            for up, down in moves:
                t, a = take(s, down)
                if a:
                    u, b = put(t, up)
                    if b:
                        hit[u, j] += a * b
        if hit:
            names = {u: i for i, u in enumerate(sorted({u for u, _ in hit}))}
            m = np.zeros((len(names), len(states)))
            for (u, j), v in hit.items():
                m[names[u], j] = v
            rows.append(m)
    if not rows:
        return np.eye(len(states))
    m = np.vstack(rows)
    _, val, vec = np.linalg.svd(m)
    rank = int((val > 1e-9).sum())
    return vec[rank:].T


def node_down(key):
    """The node's taking part, from weight key to the weight with one wave less on every strand."""
    low = (tuple(n - 1 for n in key[0]), key[1], key[2])
    if min(low[0]) < 0 or low not in by:
        return low, None
    m = np.zeros((len(by[low]), len(by[key])))
    for j, s in enumerate(by[key]):
        for t, x in terms.items():
            st, sign = s, 1
            for strand in (3, 2, 1, 0):
                st, q = take(st, wave(strand, *t[strand]))
                if not q:
                    break
                sign *= q
            else:
                m[place[st][1], j] += x * sign / least
    return low, m


def size(n, label, spin):
    """Number of equal ladders that turning strands, label and spin makes of one."""
    l = [n[i] - n[3] + 3 - i for i in range(4)]
    d = 1
    for i, j in itertools.combinations(range(4), 2):
        d *= l[i] - l[j]
    return d // 12 * (label + 1) * (spin + 1)


ladders, counted = [], 0
for n, label, spin in sorted({(tuple(v - k[0][3] for v in k[0]), k[1], k[2]) for k in by if k[0][0] >= k[0][1] >= k[0][2] >= k[0][3] and k[1] >= 0 and k[2] >= 0}):   # emptiest rung first
    rungs, top = [], []
    for step in range(5):
        k = (tuple(v + step for v in n), label, spin)
        top.append(tops(k) if max(k[0]) <= 4 and k in by else np.zeros((0, 0)))
    dims = [t.shape[1] if t.size else 0 for t in top]
    if not any(dims):
        continue
    down = []
    for step in range(1, 5):
        if dims[step] and dims[step - 1]:
            low, m = node_down((tuple(v + step for v in n), label, spin))
            down.append(top[step - 1].T @ m @ top[step])
        else:
            down.append(np.zeros((dims[step - 1], dims[step])))
    many = size(n, label, spin)
    counted += many * sum(dims)
    ladders.append(dict(strands=n, label=label, spin=spin, many=many, waves=sum(n), dims=dims, down=down))
assert counted == 1 << 16, counted


def table(parts, offset):
    """The node of several sets on several ladders at once: ladder i stands offset[i] rungs higher. Returns the table of node plus its return."""
    rungs = [k for k in range(-4, 5) if all(0 <= k + o <= 4 and p["dims"][k + o] for p, o in zip(parts, offset))]
    if not rungs:
        return None
    sizes = [int(np.prod([p["dims"][k + o] for p, o in zip(parts, offset)])) for k in rungs]
    at = np.concatenate([[0], np.cumsum(sizes)])
    H = np.zeros((at[-1], at[-1]))
    for i, k in enumerate(rungs[1:], 1):
        if rungs[i - 1] != k - 1:
            continue
        m = np.eye(1)
        for p, o in zip(parts, offset):
            m = np.kron(m, p["down"][k + o - 1])
        H[at[i - 1]:at[i], at[i]:at[i + 1]] = m
    return H + H.T


single = []
for i, p in enumerate(ladders):
    E = np.linalg.eigvalsh(-table([p], [0]))
    single += [(float(e), i) for e in E]
single.sort()
res = {"terms": len(terms), "ladders of one family, up to turns": len(ladders), "fillings they stand for": counted}
levels = Counter()
for e, i in single:
    levels[round(e, 9)] += ladders[i]["many"]
low = sorted(levels.items())[:6]
res["one family, lowest levels and how many states each"] = low
s = next(p for p in ladders if sum(p["strands"]) == 0 and p["label"] == p["spin"] == 0)
res["steps of the ladder with nothing turned, squared"] = [round(float((d ** 2).sum()), 9) for d in s["down"]]
res["ladders"] = [dict(strands=p["strands"], label=p["label"], spin=p["spin"], many=p["many"], dims=p["dims"], strongest_step=float(max((np.linalg.norm(d, 2) if d.size else 0.) for d in p["down"])), lowest=float(np.linalg.eigvalsh(-table([p], [0]))[0])) for p in ladders]


def three_sets(floor):
    """All levels of the node of three sets below -floor, worked for every choice of three ladders and every way they can stand against one another. What is left out by the bound cannot lie that low."""
    step = [max((np.linalg.norm(d, 2) if d.size else 0.) for d in p["down"]) for p in ladders]
    order = sorted((i for i in range(len(ladders)) if step[i] > 0), key=lambda i: -step[i])
    found, worked = [], 0
    for i in order:
        if 2 * cos(pi / 6) * step[i] * step[order[0]] ** 2 < floor:
            break
        for j in order:
            if 2 * cos(pi / 6) * step[i] * step[j] * step[order[0]] < floor:
                break
            for k in order:
                if 2 * cos(pi / 6) * step[i] * step[j] * step[k] < floor:
                    break
                for a, b in itertools.product(range(-4, 5), repeat=2):
                    H = table([ladders[i], ladders[j], ladders[k]], [0, a, b])
                    if H is None or H.shape[0] < 2:
                        continue
                    worked += 1
                    for e in np.linalg.eigvalsh(-H):
                        if e < -floor:
                            many = ladders[i]["many"] * ladders[j]["many"] * ladders[k]["many"]
                            found.append((float(e), many, (i, j, k), (0, a, b)))
    return found, worked


def say(p):
    n = p["strands"]
    return "strands %d%d%d%d, label %g, spin %g" % (*n, p["label"] / 2, p["spin"] / 2)


if __name__ == "__main__":
    json.dump(res, open(os.path.join(HERE, "node_one.json"), "w"), indent=1)
    found, worked = three_sets(1250.)
    groups = defaultdict(lambda: [0, Counter()])
    for e, many, who, offset in found:
        g = groups[round(e, 6)]
        g[0] += many
        # rungs are counted from the emptiest one a ladder has; waves on it make up the rest
        waves = [ladders[i]["waves"] + 4 * o for i, o in zip(who, offset)]
        base = min(waves)
        g[1][" + ".join(sorted(say(ladders[i]) for i in who)) + " | waves of the three families against the least: " + str(sorted(w - base for w in waves))] += many
    lowest = sorted(groups.items())
    ground, nxt = lowest[0][0], lowest[1][0]
    a, b = 72, 120
    by_head = {"in step": -sqrt(a ** 3 + 2 * b ** 3), "one family a set ahead": -float(np.linalg.eigvalsh(np.diag([sqrt(b * a * a), sqrt(b * b * b), sqrt(a * b * b)], 1) + np.diag([sqrt(b * a * a), sqrt(b * b * b), sqrt(a * b * b)], -1))[-1])}
    out = {"tables worked": worked, "lowest": ground, "states there": lowest[0][1][0], "next": nxt, "states there too": lowest[1][1][0], "least change costs": nxt - ground, "of the lowest, per cent": 100 * (ground - nxt) / ground, "by head": by_head,
           "levels": [{"level": e, "states": g[0], "who": dict(g[1])} for e, g in lowest[:14]], "one family": {k: v for k, v in res.items() if k != "ladders"}}
    # one wave more or less in one family
    single_wave = [e for e, _, who, _ in found if sorted((ladders[i]["strands"], ladders[i]["label"], ladders[i]["spin"]) for i in who) in ([((0, 0, 0, 0), 0, 0)] * 2 + [((1, 0, 0, 0), 1, 1)], [((0, 0, 0, 0), 0, 0)] * 2 + [((1, 1, 1, 0), 1, 1)])]
    out["one wave more or less costs"] = min(single_wave) - ground
    json.dump(out, open(os.path.join(HERE, "node.json"), "w"), indent=1)
    print(json.dumps(out, indent=1)[:6000])
