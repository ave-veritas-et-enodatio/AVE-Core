"""What one voxel may do with at most one line on each contact: lines pass, end alone (an electron or a quark), or end all together, one of every strand (a node).
Writes voxel.json. A port's state is 0 (nothing), +i (a line of strand i going out) or -i (one coming in)."""
import itertools, json, os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))


def flows(z, N):
    """How many ways to fill z ports give each net flow out, sorted by the number of taken ports. Port after port, so nothing is assumed about the outcome."""
    ways = {((0,) * N, 0): 1}
    for _ in range(z):
        new = Counter()
        for (f, taken), w in ways.items():
            new[f, taken] += w
            for i in range(N):
                for s in (1, -1):
                    new[f[:i] + (f[i] + s,) + f[i + 1:], taken + 1] += w
        ways = new
    return ways


def small(z, N):
    """The same with only the flows that matter kept: strands are alike, so a flow is kept as its sorted values. For large z and N."""
    ways = {((0,) * N, 0): 1}
    for left in range(z, 0, -1):
        new = Counter()
        for (f, taken), w in ways.items():
            new[f, taken] += w
            for i in range(N):
                for s in (1, -1):
                    g = tuple(sorted(f[:i] + (f[i] + s,) + f[i + 1:]))
                    new[g, taken + 1] += w
        ways = new
    return ways


out = {"one line of every strand can end": {}, "listed twice": True}
for z in range(2, 9):
    for N in range(2, 9):
        w = small(z, N)
        nodes = sum(c for (f, t), c in w.items() if f in ((1,) * N, (-1,) * N))
        # any voxel state that leaves no single end behind but changes the total number of lines
        out["one line of every strand can end"]["%d ports, %d strands" % (z, N)] = nodes
        if z <= 4 and N <= 5:                                # second way: the plain list of every filling
            listed = 0
            for ports in itertools.product([0] + [s * (i + 1) for i in range(N) for s in (1, -1)], repeat=z):
                f = [sum((p > 0) - (p < 0) for p in ports if abs(p) == i + 1) for i in range(N)]
                listed += f in ([1] * N, [-1] * N)
            out["listed twice"] &= listed == nodes

w = flows(4, 4)
rest = {t: sum(c for (f, k), c in w.items() if k == t and f == (0,) * 4) for t in range(5)}
node = {t: sum(c for (f, k), c in w.items() if k == t and f in ((1,) * 4, (-1,) * 4)) for t in range(5)}
out["four strands, four ports"] = {"states": sum(rest.values()) + sum(node.values()), "nodes": sum(node.values()), "every port taken": rest[4] + node[4], "by taken ports, without nodes": rest}
one = [f for f in {f for f, _ in w} if sorted(map(abs, f)) == [0, 0, 0, 1]]
out["one end"] = {t: sum(c for (f, k), c in w.items() if k == t and f in one) for t in range(5)}
# two ends on one voxel, each with its line: any two lines in or out and the rest passing. A pair of opposite ends of one strand takes the ports of a line that passes.
two = [f for f in {f for f, _ in w} if sum(map(abs, f)) == 2]
out["two ends"] = {t: sum(c for (f, k), c in w.items() if k == t and f in two) + (rest[t] if t else 0) for t in range(5)}
allowed = {z: [N for N in range(2, 9) if N % 2 == 0 and N >= 4 and out["one line of every strand can end"]["%d ports, %d strands" % (z, N)]] for z in range(2, 9)}
out["numbers of strands left for each number of ports"] = allowed
json.dump(out, open(os.path.join(HERE, "voxel.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
