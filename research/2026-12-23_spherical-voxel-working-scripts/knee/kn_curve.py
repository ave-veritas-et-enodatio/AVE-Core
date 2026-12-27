"""The charge curve on the four-port net: one voxel, a patch, and what the light wave does. Lines Q2537 to Q2539.

one TIED      one voxel pushed, every other voxel of the endless net neutral: first pair for growing clusters, the curve up to it, and the energy worked two ways;
              then the cage of section 9TC, 34 neutral neighbors and nought beyond
patch TIED    5, 17 and 35 voxels pushed alike
Writes out/curve_<task>_<tied>.txt and .json. Charges are for 15 waves a side for each known kind, 90 shares of the mix."""
import json
import sys
import time
from multiprocessing import Pool

from kn_lib import *

SHARES = 90


def ready(tied, pool):
    net = FourPorts(tied); return net, Coulomb(net, net.row(8), pool=pool)


def walk(cl, patch, Q, steps):
    """voltage in the middle and mean voltage of the patch on the way up to a push Q"""
    V, rows = None, []
    for x in np.linspace(0, 1, steps + 1)[1:]: V, bent, _ = cl.solve(x * Q * patch, None if V is None else V * x / last); last = x; rows.append((x * Q, V[0], float((cl.count * patch) @ V), cl.energy(x * Q * patch, V, bent)))
    return np.array(rows)


def summed(rows):
    """push summed over the charge: Simpson from nought on, the mean voltage starting as a straight line"""
    from scipy.integrate import simpson
    return simpson(np.append(0, rows[:, 2]), x=np.append(0, rows[:, 0]))


def one(tied):
    out, res, t0 = [], {}, time.time()
    with Pool(4) as pool:
        net, D = ready(tied, pool); z = D(np.zeros((1, 3)), 0, 0)[0]
        say(out, "tied part %g: store of one voxel with every other neutral %.5f charges a hop for one wave; the net's long-wave capacitor on a port %.5f" % (tied, 1 / z, D.c)); res["store"] = 1 / z; rows = []
        for most, wide in ((17, 99), (35, 99), (47, 99), (87, 99), (87, 191)):
            cl = Cluster(net, D, most, pool=pool); ed = Edge(cl, wide, [net.first]); p = np.zeros(cl.N); p[0] = 1; Q, full, near, V, bent = first_pair(cl, ed, p, .5 * tied)
            say(out, "  worked bent on %3d voxels, edge on %3d: first pair at %.2f electron charges, %.4f hops; voltages next to it %s" % (len(cl.C), len(ed.C), Q * SHARES, V[0], np.round(full[1:5], 3))); rows.append((len(cl.C), len(ed.C), Q * SHARES, V[0]))
        res["first pair"] = rows; r = walk(cl, p, Q, 16); e = cl.energy(Q * p, V, bent)
        say(out, "  energy up to there: from the push %.4f, from the levels %.4f hops; as a straight line %.4f; the store has grown to %.3f of a straight line's charge" % (summed(r) * SHARES, e * SHARES, .5 * Q * Q * z / cl.squares * SHARES, Q * z / cl.squares / V[0]))
        small = walk(cl, p, 1 / SHARES, 1)[0]; say(out, "  one electron charge: %.4f hops, %.2f per cent of the ceiling, %.5f hops of energy" % (small[1], 100 * small[1] / V[0], small[3] * SHARES))
        res.update(curve=(r * [SHARES, 1, 1, SHARES]).tolist(), ceiling=V[0], charges=Q * SHARES, energy=e * SHARES, summed=summed(r) * SHARES, one=[small[1], small[3] * SHARES])
        cage = Cluster(net, D, 35, m=12, n=12, pool=pool); cage.Dcc = np.linalg.inv(cage.chi); ed = Edge(cage, 35, [net.first]); p = np.zeros(cage.N); p[0] = 1; Q, full, near, V, bent = first_pair(cage, ed, p, .6 * tied)
        say(out, "  the cage of section 9TC, 34 neutral neighbors and nought beyond: first pair at %.3f electron charges, %.4f hops" % (Q * SHARES, V[0])); res["cage"] = [Q * SHARES, V[0]]
    say(out, "  %.0f s" % (time.time() - t0)); keep(out, "curve_one_%g.txt" % tied); json.dump(res, open(os.path.join(OUT, "curve_one_%g.json" % tied), "w"), indent=1)


def patch(tied):
    out, res, t0 = [], {}, time.time()
    with Pool(4) as pool:
        net, D = ready(tied, pool); say(out, "tied part %g, voxels pushed alike, every other voxel neutral" % tied)
        for n, most, start in ((5, 47, .7 * tied), (5, 87, .7 * tied), (17, 87, tied), (17, 99, tied), (35, 99, 1.2 * tied), (35, 125, 1.2 * tied)):
            cl = Cluster(net, D, most, pool=pool); ed = Edge(cl, 191, [net.first]); inside = np.cumsum(cl.count) <= n; assert cl.count[inside].sum() == n; p = inside / n; Q, full, near, V, bent = first_pair(cl, ed, p, start)
            e = cl.energy(Q * p, V, bent); say(out, "  %2d voxels, worked bent on %3d: first pair of the heavy loads at %.2f charges in all, %.2f on each; voltage in the middle %.4f hops, orbit by orbit %s; energy %.2f hops"
                                              % (n, len(cl.C), Q * SHARES, Q * SHARES / n, V[0], np.round(full[:8], 3), e * SHARES)); res[n] = dict(bent=len(cl.C), charges=Q * SHARES, middle=V[0], energy=e * SHARES, volts=full.tolist())
            res[n]["curve"] = (walk(cl, p, Q, 8) * [SHARES, 1, 1, SHARES]).tolist()
    say(out, "  %.0f s" % (time.time() - t0)); keep(out, "curve_patch_%g.txt" % tied); json.dump(res, open(os.path.join(OUT, "curve_patch_%g.json" % tied), "w"), indent=1)


if __name__ == "__main__": {"one": one, "patch": patch}[sys.argv[1]](float(sys.argv[2]))
