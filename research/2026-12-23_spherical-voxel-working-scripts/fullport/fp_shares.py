"""How much of the net is taken and how often four lines end together, exactly for layers of four voxels, next to the averages of the endless net. Writes shares.json.
Both are read off from how the largest factor of the layer product changes when a taken contact, or a node, is given a little more or less weight."""
import json, math, os
import fp_layers as L

HERE = os.path.dirname(os.path.abspath(__file__))
n, step, out = 4, .01, {}
logs = {}
for y in (1 - step, 1 + step):                               # weight of a node
    cut, tables, turns = L.prepare(n, True, (0, 0, 0, 0), y)
    for x in (.4, .5, .6, .7, .8):
        logs["node", y, x] = math.log(L.factor(cut, tables, turns, x)[0])
cut, tables, turns = L.prepare(n, True, (0, 0, 0, 0))
for x in (.4, .5, .6, .7, .8):
    a, b = (math.log(L.factor(cut, tables, turns, x * y)[0]) for y in (1 - step, 1 + step))
    span = math.log((1 + step) / (1 - step))
    out[str(x)] = {"contacts taken": (b - a) / span / (2 * n), "voxels that are nodes": (logs["node", 1 + step, x] - logs["node", 1 - step, x]) / span / n}
    print(x, out[str(x)], flush=True)
json.dump(out, open(os.path.join(HERE, "shares.json"), "w"), indent=1)
