import itertools
import numpy as np
from c_third_turn import H, gaps, refine
rng = np.random.default_rng(2)
# from many random starts, minimise the direct gap at 1/3 filling; then look at how the gap opens around each zero
zeros = []
for t in range(60):
    k0 = rng.uniform(0, 2 * np.pi, 3)
    g, k = refine(k0, 0)
    if g < 1e-8:
        zeros.append(k)
print("zeros found from 60 random starts:", len(zeros))
# local rank of the touching: second-difference of gap along three orthogonal directions built from (1,1,1) and two across
n = np.array([1, 1, 1]) / np.sqrt(3); a = np.array([1, -1, 0]) / np.sqrt(2); b = np.array([1, 1, -2]) / np.sqrt(6)
for k in zeros[:6]:
    h = 1e-3
    out = []
    for v in (n, a, b):
        out.append((gaps(k + h * v)[0] + gaps(k - h * v)[0]) / (2 * h))
    e = np.linalg.eigvalsh(H(k))
    print("k =", np.round(np.mod(k, 2 * np.pi), 4), " gap/h along the body diagonal, and two directions across:", np.round(out, 5), " level:", round(e[2], 5))
# distinct zeros modulo symmetry: print k.n and the in-plane parts
print("components along the body diagonal of the zeros found (mod 2pi/sqrt3 ...):")
print(np.round(sorted([float(np.mod(k @ np.array([1, 1, 1]), 2 * np.pi)) for k in zeros]), 4))
