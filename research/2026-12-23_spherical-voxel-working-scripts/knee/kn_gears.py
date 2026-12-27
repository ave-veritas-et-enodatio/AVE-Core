"""If one of the loads' own four numbers is moved alone, how far does the count at the first pair move, and how far 1/137 at the voxel? Line Q2550, on the four-port net.
Both loads of light, electric and magnetic, are taken from ../traffic/tr_net.py; the count from this folder's program. usage: kn_gears.py [STEP]
Writes out/gears.txt and .json"""
import json
import os
import sys
import time
from multiprocessing import Pool

from kn_lib import *

sys.path.insert(0, os.path.join(HERE, "..", "traffic"))
import tr_net as tr                                                                                            # noqa: E402

BASE = dict(tied=1.39, ports=.1, wound=.5, store=4.)


def light(how):
    """one over light's strength from one wave of charge one, electric and magnetic load, carried to long light"""
    k, w = tr.grid(12); x = {q: tr.sides(tr.row(12, **how), tr.UP, tr.SIDE, q, k, w, 1.) for q in (.2, .1)}; e, m = [(4 * x[.1][i] - x[.2][i]) / 3 for i in (0, 1)]
    return np.sqrt(e * m), np.sqrt(m / e)


def count(how, pool=None, most=47, wide=99):
    net = FourPorts(**how); D = Coulomb(net, net.row(8), pool=pool); cl = Cluster(net, D, most, pool=pool); p = np.zeros(cl.N); p[0] = 1; ed = Edge(cl, wide, [net.first])
    Q, full, near, V, bent = first_pair(cl, ed, p, .7, tol=1e-6); return Q * 90, V[0], 1 / D(np.zeros((1, 3)), 0, 0)[0]


if __name__ == "__main__":
    out, res, t0 = [], {}, time.time(); step = float(sys.argv[1]) if len(sys.argv) > 1 else .01; cases = [("as it is", BASE)] + [("%s %+g" % (p, s), {**BASE, p: BASE[p] * (1 + s)}) for p in BASE for s in (step, -step)]
    with Pool(4) as pool: loads = pool.map(light, [h for _, h in cases]); counts = [count(h, pool) for _, h in cases]
    for (name, _), (a, v), (q, V, z) in zip(cases, loads, counts): res[name] = [a * 240, v, q, V, z]; say(out, "%-14s one over light's strength %.3f, light's own speed %.4f hops; first pair at %.3f charges, %.4f hops; store, others neutral, %.5f" % (name, a * 240, v, q, V, z))
    for p in BASE:
        a, b = res["%s %+g" % (p, step)], res["%s %+g" % (p, -step)]; g = [np.log(a[i] / b[i]) / np.log((1 + step) / (1 - step)) for i in (0, 1, 2)]; res["gear " + p] = g
        say(out, "%-6s moved alone by one per cent: one over light's strength %+.3f, light's speed %+.3f, count %+.3f per cent; count over strength %+.3f" % (p, *g, g[2] / g[0]))
    say(out, "%.0f s" % (time.time() - t0)); keep(out, "gears.txt"); json.dump(res, open(os.path.join(OUT, "gears.json"), "w"), indent=1)
