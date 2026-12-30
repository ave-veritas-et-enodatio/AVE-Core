"""Kelvin's foam at every wave k (Bloch on the box of 16), and the strength of the step; foams at own price."""
from share import *
from scipy.optimize import minimize
F=net("kelvin",16,0,1); L=F["L"][:,None]*F["n"]; N=F["N"]
def m(k,S,fac,s):
    J=spin(S)/S; d=len(J[0]); ph=np.exp(1j*L@k); H=np.zeros((N,d,N,d),complex); a,b=F["a"],F["b"]; I=np.eye(d)
    B=(fac*F["t"])[:,None,None]*I-s*1j*F["g"][:,None,None]*np.einsum("ej,juv->euv",F["n"],J); B=B*ph[:,None,None]
    for e in range(len(a)): H[a[e],:,b[e],:]+=B[e]; H[b[e],:,a[e],:]+=B[e].conj().T
    return np.linalg.eigvalsh(H.reshape(N*d,-1))[-1]
rng=np.random.default_rng(0); q=2*np.pi/ho.foam("kelvin",16)["side"]
for S in (.5,1.,1.5):
    for fac in ((1.,2.,4.,10.,30.,100.) if S!=1.5 else (1.,10.)):
        best=(-1,)
        for st in range(3 if fac>1 else 5):
            r=minimize(lambda k: -m(k,S,fac,1),rng.normal(size=3)*2/fac**.7+1e-3,method="Nelder-Mead",options=dict(xatol=1e-4,fatol=1e-8,maxiter=120))
            if -r.fun>best[0]: best=(-r.fun,r.x)
        kk=np.linalg.norm(best[1]); print("S",S,"step",.75*fac,"least weight at rest %.5f"%(best[0]-3*fac),"by hand 2/(3t) %.4f"%(2/(3*.75*fac)),"k x seam (this zone) %.3f"%(kk*K_L),"| wave length in voxels %.2f"%(2*np.pi/kk if kk>1e-6 else 0),flush=True)
