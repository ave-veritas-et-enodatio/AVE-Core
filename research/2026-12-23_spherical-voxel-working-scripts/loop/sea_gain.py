"""Q1644, Q1645, Q1653, Q1654: the filled waves' energy against a uniform offset and against moved walls, and the gain of a loop in which they hold the rails up.
All rates of one repeat, cut off by the grid. Beats a voxel.  usage: sea_gain.py <sponge> <grid>"""
import sys, time
import numpy as np
from walls import Sponge
sys.path.insert(0, '../sponge')
from sea import H

name, N = sys.argv[1], int(sys.argv[2]); S = Sponge(name, N, wall=2.5); t0 = time.time()
B = 2 * np.pi * np.linalg.inv(S.A).T; points = [np.array(k) @ B for k in ((.25, .25, .25), (.25, .25, -.25))]
if name == 'K1': points = points[:1]                                          # the two are alike there
s0 = S.sign(); ms = (s0 ** 2).mean()


def filled(M):
    """minus half the sum of the sizes of all rates, that is all lower levels filled, a voxel"""
    return float(np.mean([-np.abs(np.linalg.eigvalsh(H(S.A, M, k)[0])).sum() / 2 / S.voxels for k in points]))


print(f"sponge {name}, grid {N}^3, cut-off about {np.pi / S.h:.0f} beats", flush=True)
for m in [float(q) for q in sys.argv[3].split(',')]:
    e0 = filled(m * s0); d = 0.05 * m
    up, down = filled(m * s0 + d), filled(m * s0 - d)
    bend = (up + down - 2 * e0) / d ** 2                                      # second derivative in the offset
    r = 0.02; slope = (filled(m * (1 + r) * s0) - filled(m * (1 - r) * s0)) / (2 * r * m)
    hold = slope / (m * ms)                                                   # what holds the rails up: (1/M0) dE/dM0 over the mean square of the pattern
    one = filled(np.full_like(s0, m * np.sqrt(ms)))
    a = 0.03; sm = S.sign(a); sm = sm / np.sqrt((sm ** 2).mean()) * np.sqrt(ms); x = sm.mean()
    e_move = filled(m * sm); sn = S.sign(-a); sn = sn / np.sqrt((sn ** 2).mean()) * np.sqrt(ms); e_back = filled(m * sn)
    print(f"  {m:4g} depths across: offset of 5 %: {up - e0:+.4f} and {down - e0:+.4f} (even to {abs(up - down):.0e}); second derivative {bend:+.3f} a beat; slope in the strength {slope:+.2f}; "
          f"gain of the loop for a uniform offset if the filled waves hold the rails up: {bend / hold:.3f}", flush=True)
    print(f"        walls moved to an imbalance of {x:+.3f}: {e_move - e0:+.4f}, back {e_back - e0:+.4f}, that is {(e_move - e0) / x ** 2:+.2f} x^2; per x^2 as an offset x M0: {bend / 2 * m * m:+.2f}; one sign everywhere lies {one - e0:+.2f} from the sponge   [{time.time() - t0:.0f} s]", flush=True)
