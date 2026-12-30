"""What is the lowest rule of all phases on a corner made of? Compare trades of two moves with the exclusion rule."""
import sys
import numpy as np
from free_rule import *
E, m3 = float(sys.argv[1]), float(sys.argv[2])
P = Firm(*ALL["corner"])
F = Free(P, E, m3 / (3 * E))
rng = np.random.default_rng(5)
r = min((minimize(F.f, rng.uniform(0, 2 * np.pi, F.count), jac=True, method="L-BFGS-B", options=dict(maxiter=800, ftol=1e-14, gtol=1e-9)) for _ in range(4)), key=lambda r: r.fun)
print("lowest", r.fun, "exclusion", F.level(F.exclusion)[0], "none", F.level(np.zeros(F.count))[0])
key = {}
for w, c, to, M in P.moves():
    i, j = P.walls[w]
    key.setdefault((w, c & (P.mask[i] | P.mask[j]) & ~(1 << w)), len(key))
phi = lambda w, c: r.x[key[w, c & (P.mask[P.walls[w][0]] | P.mask[P.walls[w][1]]) & ~(1 << w)]]
u = F.level(r.x)[1]
weight = np.array([np.sum(np.abs(u[P.start[c]:P.start[c + 1]]) ** 2) for c in P.conf])
rows = []
for a in range(P.nw):
    for b in range(a):
        share = set(P.walls[a]) & set(P.walls[b])
        for c in P.conf:
            if c >> a & 1 or c >> b & 1:
                continue
            W = phi(a, c) + phi(b, c | 1 << a) - phi(b, c) - phi(a, c | 1 << b)
            W = np.degrees(np.angle(np.exp(1j * W)))
            if share:
                v = share.pop(); share.add(v)
                third = sum(bin(c & P.mask[v]).count("1") for _ in (0,))
                cos = -(P.way[a] @ P.way[b]) * (1 if P.walls[a][0] != P.walls[b][0] and P.walls[a][1] != P.walls[b][1] else -1)
            else:
                third, cos = -1, 0
            rows.append((third, round(float(cos), 2), W, weight[c] + weight[c | 1 << a | 1 << b]))
rows = np.array(rows)
for third in (-1, 0, 1):
    for cos in sorted(set(rows[rows[:, 0] == third][:, 1])):
        s = rows[(rows[:, 0] == third) & (rows[:, 1] == cos)]
        print({-1: "two walls that share no voxel", 0: "two walls at a voxel, no other line there", 1: "two walls at a voxel that has a third line"}[third], "cos %.2f" % cos, "trade counts as an angle: weighted mean of its size %.1f degrees, from %.1f to %.1f; share within 30 degrees of a half turn %.2f" % (
            np.average(np.abs(s[:, 2]), weights=s[:, 3]), np.abs(s[:, 2]).min(), np.abs(s[:, 2]).max(), np.average(np.abs(s[:, 2]) > 150, weights=s[:, 3])))
