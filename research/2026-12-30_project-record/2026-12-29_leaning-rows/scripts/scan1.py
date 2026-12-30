import sys, numpy as np, time
from rows2d import *
kind,R,m=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]); vmax=float(sys.argv[4]) if len(sys.argv)>4 else 1.5
t=time.time()
if kind=='sq': V,L,g,r=quad(R,m,L=6,vmax=vmax); Vt=None
else: V,L,g,r,Vt=ring(R,m,L=6,vmax=vmax)
got=[]
g0=0.05/R
for x in np.concatenate([np.arange(0,4.01,0.5)]):
    lam=near(V,L,g,(g0+1j*x/R),k=24,Vt=Vt,tol=1e-8); got+=list(lam)
got=np.array(got); up=got[got.real*R>1e-4]
# unique
u=[]
for z in sorted(up,key=lambda z:-z.real):
    if all(abs(z-y)>1e-7 for y in u): u.append(z)
u=np.array(u) if u else np.array([0j])
print('%s R=%g m=%d vmax=%g n=%d growing(>1e-4 c/R, |w|<4c/R): %d, fastest x R/c = %.4f at w R/c = %.3f, sum=%.3f | first: %s | %.0fs'%(kind,R,m,vmax,len(g),len(u),u[0].real*R,abs(u[0].imag)*R,(u.real*R).sum(),' '.join('%.4f@%.2f'%(z.real*R,abs(z.imag)*R) for z in u[:6]),time.time()-t),flush=True)
