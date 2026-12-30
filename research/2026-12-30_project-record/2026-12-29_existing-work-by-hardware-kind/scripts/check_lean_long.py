# V6 on longer rows: levels only (own beats and growth), nothing stepped in time. Needs scipy.
# Result, growth a step for the gentle lean: 3.81e-4 (3,000 parts), 3.45e-4 (8,000), 3.41e-4 (16,000), 3.41e-4 (24,000). A lean that stops at 1: none.
# With the edge at 200 parts and 68 suns one step is 3.35e-6 s, so 3.41e-4 a step is 2.7 times more every 9.8 ms.
# Energy = sum pi^2/2 + d^2/2 + v d (pi_l+pi_l+1)/2
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl, sys
def mat(v,n,g):
    i=np.arange(n-1)
    D=sp.csr_matrix((np.r_[-np.ones(n-1),np.ones(n-1)],(np.r_[i,i],np.r_[i,i+1])),(n-1,n))
    S=sp.csr_matrix((np.full(2*(n-1),.5),(np.r_[i,i],np.r_[i,i+1])),(n-1,n)); V=sp.diags(v)
    return sp.bmat([[S.T@V@D,sp.identity(n)],[-(D.T@D),-(D.T@V@S)-sp.diags(g)]]).tocsc()
def grow(shape,n,absorb,shifts):
    x=np.arange(n-1)+.5; out=np.sqrt(200/x)
    v={'gentle':np.where(x>=200,out,np.where(x>=200/2.25,np.minimum(out,1.5),1.5*np.minimum(1,x/60.))),
       'stops':np.where(x>=200,out,np.minimum(1,x/60.))}[shape]
    y=np.arange(n); s=np.clip((y-(n-absorb))/absorb,0,1); g=0.02*s**2
    M=mat(v,n,g); best=[]
    for sh in shifts:
        ev=sl.eigs(M,k=12,sigma=sh,return_eigenvectors=False,tol=1e-10); best+=list(ev)
    r=sorted({(round(e.real,7),round(abs(e.imag),6)) for e in best},reverse=True)
    return r[:4]
for n,a in ((3000,1500),(8000,4000),(16000,9000),(24000,14000)):
    print('gentle',n,a,grow('gentle',n,a,(3.4e-4,4e-4+2e-4j,2.5e-4+5e-4j)),flush=True)
print('stops ',16000,9000,grow('stops',16000,9000,(1e-4,1e-4+2e-4j,1e-4+1e-3j)))
