"""asked for by the thread on new voxels (section 9UB): how the pace of the sponge's electron answers
(1) to an imbalance of plus and minus, (2) to short waves: E^2 = m^2 + v^2 k^2 (1 - b (k s)^2), along three directions.
usage: pace.py <sponge> <strengths> [grid]"""
import sys
import numpy as np
from waves import sponge, grid, depth_in, Wave
name = sys.argv[1]; A, P, Q = sponge(name); N = int(sys.argv[3]) if len(sys.argv) > 3 else {'D':21,'K1':17,'K2':21,'G':25}[name]
x = depth_in(A, P, Q, grid(A, N)); h = abs(np.linalg.det(A))**(1/3)/N; f = lambda y: np.clip(2*y/(1.5*h), -1, 1)
dirs = {'100':(1,0,0), '110':(1,1,0), '111':(1,1,1)}
for m in [float(q) for q in sys.argv[2].split(',')]:
    lev = lambda s, k, st=None: Wave(A, m*s, k=k).lowest(4, tol=1e-8, it=120, start=st)
    e0, V0, _ = lev(f(x), (0,0,0)); out = []; v0 = {}
    for d, u in dirs.items():
        u = np.array(u)/np.linalg.norm(u); a, b = (lev(f(x), q*u, V0.copy())[0][0]/q for q in (.25, .5))
        bb = (a*a - b*b)/(.5**2 - .25**2); v2 = a*a + bb*.25**2; out.append((np.sqrt(v2), bb/v2)); v0[d] = a
    text = f"sponge {name}, M0 s = {m:g}, grid {N}: long-wave speed {np.round([o[0] for o in out],4)} v, slower for short waves with b = {np.round([o[1] for o in out],3)} along 100, 110, 111"
    u = np.array((1,0,0)); q = .25; r = []
    for sh in (.02, .04):
        s = f(x + sh); w, W0, _ = lev(s, (0,0,0), V0.copy()); e = lev(s, q*u, V0.copy())[0]; r.append((s.mean(), w.mean(), ((e**2).mean() - w.mean()**2)/q**2/v0['100']**2 - 1, (e[-1]**2 - e[0]**2)/q**2/v0['100']**2))
    print(text + "; pace squared changes with an imbalance of " + " and ".join(f"{a:.4f} by {c:+.6f}" for a, b, c, d in r) + f", {r[1][2]/r[0][2]:.1f} times for {r[1][0]/r[0][0]:.2f} times the imbalance; the two spins part by " + " and ".join(f"{d:.6f}" for a, b, c, d in r) + " at a quarter radian a voxel", flush=True)
