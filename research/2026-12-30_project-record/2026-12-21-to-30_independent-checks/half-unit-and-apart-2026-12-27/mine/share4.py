"""Foams without order, every wave k (box repeated): own price; needs displacement of each seam = length x n."""
from share import *
from scipy.optimize import minimize
def lw(F,S,fac,starts=3,seed=0,own=True):
    J=spin(S)/S; d=len(J[0]); N=F["N"]; a,b=F["a"],F["b"]; L=F["L"][:,None]*F["n"]; t=F["t"]*fac; r=np.sqrt(F["room"]); X0=np.zeros(N); np.add.at(X0,a,t*r[b]/r[a]); np.add.at(X0,b,t*r[a]/r[b])
    B0=t[:,None,None]*np.eye(d); A0=-1j*F["g"][:,None,None]*np.einsum("ej,juv->euv",F["n"],J)
    def f(k,s,ret=False):
        ph=np.exp(1j*L@k)[:,None,None]; H=np.zeros((N,d,N,d),complex); B=(B0+s*A0)*ph; np.add.at(H,(a,slice(None),b),B); np.add.at(H,(b,slice(None),a),B.conj().transpose(0,2,1)); H=H.reshape(N*d,N*d); H[np.arange(N*d),np.arange(N*d)]-=np.repeat(X0,d)
        return -sl.eigsh(H,k=1,which="LA",tol=1e-8,return_eigenvectors=False)[0] if N*d>250 else -np.linalg.eigvalsh(H)[-1]
    best=(9,); rng=np.random.default_rng(seed)
    for s in (1,-1):
        for _ in range(starts):
            q=minimize(f,rng.normal(size=3)*1.2/fac,args=(s,),method="Nelder-Mead",options=dict(xatol=1e-3,fatol=1e-7,maxiter=60))
            if q.fun<best[0]: best=(q.fun,q.x)
    return -best[0],np.linalg.norm(best[1])
if __name__=="__main__":
    for kind in ("evened","fell"):
        for law,facs in ((1,(1.,3.,10.,30.)),(2,(1.,3.,10.))):
            for fac in facs:
                r=[lw(net(kind,24,s,law),.5,fac) for s in (0,1)]; print(kind,"law",law,"step x",fac,"S .5: least weight at rest, own price",[round(q[0],4) for q in r],"x step factor",[round(q[0]*fac,3) for q in r],"wave length in voxels",[round(2*np.pi/max(q[1],1e-9),1) for q in r],flush=True)
