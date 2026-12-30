"""Straight rows in two directions, lopsided lean, larger holes on a tighter frame. One look near beat 0.3 c/R, 60 levels."""
import sys, numpy as np, time
from rows2d import *
import full as F
kind=sys.argv[1]; R=float(sys.argv[2]); seed=int(sys.argv[3]); vmax=float(sys.argv[4]); k=int(sys.argv[5])
if kind=='smooth': F.lean=lambda r,R,vm=1.5,core=0,t0=0,t1=0: vm*np.tanh((np.asarray(r,float)/R/0.2)*np.arctanh(1/vm))/(1+(vm-1)*(np.asarray(r,float)/R)**4)
rng=np.random.default_rng(seed); t=time.time()
V,Lp,g,r=F.full(R,L=2.3,vmax=vmax,sq=rng.uniform(1.1,1.3),turn=rng.uniform(.1,.7),mid=tuple(rng.uniform(-.5,.5,2)),t0=1.25,t1=1.8); s0=(0.05+0.3j)
lam=near(V,Lp,g,s0/R,k=k,tol=1e-6); gr=sorted([z for z in lam if z.real*R>1e-4],key=lambda z:-z.real); d=np.sort(abs(lam*R-s0))
print('%g %g %d fastest %.4f at %.2f growing %d found %d reach %.3f sum %.3f n=%d %.0fs %s'%(R,vmax,seed,gr[0].real*R,abs(gr[0].imag)*R,len(gr),len(lam),d[-1],sum(z.real for z in gr)*R,len(g),time.time()-t,kind),flush=True)
