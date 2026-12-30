"""Straight rows, a lean without corners: v = 1.5 tanh(4.024 r/R)/(1+(r/R)^4/2), one at r = R and at 0.2 R."""
import sys, numpy as np, time
from rows2d import *
import full as F
def lean_s(r,R,vmax=1.5,core=0,t0=0,t1=0):
    x=np.asarray(r,float)/R; return 1.5*np.tanh(4.0236*x)/(1+0.5*x**4)
F.lean=lean_s
R=float(sys.argv[1]); seed=int(sys.argv[2]); k=int(sys.argv[3]); rng=np.random.default_rng(seed); t=time.time()
V,Lp,g,r=F.full(R,L=3.5,sq=rng.uniform(1.1,1.3),turn=rng.uniform(.1,.7),mid=tuple(rng.uniform(-.5,.5,2))); out=[]
for x in (0,0.7):
    for z in near(V,Lp,g,(0.05+1j*x)/R,k=k,tol=1e-7):
        if all(abs(z-y)>1e-7/R for y in out): out.append(z)
gr=sorted([z for z in out if z.real*R>1e-4],key=lambda z:-z.real)
print('%g 1.5 %d fastest %.4f at %.2f growing %d found %d %.0fs'%(R,seed,gr[0].real*R,abs(gr[0].imag)*R,len(gr),len(out),time.time()-t),flush=True)
