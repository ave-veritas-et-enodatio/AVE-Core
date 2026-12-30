# How many kinds keep the two vacua level, by a voxel's weight m (beats) with the right law. Same rough state as fast_law.py.
import numpy as np
from scipy.optimize import brentq
from fast_law import solve,ring,slow
def level(f,p):
    xs=[.4,.7,1,1.5,2,3,4,6,9,13,18,24,32]; ys=[solve(n,.85,f,pairs=p,it=45) for n in xs]
    for a,c,ya,yb in reversed(list(zip(xs[:-1],xs[1:],ys[:-1],ys[1:]))):
        if ya<0<=yb: return brentq(lambda n: solve(n,.85,f,pairs=p,it=45),a,c,xtol=.02)
    return float('nan') if ys[-1]<0 else 0.
print("   m   kinds needed (triplet pairs, singlet pairs)")
for m in (0,1,2,4.2,8,12.4,20,40,80): print(f"{m:6.1f} {level(ring(m),'triplet'):8.2f} {level(ring(m),'singlet'):8.2f}",flush=True)
print("slow law, inertia"); 
for I in (1.045,2,5,10,20): print(f"{I:6.2f} {level(slow(I),'triplet'):8.2f} {level(slow(I),'singlet'):8.2f}",flush=True)
