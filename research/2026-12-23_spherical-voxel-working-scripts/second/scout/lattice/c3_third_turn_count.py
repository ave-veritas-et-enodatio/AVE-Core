import itertools
import numpy as np
from c_third_turn import H, gaps, refine
rng = np.random.default_rng(7)
pts = set()
for t in range(150):
    g, k = refine(rng.uniform(0, 2 * np.pi, 3), 0)
    if g < 1e-8:
        kk = np.array([np.mod(k[0], 2 * np.pi / 3), np.mod(k[1], 2 * np.pi / 3), np.mod(k[2], 2 * np.pi)])
        kk = np.where(np.abs(kk - np.array([2 * np.pi / 3, 2 * np.pi / 3, 2 * np.pi])) < 1e-6, 0, kk)
        pts.add(tuple(np.round(kk, 4)))
pts = sorted(pts)
print("distinct meeting points in the zone of the 9-sphere cell at one-third filling:", len(pts))
for p in pts:
    k = np.array(p)
    # turning number: Berry flux of the lower of the two meeting levels (level index 2) through a small cube
    def state(kv):
        w, v = np.linalg.eigh(H(kv)); return v[:, 2]
    r = 0.02; N = 8
    flux = 0.0
    for axis in range(3):
        for side in (-1, 1):
            o = [a for a in range(3) if a != axis]
            grid = np.linspace(-r, r, N + 1)
            for i in range(N):
                for j in range(N):
                    c = []
                    for (di, dj) in ((0, 0), (1, 0), (1, 1), (0, 1)):
                        dk = np.zeros(3); dk[axis] = side * r; dk[o[0]] = grid[i + di]; dk[o[1]] = grid[j + dj]
                        c.append(state(k + dk))
                    ph = np.angle(np.vdot(c[0], c[1]) * np.vdot(c[1], c[2]) * np.vdot(c[2], c[3]) * np.vdot(c[3], c[0]))
                    # orientation: outward normal
                    sgn = side * (1 if axis != 1 else -1)
                    flux += sgn * ph
    print("  k =", p, " k.(1,1,1) =", round(float(np.mod(k.sum(), 2 * np.pi)), 4), " turning number:", round(flux / (2 * np.pi), 3))
