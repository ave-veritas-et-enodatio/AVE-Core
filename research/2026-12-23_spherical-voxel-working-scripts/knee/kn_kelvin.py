"""Does the count hang on our net? One voxel pushed on Kelvin's foam, 14 walls, loads that hop and are tied by area (section 9DU). Line Q2543.
Beside it the four-port net, both measured in shares of one over light's strength, as the loads' own store gives it. usage: kn_kelvin.py"""
import json
import time
from multiprocessing import Pool

from kn_lib import *


def share(D, speed, q): return q / (4 * np.pi * D.bulk * speed * SQUARES)


if __name__ == "__main__":
    out, res, t0 = [], {}, time.time()
    with Pool(4) as pool:
        for tie, m in ((.812, 6), (.5, 6), (1.2, 6)):
            net = Kelvin(tie); W = net.row(m); D = Coulomb(net, W, nq=8, nk=14, pool=pool); z = D(np.zeros((1, 3)), 0, 0)[0]
            say(out, "%s, tie %.3f by area: store of one voxel, others neutral, %.4f charges a beat for one wave; long waves %s, worked along four ways; %.0f s" % (net.name, tie, 1 / z, np.round(D.eps, 4), time.time() - t0))
            for most, wide in ((27, 113), (59, 169)) if tie == .812 else ((27, 113),):
                cl = Cluster(net, D, most, m=m, n=18, pool=pool); ts = [1e-9, .5, 1., np.pi / 2, np.pi]; ed = Edge(cl, wide, ts, n=20); p = np.zeros(cl.N); p[0] = 1; Q, full, near, V, bent = first_pair(cl, ed, p, 1.4 / z * SQUARES)
                e = cl.energy(Q * p, V, bent); say(out, "  bent on %3d voxels, edge on %3d: first pair at %.4f charges for one share of the mix, %.4f beats; near for five places along the row %s; share of one over light's strength %.3f; the store has grown to %.3f; %.0f s"
                                                  % (len(cl.C), len(ed.C), Q, V[0], np.round(near, 3), share(D, 1., Q), Q * z / SQUARES / V[0], time.time() - t0)); res["%g/%d" % (tie, len(cl.C))] = [Q, V[0], share(D, 1., Q), e]
            one = share(D, 1., Q); n = 111.3 / (4 * np.pi * D.bulk * SQUARES); say(out, "  with one over the strength at 111.3 that is %.1f shares of the mix, %.1f electron charges and %.1f beats of energy" % (n, one * 111.3, n * e))
    keep(out, "kelvin.txt"); json.dump(res, open(os.path.join(OUT, "kelvin.json"), "w"), indent=1)
