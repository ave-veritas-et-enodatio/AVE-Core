"""Shells in space, one part wide: how fast does each turning number l grow (l=0 is straight in)? Same lean as the cubes."""
import numpy as np, sys
from rows2d import *
def fastest(R,l,vm=1.5,dim=3,L=2.2,t0=1.2,t1=1.7):
    V,Lp,ga,r,Vt=ring(R,l,L=L,vmax=vm,t0=t0,t1=t1,dim=dim); out=[]
    for x in (0,0.3,0.6,1.0,1.6,2.4,3.2):
        for z in near(V,Lp,ga,(0.05+1j*x)/R,k=min(16,len(ga)-2),Vt=Vt,tol=1e-8):
            if all(abs(z-y)>1e-7/R for y in out): out.append(z)
    z=max(out,key=lambda z:z.real); return z.real*R,abs(z.imag)*R
if __name__=='__main__':
    for R in (12,24,48,100,200):
        print('shells R=%g: '%R+' '.join('l=%d %.3f@%.2f'%((l,)+fastest(R,l)) for l in range(0,6)),flush=True)
    for R in (12,24,48,100,200):
        print('rings  R=%g: '%R+' '.join('m=%d %.3f@%.2f'%((l,)+fastest(R,l,dim=2)) for l in range(0,6)),flush=True)
