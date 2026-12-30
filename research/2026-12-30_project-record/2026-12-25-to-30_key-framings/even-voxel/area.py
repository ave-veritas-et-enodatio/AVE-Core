import numpy as np, sys, time
from twist import *
h=3*np.sqrt(3)/2; mean=(8*h+6)/14; 
def run(L,seed,trials,area,limit):
    t=(h/mean,1/mean) if area else (1.,1.); r=.849 if area else .85; E=r*(8*t[0]+6*t[1]); n,W=net(L); T=mats(n,W,r,t); w=len(W); S=seams(L,W); t0=time.time()
    one=np.ones(w); print('by area' if area else 'walls alike','voxels',n,'all right, averaged over twists',round(tw_gain(one,n,W,r,t,L,E),4),flush=True)
    rng=np.random.default_rng(seed)
    for k in range(trials):
        s,g=descend(rng.choice([-1.,1.],w),T,n,E,t0,limit)
        print('  downhill',k,'twist average',round(tw_gain(s,n,W,r,t,L,E),4),'wrong seams',round((np.prod(s[S],axis=1)<0).mean(),3),f'{time.time()-t0:.0f}s',flush=True)
        if time.time()-t0>limit-8: break
run(3,5,6,True,30); run(4,7,4,False,40); run(4,8,3,True,40)
