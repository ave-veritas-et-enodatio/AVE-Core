import numpy as np
from rows2d import *
for R in (12,17,24,29,34,42,60,100):
    g=[]
    for vm in (1.45,1.5,1.55,1.6):
        V,L,ga,r,Vt=ring(R,0,L=2.2,vmax=vm,t0=1.2,t1=1.7,dim=3); out=[]
        for x in (0,0.3,0.6,1.0,1.6):
            for z in near(V,L,ga,(0.05+1j*x)/R,k=min(16,len(ga)-2),Vt=Vt,tol=1e-8):
                if all(abs(z-y)>1e-7/R for y in out): out.append(z)
        g.append(max(z.real for z in out)*R)
    print('shells R=%g: %s, middle %.3f'%(R,' '.join('%.3f'%x for x in g),np.exp(np.log(g).mean())),flush=True)
