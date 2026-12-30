import itertools
from math import pi, sqrt
PAIRS = list(itertools.combinations(range(4), 2)); CUTS = [(0,), (1,), (2,), (3,), (0, 1), (0, 2), (0, 3)]; FCC = [1, 0, 1, 1, 0, 1]
def share(p):
    cut = min(sum(p[k] for k, (i, j) in enumerate(PAIRS) if (i in S) != (j in S)) for S in CUTS); t = 0
    for c in itertools.combinations(range(6), 3):
        comp = {n: n for n in range(4)}; ok = True
        for k in c:
            a, b = comp[PAIRS[k][0]], comp[PAIRS[k][1]]
            if a == b: ok = False; break
            comp = {n: (a if v == b else v) for n, v in comp.items()}
        if ok: t += p[c[0]]*p[c[1]]*p[c[2]]
    return pi/6*cut**1.5/sqrt(t)
