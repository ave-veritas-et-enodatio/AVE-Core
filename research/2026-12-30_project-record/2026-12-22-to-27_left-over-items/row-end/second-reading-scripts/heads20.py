"""The one pattern with heads that lies lower at price 20: is it real, and how far does it hold?"""
import numpy as np, itertools, sys
import heads_core as H
E = 20.
K6 = H.K
e = np.array([H.bosons(E, (*h, H.plain8, H.plain3, H.plain3), K6) for h in H.some])
o = np.argsort(e)
print("lowest ten at price 20", np.round(e[o[:10]], 5))
best = H.some[o[0]]
print("pattern", [x.tolist() for x in best])
for m in (6, 8, 10):
    g = (np.arange(m) + .5) * 2 * np.pi / m
    K = np.array(list(itertools.product(g, repeat=3)))
    print("grid", m, "|", " ".join("%4.1f: %.5f" % (p, H.bosons(p, (*best, H.plain8, H.plain3, H.plain3), K)) for p in (17., 17.5, 18., 18.5, 19., 19.5, 20., 21., 22., 24., 30.)))
print("exclusion ", " ".join("%4.1f: %.5f" % (p, H.energy(p, H.plain8, H.plain3, H.plain3, True)[0]) for p in (17., 17.5, 18., 18.5, 19., 19.5, 20., 21., 22., 24., 30.)))
