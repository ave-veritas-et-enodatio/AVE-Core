"""Can two waves that meet on rows keep a momentum Q as well as their beat and their turn per part (up to whole turns)?
Plane, straight rows, w = 2 sqrt(sin^2 kx/2 + sin^2 ky/2). For random pairs k1, k2 of a given size: walk along the curve of all outcomes k3, k4 = k1+k2-k3 that keep the beat, and look at how much of
Q = f(k1)+f(k2) is missing, for f = sin k (kept by free waves with neighbor links) and for f with longer links (true to k^3, k^5, ... : sum a_d sin d k).
If some outcome other than 'nothing happened' or 'swapped' had nothing missing, waves could meet and keep Q. One number per pair: the least miss away from the trivial outcomes, over |Q|. Also: the typical miss over the whole curve."""
import numpy as np
from math import factorial
w=lambda k: 2*np.sqrt(np.sin(k[...,0]/2)**2+np.sin(k[...,1]/2)**2)
def coef(p):                                                   # sum a_d sin(d k) = k + O(k^(2p+1))
    A=np.array([[d**(2*j+1) for d in range(1,p+1)] for j in range(p)],float); b=np.zeros(p); b[0]=1; return np.linalg.solve(A,b)
def f(k,p): a=coef(p); return sum(a[d-1]*np.sin(d*k) for d in range(1,p+1))
wrap=lambda k: (k+np.pi)%(2*np.pi)-np.pi
def outcomes(k1,k2,n=720):
    P=k1+k2; E=w(k1)+w(k2); c=P/2; th=np.linspace(0,2*np.pi,n,endpoint=False); e=np.stack([np.cos(th),np.sin(th)],-1)
    g=lambda r: w(c+r[:,None]*e)+w(P-c-r[:,None]*e)-E        # root in r along each direction (first one out)
    lo=np.zeros(n); hi=np.full(n,np.nan); rs=np.linspace(0,np.pi,200); v0=g(np.zeros(n)); prev=v0
    for a,b in zip(rs[:-1],rs[1:]):
        v=g(np.full(n,b)); new=np.isnan(hi)&(np.sign(v)!=np.sign(prev)); lo[new]=a; hi[new]=b; prev=v
    ok=~np.isnan(hi); lo=lo[ok]; hi=hi[ok]; ee=e[ok]; g2=lambda r: w(c+r[:,None]*ee)+w(P-c-r[:,None]*ee)-E; s=np.sign(g2(lo)+1e-15)
    for _ in range(50): m=.5*(lo+hi); q=np.sign(g2(m))==s; lo=np.where(q,m,lo); hi=np.where(q,hi,m)
    r=.5*(lo+hi); return c+r[:,None]*ee,P-c-r[:,None]*ee
if __name__=='__main__':
    rng=np.random.default_rng(3)
    print('size of the turns per part | links reach | share of Q missing over all outcomes, typical | least share missing in an outcome more than 20 degrees away from the trivial ones')
    for K in (0.05,0.2,0.6,1.2,2.0):
        for p in (1,2,4):
            typ=[];least=[]
            for _ in range(60):
                a=rng.uniform(0,2*np.pi,2); k1=K*rng.uniform(.6,1)*np.array([np.cos(a[0]),np.sin(a[0])]); k2=K*rng.uniform(.6,1)*np.array([np.cos(a[1]),np.sin(a[1])])
                k3,k4=outcomes(k1,k2); 
                if len(k3)<50: continue
                q0=f(k1,p)+f(k2,p); miss=np.linalg.norm(f(k3,p)+f(k4,p)-q0,axis=1)/(np.linalg.norm(f(k1,p))+np.linalg.norm(f(k2,p)))
                d=lambda a,b: np.linalg.norm(wrap(a-b),axis=1); far=(np.minimum(d(k3,k1),d(k3,k2))>.35*K)
                typ.append(np.sqrt((miss**2).mean())); 
                if far.any(): least.append(miss[far].min())
            print('%.2f | %d | %.1e | median of the least %.1e, smallest %.1e'%(K,p,np.median(typ),np.median(least),np.min(least)),flush=True)
