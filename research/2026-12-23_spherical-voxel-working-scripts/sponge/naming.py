"""Q1639: a port that turns the wave's own sign by 180 degrees.  Levels of a wave that steps from voxel to voxel, every port as it is
against every port turned over: the same list where all rings are even (the sign can be named away), another list in foam."""
import itertools
import numpy as np
def levels(points, steps, L):
    idx = {p:i for i,p in enumerate(points)}; h = np.zeros((len(points),)*2)
    for p in points:
        for d in steps(p): h[idx[p], idx[tuple((np.array(p)+d) % L)]] += 1
    return np.linalg.eigvalsh(h), h
L = 12                                                                       # quarter cube sides
A = [tuple(np.array(f)*2 + 4*np.array(t)) for t in itertools.product(range(3), repeat=3) for f in ((0,0,0),(0,1,1),(1,0,1),(1,1,0))]
B = [tuple((np.array(a) + 1) % L) for a in A]; T = [np.array(v) for v in ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))]
sa = set(A); w, h = levels(A + B, lambda p: T if p in sa else [-t for t in T], L)
q = np.r_[np.ones(len(A)), -np.ones(len(B))]
print(f"four-port net, {len(A+B)} voxels: turned over against as it is, levels apart by at most {np.abs(np.sort(-w) - w).max():.1e}; naming one half of the voxels the other way gives the same table: {np.array_equal(-h, q[:,None]*h*q)}")
P = 8; K = [t for t in itertools.product(range(P), repeat=3) if t[0]%2 == t[1]%2 == t[2]%2]
S = [np.array(v) for v in itertools.product((-1,1), repeat=3)] + [s*2*np.eye(3, dtype=int)[i] for i in range(3) for s in (1,-1)]
w, h = levels(K, lambda p: S, P)
print(f"Kelvin's foam, {len(K)} voxels, 14 ports each: levels from {w[0]:.2f} to {w[-1]:.2f} as it is, from {-w[-1]:.2f} to {-w[0]:.2f} turned over: not the same list")
