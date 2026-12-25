"""What keeps out of its like's way spreads, what does not can gather: three ends on a cube of eight grains, worked exactly (Q747); a twisted end with a bare twist on it, and what a bare twist may cost (Q748).
Usage: ga_gather.py
The cube: twelve links, one hop (-1) on each, at most one end to a grain. All 336 ways to stand of three ends that can be told apart are set up. Ends of one kind are then made alike: plain ones even, twisted ones odd under every swap."""
import itertools, json
import numpy as np

CORNERS = list(itertools.product((0, 1), repeat=3))
LINKED = {(i, j) for i, a in enumerate(CORNERS) for j, b in enumerate(CORNERS) if sum(abs(x - y) for x, y in zip(a, b)) == 1}


def cube(ends):
    """Hopping of ends that can be told apart, and for each swap order of the ends the shuffle of the ways to stand."""
    ways = list(itertools.permutations(range(8), ends))
    at = {w: n for n, w in enumerate(ways)}
    H = np.zeros((len(ways),) * 2)
    for w, n in at.items():
        for e in range(ends):
            for g in range(8):
                if (w[e], g) in LINKED and g not in w:
                    H[at[w[:e] + (g,) + w[e + 1:]], n] = -1
    swaps = {p: np.array([at[tuple(w[i] for i in p)] for w in ways]) for p in itertools.permutations(range(ends))}
    return H, swaps


def odd(p):
    return -1 if sum(p[i] > p[j] for i, j in itertools.combinations(range(len(p)), 2)) % 2 else 1


def lowest(H, swaps, kinds, sign):
    """Lowest energy with the ends of the given kinds; sign -1: ends of one kind are odd under a swap. Also how much of the state stays the same whatever two ends are swapped."""
    allowed = [p for p in swaps if all(kinds[p[i]] == kinds[i] for i in range(len(kinds)))]
    P = sum((odd(p) if sign < 0 else 1) * np.eye(len(H))[swaps[p]] for p in allowed) / len(allowed)
    v, u = np.linalg.eigh(P)
    B = u[:, v > .5]
    e, w = np.linalg.eigh(B.T @ H @ B)
    state = B @ w[:, 0]
    even = sum(state[s] for s in swaps.values()) / len(swaps)
    return {"lowest": float(e[0]), "how often": int((abs(e - e[0]) < 1e-9).sum()), "part that no swap changes": float(even @ even)}


def frames():
    """The 48 double turns of a cube as unit quaternions."""
    q = [np.array(v) for v in itertools.product((-1, 0, 1), repeat=4) if sum(map(abs, v)) == 1] + [np.array(v) / 2 for v in itertools.product((-1, 1), repeat=4)]
    q += [np.array(v) / 2 ** .5 for v in itertools.product((-1, 0, 1), repeat=4) if sum(map(abs, v)) == 2]
    return np.array(q, float)


def product(a, b):
    return np.array([a[0] * b[0] - a[1:] @ b[1:], *(a[0] * b[1:] + b[0] * a[1:] + np.cross(a[1:], b[1:]))])


def characters():
    """How often each kind of state comes: the traces of the 48 double turns on twisted ends (odd under a full turn), on a bare twist (a half unit of spin) and on plain ends (even)."""
    Q = frames()
    find = lambda q: int(np.argmax(Q @ q))
    traces = {"twisted": [], "twist": [], "plain": []}
    minus = np.array([find(-q) for q in Q])
    one = np.eye(48)
    for g in Q:
        L = one[[find(product(g, q)) for q in Q]].T                                                        # the turn g acting on functions of the frame
        for name, s in (("twisted", -1), ("plain", 1)):
            traces[name].append(np.trace(L @ (one + s * one[minus]) / 2))
        traces["twist"].append(2 * g[0])
    return {k: np.array(v) for k, v in traces.items()}


if __name__ == "__main__":
    H, swaps = cube(3)
    out = {"three ends on a cube": {name: {str(n): lowest(H, swaps, kinds, s) for n, kinds in ((1, (0, 0, 0)), (2, (0, 0, 1)), (3, (0, 1, 2)))} for name, s in (("plain", 1), ("twisted", -1))}}
    H2, swaps2 = cube(2)
    out["two ends on a cube"] = {name: {str(n): lowest(H2, swaps2, kinds, s) for n, kinds in ((1, (0, 0)), (2, (0, 1)))} for name, s in (("plain", 1), ("twisted", -1))}
    c = characters()
    out["traces: twisted end times bare twist less twice a plain end, largest"] = float(abs(c["twisted"] * c["twist"] - 2 * c["plain"]).max())
    out["states: twisted end, bare twist, plain end"] = [int(round(max(c[k]))) for k in ("twisted", "twist", "plain")]
    cost = json.load(open("../minus/one.json"))["cost of a plain end"]
    out["a grain of the medium of section 9CE"] = {side: {"K": K, "bare twist may cost up to": 3 - K, "energy a grain for a bare twist that costs 0, 2, 4, 6": [-(3 - K - x) ** 2 / 36 for x in (0, 2, 4, 6)], "ends to a grain": [(3 - K - x) / 18 for x in (0, 2, 4, 6)]} for side, K in cost.items()}
    json.dump(out, open("gather.json", "w"), indent=1)
    print(json.dumps(out, indent=1))
