"""Shells in space (waves keep their turning number there), straight-in waves, in the same small frame as cubelop.py and cubefast.py."""
import numpy as np
from rows2d import *
for R in (8,10,12,14,17,20,24,28,34,42,50,60,70,100,200,400):
    g=[]
    for vm in (1.45,1.5,1.55):
        V,L,ga,r,Vt=ring(R,0,L=1.7,vmax=vm,t0=1.05,t1=1.4,dim=3); out=[]
        for x in (0,0.3,0.6,1.0,1.6):
            for z in near(V,L,ga,(0.05+1j*x)/R,k=min(12,len(ga)-2),Vt=Vt,tol=1e-8):
                if all(abs(z-y)>1e-7/R for y in out): out.append(z)
        g.append(max(z.real for z in out)*R)
    print('shells R=%g: %s, middle %.3f'%(R,' '.join('%.3f'%x for x in g),np.exp(np.log(g).mean())),flush=True)
