"""Many starts on Kelvin's foam, r = .85, E = 14 r: random signs, climbed. usage: climb.py L M N mesh starts seed [r]"""
import sys, time
from sea import *
L, M, N, m, starts, seed = map(int, sys.argv[1:7]); r = float(sys.argv[7]) if len(sys.argv) > 7 else .85; E = 14 * r
net = kelvin(L, M, N); ph = mesh(m); one = np.ones(len(net.t)); e0 = net.level(one, r, E, ph); rng = np.random.default_rng(seed); t0 = time.time(); best = []
print("box %d x %d x %d, %d voxels, mesh %d, r %.3f: all plus %.5f" % (L, M, N, net.n, m, r, e0), flush=True)
for k in range(starts):
    f = rng.choice([.5, .3, .15, .7]); s = np.where(rng.random(len(one)) < f, -1., 1.)
    if k < 6: print("   random signs (%.2f minus) before the climb: %+.4f over all plus, %.2f of the seams wrong" % (f, net.level(s, r, E, ph) - e0, net.wrong(s).mean()))
    s, e = net.climb(s, r, E, ph); best.append((e - e0, net.wrong(s).mean(), k)); 
    if e == min(b[0] for b in best) + e0: top = s.copy(); np.save("best_%d%d%d_m%d_r%.2f_s%d.npy" % (L, M, N, m, r, seed), top)
best.sort(); print("%d starts, %.0f s; lowest over all plus (level a voxel, share of seams wrong):" % (starts, time.time() - t0), [(round(a, 5), round(b, 3)) for a, b, _ in best[:12]])
