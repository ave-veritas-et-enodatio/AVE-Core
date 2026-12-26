"""Added after the result, on a third reader's point: the least weight at rest over every price, and not only the first dip from above.

The third reader is the thread "Document the key vacuum framings". The table at rest is that of pm_rest.py, for the pairs that are even both
under a trade of light's signs and under the half turn that swaps their ends. Prices from -8 to 8 steps above a place's number of neighbors.
Usage: pm_every_price.py. Reads out/pairs.json, writes out/every_price.json."""
import json

import numpy as np

import pm_common as pm
import pm_rest as pr


def filling(net, r):
    """The table of one case of pairs.json, as in pm_rest.py. Nothing if the pair is not of the even kind."""
    a, way = np.array([complex(*x) for x in r["half-turned"]]), np.array(r["way"])
    size = (r["plain"] ** 2 + (abs(a) ** 2).sum()) ** .5
    n = way / np.linalg.norm(way)
    odd = None
    if net.kind == "seam":
        odd = np.array(r["odd voxel lies"])
        odd = odd - (odd @ n) * n
        u = odd / np.linalg.norm(odd)
    else:
        u = np.linalg.svd(n[None])[2][-1]
    trades = int(round(r["when light's plus and minus trade places"]))
    after, before = np.array([r["plain"], *((2 * np.outer(u, u) - np.eye(3)) @ a)]), np.array([r["plain"], *-a]) * trades
    sign = int(np.sign(np.vdot(before, after).real))
    return net.filling(r["plain"] / size, a / size, way, odd, sign) if (trades, sign) == (1, 1) else None


if __name__ == "__main__":
    nets, out = {k: pr.Net(k) for k in ("seam", "wall")}, {}
    for name, r in json.loads((pm.OUT / "pairs.json").read_text()).items():
        net = nets["seam" if "seam" in name or "corner" in name else "wall"]
        table = filling(net, r)
        if table is None:
            continue
        step, rows = len(net.bonds) / net.n, []
        for strength in (.1, .3, 1.):
            for cut in (0., .5, 1.):
                h, cells = pr.at_rest(net, net.levels(table, strength, cut))
                P = np.kron(np.eye(cells), pr.PRICE)
                size = lambda x: np.sort(np.abs(np.linalg.eigvalsh(h + x * P)))
                grid = np.round(np.arange(-8, step + 8.001, .01), 6)
                low = np.array([size(x)[0] for x in grid])
                part = {"first dip from above": grid > step - 2, "between": (grid <= step - 2) & (grid > 1), "around a price of nought": np.abs(grid) <= 1, "below": grid < -1}
                row = {"strength": strength, "cut": cut}
                for where, those in part.items():
                    i = np.flatnonzero(those)[low[those].argmin()]
                    row[where] = {"least level over the strength": float(low[i] / strength), "at price": float(grid[i]), "levels alike there": int((size(grid[i]) < low[i] + 1e-6).sum())}
                rows.append(row)
        out[name] = rows
        print("%-40s" % name, " | ".join("%s: %.3f to %.3f at %.2f to %.2f, %s levels" % (
            where, min(q[where]["least level over the strength"] for q in rows), max(q[where]["least level over the strength"] for q in rows), min(q[where]["at price"] for q in rows),
            max(q[where]["at price"] for q in rows), sorted({q[where]["levels alike there"] for q in rows})) for where in part), flush=True)
    pm.save("every_price.json", out)
