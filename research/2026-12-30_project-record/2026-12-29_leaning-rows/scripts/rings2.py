import sys,numpy as np
from rows2d import *
for R in (14,20,28,40,56,80,113,160,226,320,640,1280):
    best=[]
    for m in (0,1,2):
        V,L,g,r,Vt=ring(R,m,L=2.3,vmax=1.5,t0=1.25,t1=1.8,dim=2); out=[]
        for x in (0,0.3,0.8,1.6):
            for z in near(V,L,g,(0.05+1j*x)/R,k=min(16,len(g)-2),Vt=Vt,tol=1e-8):
                if all(abs(z-y)>1e-7/R for y in out): out.append(z)
        gr=sorted([z for z in out if z.real*R>1e-4],key=lambda z:-z.real); best.append((gr[0].real*R,abs(gr[0].imag)*R) if gr else (0,0))
    print('%g 1.5 0 fastest %.4f at %.2f | m=1: %.4f at %.2f | m=2: %.4f at %.2f'%(R,*best[0],*best[1],*best[2]),flush=True)
