import sys,numpy as np
from rows2d import *
for vmax in (1.5,):
  for R in (6,8,10,12,14,17,20,24,28,34,50,100,200,400,800):
    V,L,g,r,Vt=ring(R,0,L=2.2,vmax=vmax,t0=1.2,t1=1.7,dim=3); out=[]
    for x in (0,0.4,0.8,1.6):
        for z in near(V,L,g,(0.05+1j*x)/R,k=min(16,len(g)-2),Vt=Vt,tol=1e-8):
            if all(abs(z-y)>1e-7/R for y in out): out.append(z)
    gr=sorted([z for z in out if z.real*R>1e-4],key=lambda z:-z.real); print('%g %g 0 fastest %.4f at %.2f growing %d'%(R,vmax,gr[0].real*R,abs(gr[0].imag)*R,len(gr)),flush=True)
