"""The figures of tw_node.py, tw_tree.py and tw_counts.py a second way. Writes check.json.
Node: built anew from four-vectors in place of label and spin, and the three families put side by side as one table of some ten million states, whose lowest levels are found by repeated use of the node.
Net: worked in angles in place of flows (four angles on a grid of 16 steps each, which is exact here). Reach: from the charges that the letting-go voxels carry. Life: three at once from the density of a nucleus."""
import itertools, json, os, sys
from collections import Counter, defaultdict
from math import factorial, pi, sqrt
import numpy as np
import scipy.sparse as sp

HERE = os.path.dirname(os.path.abspath(__file__))
load = lambda n: json.load(open(os.path.join(HERE, n)))
node, tree, counts = load("node.json"), load("tree.json"), load("counts.json")
out = {}


# ---- the node, built anew. A wave: strand 0 to 3 and one of four directions of a four-vector (label and spin together). The node takes one wave from every strand, summed over all directions v
# of the four-vector alike: the average of v_a v_b v_c v_d is that of pairs, so 1 for two different pairs and 3 for four equal ones.
def one_family(blocks):
    wave = lambda strand, a: 4 * strand + a
    terms = {}
    for t in itertools.product(range(4), repeat=4):
        x = (t[0] == t[1]) * (t[2] == t[3]) + (t[0] == t[2]) * (t[1] == t[3]) + (t[0] == t[3]) * (t[1] == t[2])
        if x:
            terms[t] = x
    key = lambda s: (tuple(bin(s >> 4 * k & 15).count("1") for k in range(4)), tuple(sum(s >> wave(k, a) & 1 for k in range(4)) % 2 for a in range(4)))
    by = defaultdict(list)
    for s in range(1 << 16):
        n, odd = key(s)
        by[tuple(n[i] - n[3] for i in range(3)), odd].append(s)
    tables = {}
    for name, (diff, odd) in blocks.items():
        states = by[diff, odd]
        at = {s: i for i, s in enumerate(states)}
        r, c, v = [], [], []
        for j, s in enumerate(states):
            for t, x in terms.items():
                u, sign = s, 1
                for strand in range(4):
                    w = wave(strand, t[strand])
                    if not u >> w & 1:
                        break
                    sign *= (-1) ** bin(u & (1 << w) - 1).count("1")
                    u ^= 1 << w
                else:
                    r.append(at[u]); c.append(j); v.append(x * sign)
        tables[name] = sp.csr_matrix((v, (r, c)), (len(states), len(states)), dtype=float)
    return terms, tables


terms, tab = one_family({"nothing turned": ((0, 0, 0), (0, 0, 0, 0)), "a pair of strands": ((1, 1, 0), (0, 0, 0, 0)), "one wave more": ((1, 0, 0), (1, 0, 0, 0))})
out["terms of the node, by weight"] = dict(Counter(terms.values()))
out["states of one family's tables"] = {k: v.shape[0] for k, v in tab.items()}
out["one family, lowest"] = {k: float(np.linalg.eigvalsh(-(v + v.T).toarray())[0]) for k, v in tab.items()}


def lowest(names, steps=90, want=3):
    """Lowest levels of the node of three sets on three tables side by side, by repeated use on one vector that has a share of everything. Only levels, not how often each comes."""
    A = [tab[n] for n in names]
    shape = tuple(a.shape[0] for a in A)

    def use(X):
        def through(ms, Y):
            for m in ms:                                            # act on the first axis, then turn the axes round
                Y = (m @ Y.reshape(m.shape[1], -1)).reshape((m.shape[0],) + Y.shape[1:]).transpose(1, 2, 0)
            return Y
        return -(through(A, X) + through([a.T.tocsr() for a in A], X))
    n = np.arange(np.prod(shape), dtype=float)
    q = (1 + np.cos(1.234 * n + .3) * np.sin(.777 * n ** 1.01)).reshape(shape)
    q /= np.linalg.norm(q)
    old, a, b, beta = np.zeros(shape), [], [], 0.
    for i in range(steps):
        w = use(q) - beta * old
        alpha = float((w * q).sum()); w -= alpha * q
        beta = float(np.linalg.norm(w)); a.append(alpha); b.append(beta)
        old, q = q, w / beta
    E = np.linalg.eigvalsh(np.diag(a) + np.diag(b[:-1], 1) + np.diag(b[:-1], -1))
    levels = []
    for e in E:
        if not levels or e - levels[-1] > 1e-3:
            levels.append(float(e))
    return {"states": int(np.prod(shape)), "levels": levels[:want]}


out["three families side by side"] = {" + ".join(n): lowest(n) for n in (("nothing turned",) * 3, ("nothing turned", "nothing turned", "a pair of strands"), ("nothing turned", "nothing turned", "one wave more"))}
first = {round(l["level"], 3) for l in node["levels"]}
want = [("nothing turned",) * 3, [node["lowest"], node["next"]]], [("nothing turned", "nothing turned", "a pair of strands"), [-1645.325649, -1590.999495]], [("nothing turned", "nothing turned", "one wave more"), [-node["one wave more or less costs"] * -1 + node["lowest"]]]
for names, levels in want:
    got = out["three families side by side"][" + ".join(names)]["levels"]
    for l, g in zip(levels, got):
        assert abs(l - g) < 2e-3, (names, levels, got)


