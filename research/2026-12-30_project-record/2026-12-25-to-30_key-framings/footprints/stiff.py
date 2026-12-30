# lead and kinds needed with the stiffest rim as well, and both sorts of shares. Same rough state as fast_law.py.
import numpy as np, sys
from scipy.optimize import brentq
from fast_law import solve,ring,b
def stiff(m):
    def f(j2):
        l=2*np.sqrt(np.maximum(j2,0)); return b*np.where(l<=m, l*l/(2*m), l-m/2)
    return f
def level(f,p):
    xs=[9,13,18,24,32]; ys=[solve(n,.85,f,pairs=p,it=45) for n in xs]
    for a,c,ya,yb in reversed(list(zip(xs[:-1],xs[1:],ys[:-1],ys[1:]))):
        if ya<0<=yb: return brentq(lambda n: solve(n,.85,f,pairs=p,it=45),a,c,xtol=.02)
    return float('nan')
print("m   rim       lead(halves cancel) lead(half-turned)   kinds(cancel) kinds(half-turned)")
for m in (0,1,2,3):
    for name,f in (("easiest",ring(m)),)+((("stiffest",stiff(m)),) if m else ()):
        print(m,name.ljust(9),*(f"{solve(24,.85,f,pairs=p):8.2f}" for p in ("triplet","singlet")),*(f"{level(f,p):8.2f}" for p in ("triplet","singlet")),flush=True)
