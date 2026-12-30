# does anything else come to nought anywhere among the waves, at any price? one sort at a time (half-turned part cut+t or cut-t, plain part s)
import numpy as np, time
from scipy.optimize import minimize
exec(open('/mnt/project-files/key-framings/double-end/scan.py').read().split("k=rng.normal")[0])
N=len(sites); I2=np.eye(2)
I=np.array([b[0] for b in bonds]); J=np.array([b[1] for b in bonds]); D=np.array([b[2] for b in bonds]); R=D/np.linalg.norm(D,axis=1)[:,None]
SD=np.einsum('mi,iab->mab',R,np.array([sx,sy,sz]))
def big(ks,mu,s,t):
    ph=np.exp(1j*ks@D.T)                       # nk x nb
    n=len(ks); h=np.zeros((n,N,N),complex)

    H4=np.zeros((n,N,2,N,2),complex); P4=np.zeros((n,N,2,N,2),complex)
    for b in range(len(bonds)):
        H4[:,I[b],:,J[b],:]+=-(ph[:,b])[:,None,None]*I2
        P4[:,I[b],:,J[b],:]+=(ph[:,b])[:,None,None]*(s*I2+t*SD[b])
    a=H4.reshape(n,2*N,2*N)+mu*np.eye(2*N); c=P4.reshape(n,2*N,2*N)
    top=np.concatenate([a,c],2); bot=np.concatenate([c.conj().transpose(0,2,1),-a],2)
    return np.concatenate([top,bot],1)
def low(ks,mu,s,t): return np.abs(np.linalg.eigvalsh(big(ks,mu,s,t))).min(1)
g=np.array([0,.25,.5,.75,1.0])*2*np.pi
special=[np.array([a,b,c]) for a in g for b in g for c in g]
rng=np.random.default_rng(1); extra=[2*np.pi*(rng.random(3)*2-1) for _ in range(90)]
ks=np.array(special+extra)
t0=time.time()
for s,t,name in ((.212,.712,"sort one"),(-.212,.288,"sort two"),(.031,.595,"sort one, plain 0.09"),):
    found=[]
    for mu in np.arange(-6,6.01,.25):
        w=low(ks,mu,s,t); o=np.argsort(w)[:2]
        for q in o:
            r=minimize(lambda x: low(x[None,:3],x[3],s,t)[0],np.r_[ks[q],mu],method='Nelder-Mead',options=dict(maxiter=160,xatol=1e-6,fatol=1e-9))
            if r.fun<2e-4: found.append((round(r.x[3],2),tuple(np.round((r.x[:3]/(2*np.pi))%1.0,2)),round(r.fun,6)))
        if time.time()-t0>95: break
    from collections import Counter
    c=Counter((f[0],f[1]) for f in found)
    print(name,"nought at (price, wave):",sorted(c)[:14],"... prices seen",sorted(set(f[0] for f in found))[:12], "last price tried %.2f"%mu, "%.0f s"%(time.time()-t0))
    t0=time.time() if False else t0
