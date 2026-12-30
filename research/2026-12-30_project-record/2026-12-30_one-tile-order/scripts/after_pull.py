"""how the pull (pace squared = 1 + p x weight x spacing) falls with the number of points. It's the stretch of time that counts and not the room: see after_hands_and_pull.py, part 2"""
import sys, numpy as np; sys.dont_write_bytecode=True; sys.path.insert(0,'/mnt/project-files/one-tile-order/scripts')
from after_electron_in_time import *
def pull(P,E,V,m=0.02,k=0.02):
    n,d=P.shape; s=n**(-1/d); e0=beat(swings(law(P,E,np.zeros(d-1),m,V)))[:2].mean(); return [((beat(swings(law(P,E,k*np.eye(d-1)[a],m,V)))[:2].mean()**2-e0**2)/k**2-1)/m/s for a in range(d-1)]
import time
for d,halves in ((2,(8,16,32,64)),(3,(12,24,48)),(4,(8,16))):
    for half in halves:
        t=time.time(); out=[]
        for sd in range(1,(9 if d==2 else 5 if d==3 else 4)):
            r=np.random.default_rng(sd); A=r.uniform(0,1,(half,d)); A[:,-1]*=.5; B=A.copy(); B[:,-1]=1-B[:,-1]; P=np.vstack([A,B]); E,L,miss=net(P) if d<4 or half<=16 else (None,None,None); V=rooms(P,E); out.append(pull(P,E,V))
            if time.time()-t>40: break
        o=np.array(out); print('%d+1, %3d points (%.1f spacings each way), %d draws: pull %+.3f, spread %.3f, largest %.3f  [%.0f s]'%(d-1,2*half,(2*half)**(1/d),len(o),o.mean(),o.std(),np.abs(o).max(),time.time()-t),flush=True)
