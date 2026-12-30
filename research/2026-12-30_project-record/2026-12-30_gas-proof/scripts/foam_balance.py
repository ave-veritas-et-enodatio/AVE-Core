"""Does an uneven foam fade light? Two parts, nothing steps in time.
1. A steady field on a standing net. With each wall's capacitor and each seam's coil set by shape, what flows into every voxel flows out again, and
   the pushes round every wall add to nought. Checked on Kelvin's cells and on cells at random places. Then each value is turned at random by 1 percent.
2. The plain law of haze (Rayleigh, Einstein, Smoluchowski): uneven grains of width a, off by a share s at random, thin out a ray by
   (2 pi/wave)^4 a^3 s^2/(6 pi) for each meter. How far a ray gets, and how even voxels of 1e-31 m have to be.
Run: SWEEP=<private copy of the sweep's folder> python foam_balance.py"""
import os, sys
from math import pi, sqrt
import numpy as np
sys.dont_write_bytecode = True; sys.path.insert(0, os.environ.get('SWEEP', '/mnt/project-files/calibrate-or-calculate'))
from engine import nets
def left_over(net, C, L):
    """largest leftover, against the size of one term: (electric, at the parts), (magnetic, round the walls)"""
    F = C[:, None] * net.vec                                     # flow through each wall for a steady field of 1 along x, y, z
    S = np.zeros((net.n, 3)); np.add.at(S, net.tail, F); np.add.at(S, net.head, -F)
    ele = np.abs(S).max() / np.abs(F).max()
    # a steady magnetic field: flux through each triangle of links is area x field, the current of its coil is flux / L, and round each wall those currents add up
    W = np.zeros((len(net.C), 3)); top = 0
    for lp, ind in zip(net.loops, L):
        # the triangle's area as a vector, from its three links
        v = [sg * net.vec[l] for l, sg, *_ in lp]; a = 0.5 * np.cross(v[0], v[1]); h = a / ind; top = max(top, np.abs(h).max())
        for l, sg, *_ in lp: W[l] += sg * h
    return ele, np.abs(W).max() / top
rng = np.random.default_rng(3)
for n in (nets.kelvin(), nets.foam(48, 3, even=3), nets.foam(48, 5)):
    e, m = left_over(n, n.C, n.L); r = lambda x: x * (1 + 0.01 * rng.standard_normal(len(x))); e1, m1 = left_over(n, r(n.C), r(n.L))
    print('%-14s %3d cells, wall areas %.2f to %.2f: leftover %.0e and %.0e. Values turned by 1 percent at random: %.0e and %.0e' % (n.name, n.n, n.area.min(), n.area.max(), e, m, e1, m1))
hc = 1.98644586e-25; eV = 1.602176634e-19; ly = 9.4607e15; a = 1e-31
for name, lam, far in (('green light', 5.0e-7, 1.3e26), ('12.2 TeV ray', hc / (12.2e12 * eV), 1.8e25)):
    k = 2 * pi / lam; per = k**4 * a**3 / (6 * pi)                # for each meter, at s = 1
    print('%-13s voxels of 1e-31 m off by 100 percent at random: thins out within %.1e light years. To come %.1e m they have to be alike to %.0e' % (name, 1 / per / ly, far, 1 / sqrt(per * far)))
k = 2 * pi / (hc / (12.2e12 * eV)); print('shape only, one order in (voxel over wave) further down on each side: about %.0e m for the 12.2 TeV ray, ROUGH' % (1 / (k**6 * a**5 / (6 * pi))))
