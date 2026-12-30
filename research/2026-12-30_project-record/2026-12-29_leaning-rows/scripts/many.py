import sys, numpy as np, time
from rows2d import *
from full import full
R=float(sys.argv[1]); vmax=float(sys.argv[2]); seed=int(sys.argv[3]); xs=[float(x) for x in sys.argv[4].split(',')]; k=int(sys.argv[5])
rng=np.random.default_rng(seed); sq=rng.uniform(1.1,1.3); turn=rng.uniform(0.1,0.7); mid=tuple(rng.uniform(-.5,.5,2))
t=time.time(); V,Lp,g,r=full(R,vmax=vmax,sq=sq,turn=turn,mid=mid); out=[]
for x in xs:
    for z in near(V,Lp,g,(0.05+1j*x)/R,k=k,tol=1e-7):
        if all(abs(z-y)>1e-7/R for y in out): out.append(z)
gr=sorted([z for z in out if z.real*R>1e-4],key=lambda z:-z.real)
# levels within the farthest reach of the search, as a count of how dense they lie
dist=max(abs(z*R-(0.05+1j*xs[0])) for z in out) if len(xs)==1 else np.nan
print('%g %g %d fastest %.4f at %.2f growing %d found %d reach %.3f %.0fs'%(R,vmax,seed,gr[0].real*R,abs(gr[0].imag)*R,len(gr),len(out),dist,time.time()-t),flush=True)
