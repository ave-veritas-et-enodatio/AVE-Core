import sys
import numpy as np
from free_rule import *
name = sys.argv[1]
P, N = Firm(*ALL[name]), Firm(*ALL[name], rows=False)
mp, mn = P.moves(), N.moves()
TP = {x: P.table(mp, x) for x in (False, True)}
TN = {x: N.table(mn, x) for x in (False, True)}
for E in (2., 4., 8., 14.):
    out, no = [], []
    for m in np.arange(-1.5, 4.01, .25):
        e = [low(P.diag(E * P.ends + m / (3 * E) * P.nlines) - TP[x])[0] for x in (False, True)]
        out.append((m, e[0], e[1]))
    out = np.array(out); g = out[:, 1] - out[:, 2]
    i, j = int(np.argmax(g)), int(np.argmin(g))
    for m in (0.,):
        no = [low(N.diag(E * N.ends) - TN[x])[0] for x in (False, True)]
    print("%-7s price %4.1f | units: exclusion lower by up to %.5f (line %.2f/3E: %.5f and %.5f), higher by up to %.5f (line %.2f/3E) | no units: exclusion higher by %.5f" % (
        name, E, g[i], out[i, 0], out[i, 1], out[i, 2], -g[j], out[j, 0], no[1] - no[0]), flush=True)
