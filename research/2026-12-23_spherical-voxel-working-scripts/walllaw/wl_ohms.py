"""Added after the fixed lines, for line one: if a wall's gap is the whole way between the two voxels it parts, do long waves of light meet the same ohms and the same pace on every foam?
A steady field E puts E.d on a wall that spans d, and a steady B puts B.a through a seam's triangle a. The energy per room then gives the foam's own epsilon and mu, as tables over directions.
Net from the second program (wl_check.net, scipy's Voronoi cells). Foams without order of 24 voxels, some drawn out as well; and what happens if the walls' gaps get shares of their own."""
import os
import numpy as np
from wl_check import net, HERE

out = []; say = lambda *t: (out.append(' '.join(map(str, t))), print(out[-1], flush=True)); worst = [0, 0]; r = np.random.default_rng(11); spread = []
for f in range(20):
    n = 24; L = np.diag([1.3, 1, 1 / 1.3] if f % 2 else [1., 1, 1]) * n ** (1 / 3); X = r.random((n, 3)) @ L; N = net(X, L, 2); V = abs(np.linalg.det(L))
    d = np.array([X[j] + np.array(t) @ L - X[i] for i, j, t in N['keys']]); eps = np.einsum('w,wa,wb->ab', N['A'] / N['l'], d, d) / V
    # a seam's triangle as a vector: half the cross product of two of its sides, taken from its three walls
    a = []
    for ring, le, ar in N['seams']: s = [g * d[w] for w, g, t in ring]; a.append(.5 * np.cross(s[0], s[1]))
    a = np.array(a); mu = np.linalg.inv(np.einsum('t,ta,tb->ab', N['le'] / N['ar'], a, a) / V); e = (abs(eps - np.eye(3)).max(), abs(mu - np.eye(3)).max()); worst = [max(x, y) for x, y in zip(worst, e)]
    g = np.exp(.1 * r.standard_normal(len(d))); gs = np.array([np.mean([g[w] for w, _, _ in ring]) for ring, _, _ in N['seams']])
    e2 = np.einsum('w,wa,wb->ab', N['A'] / N['l'] / g, d, d) / V; m2 = np.linalg.inv(np.einsum('t,ta,tb->ab', N['le'] / N['ar'] / gs, a, a) / V); spread.append(np.sqrt(np.trace(m2) / np.trace(e2)))
say('20 foams of 24 voxels thrown at random, ten of them drawn out: epsilon is one in every direction to %.0e, mu to %.0e, so ohms and pace are alike on all of them' % tuple(worst))
say('the same foams with gaps that differ by chance by 10 per cent from wall to wall: the ohms of the foams spread by %.2f per cent, mean %.4f' % (100 * np.std(spread), np.mean(spread)))
open(os.path.join(HERE, 'out', 'wl_ohms.txt'), 'w').write('\n'.join(out) + '\n')
