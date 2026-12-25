"""Q1630, Q1631, Q1632: what gives the electron of a sponge its weight.
thick  : walls of growing thickness                                   usage: weight.py thick <sponge> [grid]
share  : plus and minus with unequal shares of space, walls moved     usage: weight.py share <sponge> [grid]
level  : equal shares, unequal strengths                              usage: weight.py level <sponge> [grid]
layer  : a wall with two flips through all of space                   usage: weight.py layer <sponge> [grid]
"""
import sys, time
import numpy as np
from waves import sponge, grid, depth_in, Wave
from rest import halves

what, name = sys.argv[1:3]; A, P, Q = sponge(name)
N = int(sys.argv[3]) if len(sys.argv) > 3 else {'D':21,'K1':17,'K2':21,'G':25}[name]
X = grid(A, N); x = depth_in(A, P, Q, X); h = abs(np.linalg.det(A))**(1/3)/N; vox = abs(np.linalg.det(A))/(len(P)+len(Q))
step = lambda y, w: np.clip(2*y/w, -1, 1)
print(f"{what}, sponge {name}, grid {N}, step {h:.3f} s, room of a voxel {vox:.4f} s^3")

if what == 'thick':
    for m in (3., 12.):
        for w in (0, .1, .25, .5, 1.):
            t = time.time(); M = m*(step(x, w) if w else np.where(np.abs(x) < 1e-9, 0, np.sign(x)))
            W = Wave(A, M); e, V, r = W.lowest(6, it=120); z = W.signed(V[:4]); v = halves(W, V[:4])[0]
            print(f"  M0 s = {m:4.1f}, wall {w:4.2f} s thick: four at rest at most {np.abs(z).max()/m:.0e} M0, next level {e[4]:.3f}, speed {v:.4f} v   [{time.time()-t:.0f} s]", flush=True)

if what in ('share', 'level'):
    for m in (2., 6., 12.):
        out = []; W = Wave(A, m*step(x, 1.5*h)); e, V, r = W.lowest(4, it=120, tol=1e-7, strict=4)
        for d in ((.01, .03) if what == 'share' else (.02, .06)):
            if what == 'share': s = step(x + d*vox**(1/3)*.5, 1.5*h); M = m*s; im = s.mean()
            else: s = step(x, 1.5*h); M = m*(s + d); im = d
            W = Wave(A, M); e, U, r = W.lowest(4, it=120, tol=1e-7, strict=4, start=V.copy())
            sg = W.signed(U); out.append((im, e.mean(), np.ptp(e), e.mean()/im))
        print(f"  M0 s = {m:4.1f}: " + "; ".join(f"imbalance {a:.4f} gives weight {b:.5f} (four alike to {c:.0e}), mu = {g:.3f}" for a,b,c,g in out) + f"; not straight by {100*abs(out[1][3]/out[0][3]-1):.1f} per cent", flush=True)

if what == 'layer':
    m = float(sys.argv[4]) if len(sys.argv) > 4 else 6.
    U = None
    for w in np.array([float(q) for q in sys.argv[5].split(',')]) if len(sys.argv) > 5 else np.array([.1,.2,.3,.35,.4,.45,.5,.6]):
        t = time.time(); s = np.clip(2*(np.abs(x) - w/2)/(1.5*h), -1, 1)      # minus inside the layer |x| < w/2, plus outside
        W = Wave(A, m*s); e, V, r = W.lowest(8, it=120, tol=1e-6, strict=8, seed=2)
        g = W.signed(V)
        print(f"  M0 s = {m:g}, layer {w:.2f} s wide, fills {(1-s.mean())/2:.3f} of space: lowest levels {np.round(np.sort(np.abs(g)),4)}   [{W.iterations} rounds, {time.time()-t:.0f} s]", flush=True)
