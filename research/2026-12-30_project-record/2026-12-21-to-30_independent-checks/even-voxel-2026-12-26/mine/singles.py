"""Every single wall turned over, on foams without order: does any one of them pay?  And pairs of walls of one seam (2 of 3)."""
from vor import *
import sys
for seed in range(int(sys.argv[1]), int(sys.argv[2])):
    net = foam(80, 300 + seed, rounds=seed % 3); area = net.t.copy()
    for rule, r in (("alike", .85), ("area", .849)):
        net.t = area if rule == "area" else np.ones(len(area)); E, dip = price(net, r); ph = [np.array([.5, .5, .5]) * np.pi]
        one = np.ones(len(area)); e0 = net.level(one, r, E, ph); c = np.zeros(len(area)); k = np.zeros(len(area))
        for w in range(len(area)):
            s = one.copy(); s[w] = -1; c[w] = (net.level(s, r, E, ph) - e0) * net.n; k[w] = net.wrong(s).sum()
        o = np.argsort(c)[:3]
        print("foam %d (%d rounds) %s: %d walls, price %.3f (dip %.1e), all plus %.4f; cost of one wall over %.5f to %.3f; cheapest three have area %s; %d pay" % (seed, seed % 3, rule, len(area), E, dip, e0, c.min(), c.max(), np.round(area[o], 3), (c < 0).sum()), flush=True)
