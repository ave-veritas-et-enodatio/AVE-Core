"""Extra read-outs for the wave count: are the two waves equal over the whole cell of wave
vectors; the squared frequency as a sum of cosines; the next-order coefficient."""
import json
import numpy as np
from cp_bloch import Cell, PRIM, PINV
C = Cell(); B = 2 * np.pi * PINV.T
out = {}
rng = np.random.default_rng(7)
N = 16
ks = [((np.array([i, j, l]) + 0.5) / N) @ B for i in range(N) for j in range(N) for l in range(N)]
ks += [rng.uniform(0, 1, 3) @ B for _ in range(1000)]
worst = 0.0
for k in ks:
    s = np.sort(np.linalg.svd(C.d1(k), compute_uv=False))[-2:]
    worst = max(worst, (s[1] - s[0]) / s.mean())
out["max_relative_difference_of_the_two_waves_over_5096_wave_vectors"] = float(worst)
# squared frequency = half the trace of (contacts->rings)^dagger (contacts->rings): a sum of cosines
coef = {}
for steps in C.rings:
    for (e1, s1, R1) in steps:
        for (e2, s2, R2) in steps:
            if e1 != e2: continue
            T = tuple(x - y for x, y in zip(R1, R2))
            coef[T] = coef.get(T, 0.0) + 0.5 * s1 * s2
# group by Cartesian translation
cart = {}
for T, c in coef.items():
    v = tuple(np.round(np.array(T) @ PRIM / (np.sqrt(2.0)), 6))   # in units of d*sqrt(2) = half the cube side
    cart[v] = cart.get(v, 0.0) + c
shells = {}
for v, c in cart.items():
    key = (round(float(np.dot(v, v)), 6), round(c, 9))
    shells[key] = shells.get(key, 0) + 1
out["squared_frequency_cosine_series: (|T|^2 in units of (cube side/2)^2, coefficient) -> number of translations"] = {str(k): n for k, n in sorted(shells.items())}
def lam_series(k):
    return sum(c * np.cos(k @ (np.array(T) @ PRIM)) for T, c in coef.items())
k = np.array([0.31, -0.7, 1.3])
s = np.sort(np.linalg.svd(C.d1(k), compute_uv=False))[-2:]
out["series_check_at_one_wave_vector"] = [float(lam_series(k)), float(s[0] ** 2), float(s[1] ** 2)]
# next-order coefficient against 3/16 - (1/24) sum n^4
chk = []
for v in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [2, 1, 0], [3, 2, 1], [0.3, -0.5, 0.8]):
    n = np.array(v, float); n /= np.linalg.norm(n)
    kd = 0.01
    s = np.sort(np.linalg.svd(C.d1(kd * n), compute_uv=False))[-1]
    beta = -(s / (np.sqrt(32.0) * kd) - 1) / kd ** 2
    chk.append([v, float(beta), float(3 / 16 - (n ** 4).sum() / 24)])
out["next_order: direction, measured beta at kd=0.01, 3/16 - (1/24) sum n_i^4"] = chk
print(json.dumps(out, indent=1))
