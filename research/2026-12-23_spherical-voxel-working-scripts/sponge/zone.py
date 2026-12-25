"""Q1627 (rest of the zone) and Q1628: lowest level over the whole zone, and the speed at a twentieth of the zone in three directions.
usage: zone.py <sponge> <strength> [grid]"""
import sys, itertools, time
import numpy as np
from waves import sponge, grid, signs, Wave

name = sys.argv[1]; m = float(sys.argv[2]); A, P, Q = sponge(name)
N = int(sys.argv[3]) if len(sys.argv) > 3 else {'D':15,'K1':13,'K2':17,'G':19}[name]
s = signs(A, P, Q, grid(A, N)); B = 2*np.pi*np.linalg.inv(A).T
ops = [np.array(o)*np.array(sg) for o in (np.eye(3)[list(p)] for p in itertools.permutations(range(3))) for sg in itertools.product((1,-1), repeat=3)]

def home(k):
    """the same wave number brought back next to zero"""
    n = np.array(list(itertools.product((-1,0,1), repeat=3))) @ B; c = k - n; return c[np.argmin((c**2).sum(1))]

n = 6; ks = {}
for t in itertools.product(range(n), repeat=3):
    k = home(np.array(t)/n @ B); key = min(tuple((home(o @ k)).round(6)) for o in ops); ks.setdefault(key, k)
edge = max(np.linalg.norm(k) for k in ks.values())
t0 = time.time(); U = None; rows = []
for key in sorted(ks, key=lambda q: np.dot(q, q)):
    k = ks[key]
    if np.dot(k, k) < 1e-9: continue
    W = Wave(A, m*s, k=k); e, V, r = W.lowest(2, tol=1e-5, strict=2, it=60, extra=6, seed=1)
    rows.append((np.linalg.norm(k), e[0], r.max()))
rows = np.array(rows); far = rows[:,0] > edge/4
i = np.argmin(np.where(far, rows[:,1], 9e9))
print(f"sponge {name}, M0 s = {m:g}, grid {N}: {len(rows)} wave numbers that stand for the whole zone (farthest {edge:.2f}/s): lowest level from a quarter of the way on {rows[i,1]:.3f} at |k| = {rows[i,0]:.2f}; as a straight line from rest it would be {rows[i,1]/rows[i,0]:.3f} per unit; remainders under {rows[:,2].max():.0e}   [{time.time()-t0:.0f} s]")
q = edge/20; sp = []
for d in ((1,0,0),(1,1,0),(1,1,1)):
    k = q*np.array(d)/np.linalg.norm(d); W = Wave(A, m*s, k=k); e, V, r = W.lowest(4, tol=1e-6, strict=4, it=80); sp.append(e[0]/q)
print(f"    speed at a twentieth of the way along 100, 110, 111: {np.round(sp,4)} v, apart by {100*(max(sp)/min(sp)-1):.2f} per cent", flush=True)
