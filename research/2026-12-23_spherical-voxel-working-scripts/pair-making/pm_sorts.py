"""Added after the second reading, which pointed both out: what two more terms do at rest where the pairs have no plain part.

Every kind of pair leaves the foam free to make a double end and its own opposite charge plainly (a cut that is not half-turned). That stands at a
right angle to the price like the plain pairs do, so the price alone never brings a level to nought. And one kind allows a tie of a double end to its
opposite, with opposite signs for light's plus and minus. It lifts all levels of one sort of electron and lowers those of the other.
Every level here has light's minus: the lowest one above nought is what an electron costs, the highest one below, turned over, what a positron costs.
Usage: pm_sorts.py. Reads out/pairs.json and out/rest.json, writes out/sorts.json."""
import json

import numpy as np

import pm_common as pm
import pm_rest as pr

OWN, TIE = pr.kron(pr.X, pr.ONE, pr.ONE), pr.kron(pr.ONE, pr.X, pr.ONE)


def costs(part, price):
    h, p = part
    e = np.linalg.eigvalsh(h + price * p)
    return float(e[len(e) // 2]), float(-e[len(e) // 2 - 1])


def main():
    pairs, rest = (json.loads((pm.OUT / n).read_text()) for n in ("pairs.json", "rest.json"))
    second = pr.kron(pr.ONE, pr.X, pr.ONE)                                              # trading all charges of the second line
    net, out = pr.Net("seam"), {}
    for name, x in pairs.items():
        r = rest[name]
        kind = r["even under light's trade"], r["even under the half turn that swaps its ends"]
        if kind == (1, 1):
            continue
        a = np.array([complex(*c) for c in x["half-turned"]])
        way, odd = np.array(x["way"]), np.array(x["odd voxel lies"])
        odd = odd - (odd @ way) * way / (way @ way)
        size = (x["plain"] ** 2 + np.linalg.norm(a) ** 2) ** .5
        table = net.filling(x["plain"] / size, a / size, way, odd, kind[1])
        h, cells = pr.at_rest(net, net.levels(table, .3, .5))
        ties = "tie, opposite for light's plus and minus" in r["allowed at rest"]
        rows = []
        for own, tie in ((0, 0), (.3, 0)) + (((0, .2), (.3, .2)) if ties else ()):
            parts = pr.sorts(h + np.kron(np.eye(cells), own * OWN + tie * TIE), cells, second)
            grid = np.linspace(2, 8, 6001)
            sums = [sum(costs(parts[0], p)) for p in grid]
            best = grid[int(np.argmin(sums))]
            c = [costs(q, best) for q in parts]
            rows.append({"own pair": own, "tie": tie, "price": float(best), "an electron and a positron cost, for each sort": c, "weight of each sort": [sum(q) / 2 for q in c]})
            print("%-32s own pair %.1f, tie %.1f: at the best price %.3f the two sorts' electron and positron cost %.3f + %.3f and %.3f + %.3f" % (name, own, tie, best, *c[0], *c[1]), flush=True)
        out[name] = rows
    pm.save("sorts.json", out)


if __name__ == "__main__":
    main()
