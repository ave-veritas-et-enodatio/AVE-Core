# Net of corners on Kelvin's foam: light's cap on the steps, the sea with all seams open, seams by themselves, random signs, one seam turned, one seam shut. One kind; N=24. Units p.
from kel import *
import sys; from math import comb
hc=4/3*s; N=24
def box(n):
    pts=[]
    for c in itertools.product(range(n),repeat=3):
        for h in (0,.5):
            for q in rep: pts.append(np.mod(q+h+np.array(c),n))
    X=np.array(pts); d=X[None]-X[:,None]; d-=n*np.round(d/n); L=np.linalg.norm(d,axis=2); e=[(i,j,d[i,j]/s) for i,j in zip(*np.nonzero(abs(L-s)<1e-6)) if i<j]; return X,e
def q0(n,e,P,r,x=None):
    q=np.zeros((2*n,2*n),complex); q[np.arange(2*n),np.arange(2*n)]=P
    for k,(i,j,u) in enumerate(e):
        t=1. if x is None else x[k]; m=np.tensordot(u,sig,1); q[2*j:2*j+2,2*i:2*i+2]+=t*(-r*I2+m); q[2*i:2*i+2,2*j:2*j+2]+=t*(-r*I2-m)
    return q
def E(q,P): return P*len(q)-np.linalg.svd(q,compute_uv=False).sum()
def bloch(k,P,r):
    q=P*np.eye(12,dtype=complex)
    for i,c in enumerate(rep):
        for j,w in enumerate(corner_nb(c)): 
            jj,dv=w; m=np.tensordot(dv/s,sig,1); q[2*jj:2*jj+2,2*i:2*i+2]+=(-r*I2+m)*np.exp(-1j*k@dv)
    return q
from functools import lru_cache
_n={}
def corner_nb(c):
    t=tuple(c)
    if t not in _n:
        o=[]
        for i,j in seam:
            if np.linalg.norm(corner[i]-c)<1e-6: o.append((key(corner[j]),corner[j]-corner[i]))
        # fourth seam: sum of directions is zero
        dv=-sum(x[1] for x in o); o.append((key(c+dv),dv)); _n[t]=o
    return _n[t]
if __name__=="__main__":
    rng=np.random.default_rng(2)
    print("rest wave: directions add up to nothing at every corner:",max(np.linalg.norm(sum(x[1] for x in corner_nb(c))) for c in rep))
    for r in (.5,.6,.7,.75,.8,.85,.9,1.):
        P=4*r; top=0; far=9; bands=[]
        for _ in range(60):
            n=rng.normal(size=3); n/=np.linalg.norm(n); k0=rng.uniform(-6,6,3)*(rng.random()<.6); ks=np.linspace(0,2*np.pi,81); L=np.array([np.sort(np.linalg.svd(bloch(k0+k*n,P,r),compute_uv=False))[::2] for k in ks]); top=max(top,(np.abs(np.diff(L,axis=0))/np.diff(ks)[:,None]).max()/hc)
        L=np.linalg.svd(bloch(np.array([.02,0,0]),P,r),compute_uv=False)[-1]/.02/hc
        print("r %.2f  long waves %.4f c, fastest anywhere %.4f c"%(r,L,top),flush=True)
