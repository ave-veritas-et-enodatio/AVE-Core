# the same futures with full fits instead of straight-line ones, fewer throws
import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
from multiprocessing import Pool
from s1_own import *
from s1_future import f, solve
g=47/30.
d0=dict(real); A0=fit(d0,'BC',False); B0=fit(d0,'BC',True)
om,D1,A1,B1=solve(3.2)
def sampler(data,use,free,best):
    # today's uncertainty around the best fit, straight-line, from the fit's own slopes
    idx=[0,1,2,3,4] if free else [0,1,2]; p=best[1]; sc=np.array([1e-4,1e-4,1e-6,1e-3,3e-3])
    def R(p):
        dv,dM,dH,t,mu=model(p); o=[baoresid(dv,dM,dH,data['B']),cL@(t-data['C'])]
        if 'S' in use: o.append(snresid(mu,data['S'],f))
        return np.concatenate(o)
    J=[]
    for i in idx:
        q=p.copy(); q[i]+=sc[i]; q2=p.copy(); q2[i]-=sc[i]; J.append((R(q)-R(q2))/(2*sc[i]))
    J=np.array(J).T; C=np.linalg.inv(J.T@J); return idx,p,np.linalg.cholesky(C)
SM={}
for nm,data,use,a,b in (("no SN",d0,'BC',A0,B0),("with SN",D1,'BCS',A1,B1)):
    SM[(nm,"real")]=(data,use,sampler(data,use,True,b)); SM[(nm,"steady")]=(data,use,sampler(data,use,False,a))
def one(job):
    key,seed=job; rng=np.random.default_rng(seed); data,use,(idx,p,L)=SM[key]
    t=p.copy(); t[idx]=p[idx]+L@rng.normal(size=len(idx))
    dv,dM,dH,_,_=model(t); q=np.sqrt(g-1)
    u=rng.normal(size=6); v=rng.normal(size=6)
    new=(dv+DV[1]/q*rng.normal(), dM+eM/q*u, dH+eH/q*(r*u+np.sqrt(1-r*r)*v))
    a=fit(data,use,False,f,extra=(new,g-1)); b=fit(data,use,True,f,extra=(new,g-1),p0=B0[1] if use=='BC' else B1[1])
    return key,S(a[0]-b[0])
if __name__=="__main__":
    print("today: no SN %.2f, with SN %.2f"%(S(A0[0]-B0[0]),S(A1[0]-B1[0])))
    jobs=[(k,1000*i+j) for i,k in enumerate(SM) for j in range(400)]
    with Pool(4) as P: out=P.map(one,jobs,chunksize=10)
    for k in SM:
        z=np.array([v for kk,v in out if kk==k]); now=S(A0[0]-B0[0]) if k[0]=="no SN" else S(A1[0]-B1[0])
        print("%-8s %-7s median %.2f +- %.2f | over 5: %.1f %% | over 3.4: %.0f %% | under 3: %.0f %% | went up: %.0f %%"%(k[0],k[1],np.median(z),z.std(),100*(z>5).mean(),100*(z>3.4).mean(),100*(z<3).mean(),100*(z>now).mean()))
