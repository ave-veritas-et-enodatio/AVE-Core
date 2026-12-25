"""Added after the lines were fixed: what holds one voxel in minus, if the electron's filled waves hold the rails up?
Sponge K1, a box of 2 x 2 x 2 repeats, 16 voxels. One minus voxel is taken from minus through nought to plus while its neighbors stay.
The bias is a sum over voxels of their signs times a soft share of space (1 inside, 1/2 on a window).
Energy: all lower levels filled, plus what it costs to hold a bias: half of `hold` times its square, `hold` such that M0 itself is at rest.
usage: flip.py <grid points per repeat> <depths,...>"""
import itertools, sys, time
import numpy as np
import scipy.linalg as sl
from walls import sponge, grid
sys.path.insert(0, '../sponge')
from sea import H

n, depths = int(sys.argv[1]), [float(q) for q in sys.argv[2].split(',')]
A, P, Q = sponge('K1'); box = 2; L = A * box; N = n * box; X = grid(L, N); h = abs(np.linalg.det(A)) ** (1 / 3) / n
cells = np.array(list(itertools.product(range(box), repeat=3))) @ A
sites = np.vstack([P[0] + cells, Q[0] + cells]); sign = np.r_[np.ones(len(cells)), -np.ones(len(cells))]
shift = np.array(list(itertools.product(range(-2, 3), repeat=3))) @ L
d2 = np.stack([np.min([((X - q - t) ** 2).sum(-1) for t in shift], axis=0) for q in sites])          # to the nearest image
beta = 2 / (1.5 * h); share = np.exp(-beta * (d2 - d2.min(0))); share /= share.sum(0)
k = np.array([.25, .25, .25]) @ (2 * np.pi * np.linalg.inv(L).T)


def filled(M): return -np.abs(sl.eigvalsh(H(L, M, k)[0], overwrite_a=True, check_finite=False)).sum() / 2


pattern = lambda lam: np.tensordot(np.where(np.arange(16) == 8, -lam, sign), share, 1)                # voxel 8 is a minus voxel; lam = 1: as it was
s0 = pattern(1.0); one = np.ones_like(s0)
print(f"sponge K1, 16 voxels, {N}^3 points, cut-off about {np.pi / h:.0f} beats, mean square of the pattern {(s0 ** 2).mean():.3f}", flush=True)
for m in depths:
    t = time.time(); r = 0.03; e0 = filled(m * s0)
    hold = -(filled(m * (1 + r) * s0) - filled(m * (1 - r) * s0)) / (2 * r * m) / (m * (s0 ** 2).sum())
    row = []
    for lam in (0.6, 0.2, -0.2, -0.6, -1.0):
        s = pattern(lam); row.append((lam, filled(m * s) - e0, hold / 2 * m * m * ((s ** 2).sum() - (s0 ** 2).sum())))
    print(f"  {m:4g} depths: the voxel's own minus from +1 to -1: " + "; ".join(f"{lam:+.1f}: waves {a:+.2f}, holding {b:+.2f}, sum {a + b:+.3f}" for lam, a, b in row) + f" beats   [{time.time() - t:.0f} s]", flush=True)