# ---- weights of a contact by listing every filling of its lanes
def listed(lanes, x):
    w = Counter()
    for fill in itertools.product(range(9), repeat=lanes):
        f = [0] * 4
        for g in fill:
            if g:
                f[(g - 1) // 2] += 1 - 2 * ((g - 1) % 2)
        w[tuple(f)] += x ** sum(g > 0 for g in fill)
    return w


# ---- the net in angles
G = 16
grid = np.indices((G,) * 4)
flow = np.where(grid > G // 2, grid - G, grid)
total = sum(np.exp(2j * pi * grid[i] / G) for i in range(4))         # not used for flows, only its angles
angle_sum = 2 * pi * grid.sum(0) / G


def by_angles(lanes, sets, x, most=6000):
    W = np.zeros((G,) * 4)
    for f, w in listed(lanes, x).items():
        W[f] = w
    gate = 1 + (0 if sets is None else sum(2 * np.cos(m * angle_sum) for m in range(sets, lanes + 1, sets)))
    mu = W / W.sum()
    for _ in range(most):
        hat = np.fft.fftn(mu).real
        new = W * np.fft.ifftn(hat ** 3 * gate).real
        new = np.clip(new, 0, None); new /= new.sum()
        new = (new + mu) / 2
        off = abs(new - mu).max(); mu = new
        if off < 1e-15:
            break
    hat = np.fft.fftn(mu).real
    pass_on, let_go = float((hat ** 4).mean()), float((hat ** 4 * (gate - 1)).mean())
    lone = float((hat ** 4 * gate * np.cos(2 * pi * grid[3] / G)).mean())
    p = np.where(W > 0, mu * mu / np.where(W > 0, W, 1), 0); p /= p.sum()
    return {"let go": let_go / (pass_on + let_go), "lone end": lone / (pass_on + let_go), "no flow": float(p[0, 0, 0, 0])}


name = {(3, 3): "3 lanes, lets go of 12 lines at a time", (1, 1): "1 lane, lets go of 4 lines at a time", (3, 1): "3 lanes, lets go of 4 lines at a time"}
worst, rows = 0., {}
for (k, n), xs in (((3, 3), (.3, .6, 1., 1.3)), ((1, 1), (.6, .8)), ((3, 1), (.6,))):
    for x in xs:
        a = by_angles(k, n, x)
        b = next(r for r in tree["looks"][name[k, n]] if abs(r["x"] - x) < 1e-9)
        pairs = ((a["let go"], b["voxels that let go, share"]), (a["lone end"], b["a lone end, weight against none"]), (a["no flow"], b["contacts with no flow"]))
        d = max(abs(u / v - 1) for u, v in pairs)
        worst = max(worst, d)
        rows["%s, x %.2f" % (name[k, n], x)] = {**a, "largest difference from tree.json": d}
out["net in angles"] = rows
assert worst < 1e-6, worst
# upper edge from the net itself: the weight of a lone end falls to nought like a square root
r = {round(v["x"], 2): v["a lone end, weight against none"] ** 2 for v in tree["looks"][name[3, 3]]}
out["upper edge, from where a lone end's weight runs out"] = float(1.54 + r[1.54] * (1.54 - 1.5) / (r[1.5] - r[1.54]))
old = json.load(open(os.path.join(HERE, "..", "fullport", "tree.json")))["shares"]
for v in tree["looks"][name[1, 1]]:
    o = old[str(v["x"])]
    assert abs(v["voxels that let go, share"] - o["voxels that are nodes"]) < 1e-9 and abs(v["lanes taken"] - o["contacts taken"]) < 1e-9
out["one lane and four lines, saved figures of section 9GI"] = "the same to 1e-9"

# ---- reach from the charges of the voxels that let go: each carries 12 lines, which is 6 in the unit in which four alike are one flow; ways on in space add up to two thirds of b squared
reach = {}
for v in tree["looks"][name[3, 3]]:
    if v["x"] >= .3:
        far = sqrt(2 / 3 * v["flow driven by a push: apart, all alike"][1] / (v["voxels that let go, share"] * 36))
        reach["%.2f" % v["x"]] = [far, v["reach of the second light, contacts"]]
        assert abs(far / v["reach of the second light, contacts"] - 1) < .02
out["reach, from charges and from flows"] = reach

# ---- push on another strand's end: cost of steady flows of one strand and of two, from the two ways a flow can go
k1, k2 = next(v for v in tree["looks"][name[3, 3]] if v["x"] == 1.)["flow driven by a push: apart, all alike"]
far = np.eye(4) - .25                                                # beyond the reach only the parts in which strands differ are left
out["beyond the reach, push between ends of two strands over that between two of one"] = float(far[0, 1] / far[0, 0])

# ---- three at once, from a nucleus: three protons or neutrons on one spot, each giving up its three quarks with the published strength, three light things leaving
HBARC, HBAR, YEAR = .1973269804, 6.582119569e-25, 3.15576e7          # GeV fm, GeV s, s
density, give, energy = .16 * HBARC ** 3, .0144, 3 * .939            # nucleons in GeV^3; GeV^3 (arXiv 2111.01608); GeV
rate_at_one = density ** 2 * give ** 6 * energy ** 2 / (256 * pi ** 3) * (energy / 3) ** 3   # times d to the 28, d in 1/GeV
known = HBAR / (1.2e26 * YEAR)
out["three at once, largest spacing from a nucleus, m"] = (known / rate_at_one) ** (1 / 28) * HBARC * 1e-15
# one at a time with the same published strength, in place of the pion form
MP = .93827208816
rate = lambda d: MP / (32 * pi) * (give * (1 + 1.27) / .13 / sqrt(2)) ** 2 * (d / .1973269804e-15) ** 4
one = HBAR / rate(5e-28) / YEAR
out["one at a time, life at 5e-28 m from the strength per proton, years"] = one
out["spacing for the known life from that, m"] = 5e-28 * (one / 2.4e34) ** .25
json.dump(out, open(os.path.join(HERE, "check.json"), "w"), indent=1, default=float)
print(json.dumps(out, indent=1, default=float))
