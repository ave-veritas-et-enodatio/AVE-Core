"""The kind that is odd when light's plus and minus trade places and even under the half turn: is what gets light one electron with its positron?"""
import numpy as np, sys
from rest import *
from scipy.optimize import brentq
def run(etaL,etaR,seed,amp=0.25,maxd=2):
    BL=bonds(maxd); rng=np.random.default_rng(seed); base=plain(BL)
    M={b:rng.normal(size=(8,8))+1j*rng.normal(size=(8,8)) for b in BL}
    for _ in range(4): M=symmetrize(M,etaL,etaR,BL)
    n=max(np.abs(M[b]).max() for b in BL); lam=amp/n
    # neutral half-turned cuts, so that a speed is possible
    cut={}
    for (i,pp) in BL:
        d=np.array(pp)-np.array(sites[i])
        nn=d/np.sqrt(max(d@d,1)); cut[(i,pp)]=P(sy,sx,nn[0]*sx+nn[1]*sy+nn[2]*sz)*(0.6 if d@d==2 else 0)
    c2=cut
    for _ in range(3): c2=symmetrize(c2,etaL,etaR,BL)
    ok=max(np.abs(c2[b]-cut[b]).max() for b in BL)
    if ok>1e-9:
        cut={b:cut[b]*1j for b in BL}; c2=cut
        for _ in range(3): c2=symmetrize(c2,etaL,etaR,BL)
        ok=max(np.abs(c2[b]-cut[b]).max() for b in BL)
    H=lambda E,k:table(base,k)+E*np.kron(np.eye(6),P(sz,s0,s0))+lam*table(M,k)+table(c2,k)
    return H,ok
if __name__=="__main__":
    C2=np.kron(np.eye(6),P(s0,sx,s0)); Q=np.kron(np.eye(6),P(sz,s0,s0))
    for seed in range(1,9):
        H,ok=run(-1,1,seed)
        lo=lambda E:np.sort(np.linalg.eigvalsh(H(E,np.zeros(3))))
        Es=np.linspace(6,2,400); v=np.array([lo(E)[24:].min() if True else 0 for E in Es])
        # electron levels: 24 above; first price from above at which a level reaches nought
        z=[np.abs(lo(E)).min() for E in Es]
        i=next((i for i in range(1,399) if z[i]<z[i-1] and z[i]<z[i+1]),None)
        # sign change of the lowest electron level counted by inertia
        npos=np.array([(lo(E)>0).sum() for E in Es])
        w,u=np.linalg.eigh(H(Es[i],np.zeros(3)))
        order=np.argsort(np.abs(w))[:8]
        U=u[:,order]; lab=np.linalg.eigvalsh(U[:,:4].conj().T@C2@U[:,:4]).round(3)
        # which of the four are electrons (weight mostly on a) 
        info=[]
        for t in (1,-1):
            Pt=(np.eye(48)+t*C2)/2; W=np.linalg.eigvalsh(Pt@H(Es[i],np.zeros(3))@Pt+1e3*(np.eye(48)-Pt)); W=W[W<500]
            info.append((t,np.round(W[W>0].min(),4),np.round(-W[W<0].max(),4)))
        # slope near the price of least level
        from scipy.optimize import minimize_scalar
        f=lambda E:np.abs(lo(E)).min()
        r=minimize_scalar(f,bounds=(Es[i+1],Es[i-1]),method="bounded",options=dict(xatol=1e-11)); E=r.x
        d=np.array([0.3,0.5,0.81]);d/=np.linalg.norm(d)
        disp=[np.round(np.sort(np.abs(np.linalg.eigvalsh(H(E,q*d))))[:4],5) for q in (0.05,0.1,0.2)]
        print("seed",seed,"cut allowed: off by %.0e"%ok,"| price %.4f least %.5f"%(E,r.fun),"| sort, electron, positron there:",info,"| away from rest 0.05 0.1 0.2:",[x[0] for x in disp],[x[3] for x in disp])
