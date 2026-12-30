"""Part 3. Ends that share, pull along the seam only: price at which the first wave gives way, minus what the steps give back to the lightest state at rest = least weight an end can have (pairs).
H = [[x-T, D],[D+, x-T]], D_ij = g S.n_ij/S  (anti-hermitian), so H >= 0 <=> x >= top of T + A and of T - A, A_ij = -i g S.n_ij/S."""
import sys; sys.path.insert(0,'/home/user/audit39/mine'); sys.dont_write_bytecode=True
import os
from foams import net, longest, K_L, ho
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl, time
def spin(S):
    m=np.arange(S,-S-1,-1); d=len(m); Sp=np.zeros((d,d)); 
    for i in range(d-1): Sp[i,i+1]=np.sqrt(S*(S+1)-m[i+1]*(m[i+1]+1))
    return np.array([(Sp+Sp.T)/2,(Sp-Sp.T)/2j,np.diag(m)])
def mats(F,S,fac=1.):
    J=spin(S)/S if S else None; d=int(2*S+1); N=F["N"]; a,b=F["a"],F["b"]; t=F["t"]*fac
    T=sp.coo_matrix((t,(a,b)),(N,N)); T=(T+T.T).tocsr(); X0=np.zeros(N); r=np.sqrt(F["room"]); np.add.at(X0,a,t*r[b]/r[a]); np.add.at(X0,b,t*r[a]/r[b])
    B=-1j*F["g"][:,None,None]*np.einsum("ej,juv->euv",F["n"],J); u,v=np.meshgrid(range(d),range(d),indexing="ij"); I=(a[:,None,None]*d+u).ravel(); K=(b[:,None,None]*d+v).ravel()
    A=sp.coo_matrix((B.ravel(),(I,K)),(N*d,N*d)); A=(A+A.conj().T).tocsr(); return T,X0,A,d
def top(M): 
    if M.shape[0]<700: w,v=np.linalg.eigh(M.toarray()); return w[-1],v[:,-1]
    w,v=sl.eigsh(M,k=2,which="LA",tol=1e-9,ncv=60); i=np.argmax(w); return w[i],v[:,i]
def least(F,S,fac=1.):
    T,X0,A,d=mats(F,S,fac); I=sp.identity(d); t0=top(T.astype(float))[0]; TI=sp.kron(T,I).tocsr(); XI=sp.diags(np.repeat(X0,d)); out=[]
    for s in (1,-1):
        w1,v1=top((TI+s*A).tocsr()); w2,v2=top((TI-XI+s*A).tocsr()); out.append((w1-t0,w2,1/((abs(v2)**2).reshape(-1,d).sum(1)**2).sum()/F["N"]))
    o=np.array(out); return max(o[:,0]),max(o[:,1]),o[np.argmax(o[:,1]),2],t0
if __name__=="__main__":
    for kind,vox,seeds in (("kelvin",16,1),("kelvin",54,1),("evened",24,3),("evened",96,2),("fell",24,3),("fell",96,2)):
        for law in ((1,) if kind=="kelvin" else (1,2)):
            for S in (.5,1.,1.5):
                r=np.array([least(net(kind,vox,s,law),S) for s in range(seeds)]); print(kind,vox,"law",law,"S",S,"least weight at rest: even price",r[:,0].round(4),"own price",r[:,1].round(4),"spread over share of corners",r[:,2].round(3),"steps give back",r[:,3].round(3),flush=True)
