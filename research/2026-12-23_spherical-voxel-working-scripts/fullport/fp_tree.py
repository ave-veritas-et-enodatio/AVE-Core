"""Averages on the endless net: every contact feels only the average of the net beyond it, as on a net without rings. Writes tree.json.
The part of a net beyond one contact is summed up in one number u: how much more often its root contact carries one given line than nothing.
Worked from the voxel's own list, for any number of ports and strands, with and without nodes. The formulas by head are checked against it.
Last, what it costs on the endless net to lead a flow through a layer: a weak push on every contact, the flow it drives, and from the two the cost."""
import itertools, json, os
from collections import Counter
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def lists(z, N, nodes):
    """Voxel states by the number of taken ports: with nothing on the root port, with one given line coming in by it; and all states, nodes among them."""
    ways = {((0,) * N, 0): 1}
    for _ in range(z - 1):
        new = Counter()
        for (f, taken), w in ways.items():
            new[f, taken] += w
            for i in range(N):
                for s in (1, -1):
                    new[f[:i] + (f[i] + s,) + f[i + 1:], taken + 1] += w
        ways = new
    ones = (1,) * N
    ok = lambda f: not any(f) or (nodes and (f == ones or f == tuple(-v for v in ones)))
    empty, line, node = Counter(), Counter(), Counter()
    for (f, taken), w in ways.items():
        g = (f[0] - 1,) + f[1:]                              # the root port brings one line of strand 0 in
        if ok(f):
            empty[taken] += w
        if ok(g):
            line[taken] += w
            if any(g):
                node[taken] += w
    return empty, line, node


def solve(x, z=4, N=4, nodes=True):
    """The steady value of u, by halving: how a line fares when it is a little on the way down, starting from the full side."""
    empty, line, node = lists(z, N, nodes)
    step = lambda u: x * sum(w * u ** t for t, w in line.items()) / sum(w * u ** t for t, w in empty.items())
    lo, hi = 1e-9, 1e6
    if step(lo) / lo <= 1:
        return 0.0
    if step(hi) / hi >= 1:
        return float("inf")
    for _ in range(200):
        mid = (lo * hi) ** .5
        lo, hi = (mid, hi) if step(mid) > mid else (lo, mid)
    return lo


def edges(z, N, nodes):
    """Weights at which u leaves nought, and at which it runs away. For an even number of ports: only there can every port be taken by a line that goes on."""
    empty, line, _ = lists(z, N, nodes)
    low = 1 / line[1]
    top = max(line)
    return low, empty[top - 1] / line[top]


def shares(x, z=4, N=4, nodes=True):
    """Shares of taken contacts and of voxels that are nodes; and of a lone end's voxels with three empty ports (four ports only)."""
    u = solve(x, z, N, nodes)
    if u in (0.0, float("inf")):
        return u, 0.0 if u == 0 else 1.0, None, None
    taken = 2 * N * u * u / x
    empty, line, node = lists(z, N, nodes)
    all_states = sum(w * u ** t for t, w in empty.items()) + 2 * N * u * sum(w * u ** t for t, w in line.items())
    # a node is counted once for each port as root; the root's port carries any of 2N lines
    nodes_share = 2 * N * u * sum(w * u ** t for t, w in node.items()) / all_states
    # by the way the list is made the root port is any one port, so the shares above are shares of all voxels
    lone = 4 * u, 4 * line[3] * u ** 3
    return u, taken / (1 + taken), nodes_share, lone[0] / sum(lone) if z == 4 else None


def cost(x, nodes=True, push=1e-4):
    """Cost of a flow for each layer times the voxels of the layer, on the endless four-port net with two ports up and two down. Returned for one line, for one line with another
    strand's line against it, and for one with another strand's line beside it. Up to whole nodes the flow that costs the least is meant, so its common part is left out."""
    up = np.zeros((9, 4), int)
    for i in range(4):
        up[1 + i, i], up[5 + i, i] = 1, -1                   # state of a port: the line that goes out by it
    turned = np.array([0, 5, 6, 7, 8, 1, 2, 3, 4])           # the same contact seen from its other end
    voxel = []
    for p in itertools.product(range(9), repeat=4):          # ports: up, up, down, down
        f = sum(up[q] for q in p)
        if not f.any() or (nodes and (np.all(f == 1) or np.all(f == -1))):
            voxel.append(p)
    voxel = np.array(voxel)
    h = push * (np.array([3, -1, -1, -1]) / 4 if nodes else np.array([1, 0, 0, 0]))
    rise = np.concatenate([[1], x * np.exp(h), x * np.exp(-h)])  # weight of a contact by the line that goes out through a port above
    fall = np.concatenate([[1], x * np.exp(-h), x * np.exp(h)])
    above, below = np.full(9, .3), np.full(9, .3)            # what the net beyond says about a port above and a port below
    above[0] = below[0] = 1
    for _ in range(100000):
        w = np.stack([above[voxel[:, 0]], above[voxel[:, 1]], below[voxel[:, 2]], below[voxel[:, 3]]], 1)
        sent = []
        for port in (0, 2):
            v = np.bincount(voxel[:, port], np.prod(np.delete(w, port, 1), 1), 9)
            sent.append(v / v[0])
        new_below, new_above = (sent[0] * rise)[turned], (sent[1] * fall)[turned]
        off = abs(new_below - below).max() + abs(new_above - above).max()
        above, below = (above + new_above) / 2, (below + new_below) / 2
        if off < 1e-15:
            break
    share = sent[0] * above
    share /= share.sum()
    answer = (share[1] - share[5]) / h[0]                    # flow up on one contact for a push of one
    one = 1 / (4 * answer)                                   # a voxel has two contacts up; a flow of one costs one half over twice the answer
    return [.75 * one, 2 * one, one] if nodes else [one, 2 * one, 2 * one]


if __name__ == "__main__":
    out = {"edges": {}, "shares": {}, "lists on four ports": {k: dict(v) for k, v in zip(("root empty", "root brings a line in", "of these nodes"), lists(4, 4, True))}}
    for z in (4, 6):
        for N in range(2, z + 1):
            out["edges"]["%d ports, %d strands" % (z, N)] = {"with nodes": edges(z, N, True), "without": edges(z, N, False)}
    for x in (.34, .36, .4, .5, .6, .7, .75, .8, .85, .88):
        u, taken, node, three = shares(x)
        head = (3 * x - 1) / (24 - 27 * x)                       # by head: u squared
        assert abs(u * u / head - 1) < 1e-9 and abs(node - 48 * head ** 2 / (1 + 48 * head + 216 * head ** 2)) < 1e-9
        out["shares"][str(x)] = {"u": u, "contacts taken": taken, "voxels that are nodes": node, "lone end with three empty ports": three}
    out["cost of a flow times voxels, endless net"] = {str(x): {"with nodes": cost(x), "without": cost(x, False)} for x in (.4, .45, .5, .55, .6, .65, .7, .75, .8, .85)}
    json.dump(out, open(os.path.join(HERE, "tree.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))
