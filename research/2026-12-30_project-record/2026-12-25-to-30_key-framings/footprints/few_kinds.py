# How many kinds of particle do footprints need, if a voxel is harder to turn than the least that light allows?
# Mine: the plain trial state plus one voxel with its 14 walls in full (limit_turning.py). Walls alike, Kelvin's foam, steps 0.85 of the pairs.
# What the half units at the ends add is left out (it favors the footprints), so the numbers here are on the high side.
import numpy as np
from scipy.optimize import brentq
from limit_turning import solve
def lead(N,I,r=.85): return solve(N,r,I)[4]
print("inertia   kinds needed (level)   lead with 24   lit walls at level   price at level")
for I in (1.045,1.5,2.,3.,5.,8.,12.,20.,40.):
    f=lambda n: lead(n,I)
    lo,hi=.3,60.
    xs=np.array([.3,.5,1,1.5,2,3,4,6,8,12,16,20,24,30,40]); ys=np.array([f(x) for x in xs])
    n0=None
    for a,b,ya,yb in zip(xs[:-1],xs[1:],ys[:-1],ys[1:]):
        if ya<0<=yb: n0=brentq(f,a,b,xtol=1e-3)
    s=solve(n0,.85,I) if n0 else None
    print(f"{I:7.3f} {n0 if n0 else float('nan'):12.2f} {lead(24,I):18.2f} {s[1] if s else float('nan'):16.3f} {s[0] if s else float('nan'):16.2f}   ", " ".join(f"{x:g}:{y:+.2f}" for x,y in zip(xs,ys) if x<=6))

# How it compares: steps as strong as pairs, where the independent check has some 18 kinds at 1 and 4.5 at 5 (its F3 and F12)
print("steps over pairs, inertia, kinds needed")
for r in (1.,.85):
    for I in (1.,5.,10.):
        xs=(.5,1,2,3,4,6,8,12,16,20,24,30); ys=[lead(x,I,r) for x in xs]
        for a,b,ya,yb in zip(xs[:-1],xs[1:],ys[:-1],ys[1:]):
            if ya<0<=yb: print(r,I,round(brentq(lambda n: lead(n,I,r),a,b,xtol=1e-2),2)); break
# By head: how hard light's own noise makes a voxel to turn, if it turns along. Kelvin's cell, 22.1 beats with light alone,
# 10.9 with two kinds of particle beside it (section 9UE). A beat counts hbar c over the side of a cube of the same room.
V=.5; s=V**(1/3); d=(8*np.sqrt(3)/2+6)/14; R=(3*V/(4*np.pi))**(1/3)
for beats,name in ((22.1,"light alone"),(10.9,"light and two kinds")):
    M=beats*d/s; print(name,"inertia in hbar d/c:",round(.4*R*R/d/d*M,1),"spread through the voxel,",round(2/3*R*R/d/d*M,1),"on its walls")
