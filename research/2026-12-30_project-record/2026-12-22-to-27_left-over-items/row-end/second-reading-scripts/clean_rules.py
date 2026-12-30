"""All clean rules on a piece: at each voxel two moves over ports a and b trade places with the sign theta g_a g_b.
theta = -1: the ends exclude each other; theta = +1: they do not. g = the sides of a wall: a wall has a head and a tail if its two g differ.
(All g alike and theta = +1: nothing put in. All alike and theta = -1: the exclusion rule read from the lines.)"""
import itertools
import sys
import numpy as np
from free_rule import *


def energies(name, E, m3, units=True):
    P = Firm(*ALL[name], rows=units)
    mv = P.moves()
    ports = [(v, w) for v in range(P.n) for w in P.at[v]]
    free = [p for p in ports if p[1] != P.at[p[0]][0]]                  # the first port of every voxel has g = + (only products count)
    out = []
    d = P.diag(E * P.ends + m3 / (3 * E) * P.nlines)
    combos = list(itertools.product((1, -1), repeat=len(free)))
    if len(combos) > 5000:
        rng = np.random.default_rng(0)
        combos = [combos[i] for i in rng.permutation(len(combos))[:int(sys.argv[4]) if len(sys.argv) > 4 else 200]] + [combos[0]]
    for theta in (1, -1):
        for c in combos:
            g = {p: 1 for p in ports}
            g.update(dict(zip(free, c)))
            def rule(conf, w):
                s = 1
                for v in P.walls[w]:
                    for b in P.at[v]:
                        if b < w and conf >> b & 1 and theta * g[v, w] * g[v, b] < 0:
                            s = -s
                return s
            headed = sum(g[i, w] != g[j, w] for w, (i, j) in enumerate(P.walls))
            # up to turning over all g of a voxel: is there a choice in which no wall has a head?
            out.append((low(d - P.table(mv, rule=rule))[0], theta, c, headed))
    return P, out


if __name__ == "__main__":
    name, E, m3 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
    for units in (True, False):
        P, out = energies(name, E, m3, units)
        plain = [o for o in out if o[1] == 1 and all(x == 1 for x in o[2])][0][0]
        excl = [o for o in out if o[1] == -1 and all(x == 1 for x in o[2])][0][0]
        for theta in (1, -1):
            e = np.sort([o[0] for o in out if o[1] == theta])
            print(name, "units" if units else "no units", "price", E, "line", m3, "|", "no exclusion" if theta == 1 else "exclusion", "lowest %.6f (shared by %d of %d) highest %.6f; all walls with two equal sides %.6f" % (e[0], (e < e[0] + 1e-7).sum(), len(e), e[-1], plain if theta == 1 else excl), flush=True)
