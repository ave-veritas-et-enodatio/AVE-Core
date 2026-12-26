"""Exchanges that turn the whirl, with the sign put in: how many levels meet at each balance, and are they light?

A light electron alone is four levels whose energy leaves nought in a straight line with the wave number. Kelvin's foam, 45 choices of strengths
(seams against walls, cuts against steps), at rest and at three other waves that the mirror and the film keep.
Usage: sw_twos.py walls|seams 1|-1 (like signs, extra minus)"""
import collections
import sys

import sw_common as sw


def main(name, sign):
    net = sw.lp.Net("kelvin", 2)
    pl, count, fast = net.places, collections.Counter(), collections.defaultdict(list)
    for seam in (.2, .35, .5, .7, 1., 1.4, 2., 3., 5.):
        for cut in (.3, .6, 1., 1.6, 2.5):
            f = net.fold(sw.turning(pl, 0., sign, sw.NETS[name], 1., seam, cut))
            for q, k in sw.special(pl).items():
                for p, _ in sw.balances(f.at(k)):
                    m, least, most = sw.speeds(f, k, p)
                    key = "%s, %d levels, %s" % (q, m, "straight" if least > 1e-3 else "partly" if most > 1e-3 else "bent")
                    count[key] += 1
                    fast[key].append(most)
    print(name, "| like signs" if sign == 1 else "| extra minus", "| balances", sum(count.values()))
    for k in sorted(count):
        print("    %-26s %4d   fastest %.3f" % (k, count[k], max(fast[k])))
    sw.save("twos_%s_%d.json" % (name, sign), {"balances": sum(count.values()), **{k: {"times": count[k], "fastest": max(fast[k])} for k in sorted(count)}})


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]))
