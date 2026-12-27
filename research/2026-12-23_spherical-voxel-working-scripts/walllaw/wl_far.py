"""Added after the fixed lines: drawn and pressed much farther than the test note asked, corner line and edge. Light with whole lines; the noise of one voxel at one room, and the cost for each
room at the best size under a favorite room (3 and 10 N) and a springy wall (k = 5, 10). A favorite room does not mind the shape, so here light's noise alone has to keep the needles out."""
from wl_other import *

out = []; say(out, 'way           stretch   walls    seams   noise | favorite room 3 N, 10 N | springy wall 5, 6, 7, 10, 20')
for way, fs in (('corner line', (.0007, .002, .01, .05, 20., 40., 100., 300., 1000., 3000.)), ('edge', (.0007, .002, .01, .05, .2, .4, .6, .8, 20., 100.))):
    for f in fs:
        if way == 'edge': a, cc = 2 ** (1 / 3) / np.sqrt(f), 2 ** (1 / 3) * f; L = np.array([[a, 0, 0], [0, a, 0], [a / 2, a / 2, cc / 2]])
        else: X, L = hd.abc(f)
        L = L @ (np.eye(3) + 1e-5 * min(1, f / .01) * wr.HAIR); L = L / abs(np.linalg.det(L)) ** (1 / 3)
        for i in range(60):                                                      # shorter sides for the same lattice, so that a small range of images holds all neighbors
            old = L.copy()
            for a_ in range(3):
                for b_ in range(3):
                    if a_ != b_: L[a_] -= round((L[a_] @ L[b_]) / (L[b_] @ L[b_])) * L[b_]
            if np.allclose(old, L): break
        F = hd.Foam(np.zeros((1, 3)), np.zeros(1), L, rng=4 if f in (1000., 3000., .002, .0007) else 3); assert abs(F.V[0] - 1) < 1e-6, (f, F.V)
        phi = F.lightw(hd.grid(6, L), tol=1e-9); say(out, '%-11s %9.3f %9.3f %9.3f %9.3f |' % (way, f, F.A.sum(), F.le.sum(), phi), '  '.join('%+9.2f (%.2f)' % best(LAW[k], F, phi)[1::-1] for k in ('room3', 'room10', 'spring5', 'spring6', 'spring7', 'spring10', 'spring20')))
c = [tether_numbers(k, NW)[0] for k in (0., 10.)]; edge = -c[0] * 10 / (c[1] - c[0]); t = Tether(edge, NW)
say(out, 'a wall squeezed to nothing costs c0 = %.3f %+.3f k beats for each unit of area: nought at k = %.2f, where one six-sided wall 10 per cent off its length costs %.0f J and the favorite length is %.3f' % (c[0], (c[1] - c[0]) / 10, edge, .5155 * t.c[2] * .10911 ** 2 * BEAT, -t.c[1] / 2 / t.c[2]))
keep(out, 'wl_far.txt')
