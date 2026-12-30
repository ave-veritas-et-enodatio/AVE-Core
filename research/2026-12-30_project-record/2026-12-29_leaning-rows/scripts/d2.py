import numpy as np
rng=np.random.default_rng(5)
def D(v,dim,w0=0.02,n=3_000_000,m=12):
    t=0
    for i in range(m):
        k=rng.uniform(-np.pi,np.pi,(dim,n)); w=2*np.sqrt((np.sin(k/2)**2).sum(0))-v*np.sin(k[0]); t+=((w>0)&(w<w0)).sum()
    return t/(n*m)/w0
for v in (1.1,1.2,1.3,1.4,1.5,3.0): print(v,'levels per part and unit beat, one sign: plane %.4f, space %.4f'%(D(v,2),D(v,3)))
