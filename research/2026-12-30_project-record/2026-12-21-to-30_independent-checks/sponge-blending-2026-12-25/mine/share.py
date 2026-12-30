# true-left share of the new left half against strength, own plane-wave code (matrix free, FFT), 25 Dec 2026
import numpy as np, sys
from scipy.sparse.linalg import LinearOperator, eigsh
s0=np.eye(2);sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1.,-1]).astype(complex)
AL=[np.kron(sz,s) for s in (sx,sy,sz)]; BE=np.kron(sx,s0); G5=np.kron(sz,s0)
def pattern(name,n):
    g=(np.arange(n)+.5)/n; X,Y,Z=np.meshgrid(g,g,g,indexing='ij')   # box 1
    t=2*np.pi
    if name=='cube': f=np.sin(t*X)*np.sin(t*Y)*np.sin(t*Z); s=.5; V=1/8          # checkerboard, spacing 1/2
    if name=='G': f=np.sin(t*X)*np.cos(t*Y)+np.sin(t*Y)*np.cos(t*Z)+np.sin(t*Z)*np.cos(t*X); V=1/16; s=None
    if name=='D':   # diamond net voronoi: sign by nearest fcc(0) or fcc(+1/4)
        P=np.stack([X,Y,Z],-1); best=[np.full(X.shape,9.),np.full(X.shape,9.)]
        for k,o in enumerate((0.,.25)):
            for b in ((0,0,0),(0,.5,.5),(.5,0,.5),(.5,.5,0)):
                d=P-(np.array(b)+o+.013*0); d-=np.round(d); best[k]=np.minimum(best[k],(d**2).sum(-1))
        f=best[1]-best[0]; V=1/8; s=np.sqrt(3)/4
    if s is None: s=V**(1/3)
    return np.where(f>0,1.,-1.),s
def solve(name,x,n,k=(0,0,0),m=8):
    S,s=pattern(name,n); M0=x/s
    q=2*np.pi*np.fft.fftfreq(n,1/n); K=np.stack(np.meshgrid(q,q,q,indexing='ij'))+np.array(k,float).reshape(3,1,1,1)
    N=n**3
    Kmax=np.pi*n
    def H(v):
        v=v.reshape(4,n,n,n); F=np.fft.fftn(v,axes=(1,2,3)); o=0
        for a in range(3): o=o+np.einsum('ij,jxyz->ixyz',AL[a],K[a]*F)
        return (np.fft.ifftn(o,axes=(1,2,3))+M0*S*np.einsum('ij,jxyz->ixyz',BE,v)).ravel()
    # invert H^2+eps by lanczos on -(H^2) with shift? use lobpcg with free preconditioner
    from scipy.sparse.linalg import lobpcg
    A=LinearOperator((4*N,4*N),matvec=lambda v:H(H(v.ravel())),matmat=lambda V:np.stack([H(H(V[:,i])) for i in range(V.shape[1])],1),dtype=complex)
    den=1/((K**2).sum(0)+M0**2+1)
    def pre(v): v=v.reshape(4,n,n,n); return np.fft.ifftn(den*np.fft.fftn(v,axes=(1,2,3)),axes=(1,2,3)).ravel()
    Mp=LinearOperator((4*N,4*N),matvec=pre,matmat=lambda V:np.stack([pre(V[:,i]) for i in range(V.shape[1])],1),dtype=complex)
    rng=np.random.default_rng(1); X0=rng.normal(size=(4*N,m))+1j*rng.normal(size=(4*N,m))
    for i in range(4): X0[:,i]*=.01; X0[i*N:(i+1)*N,i]+=1
    w,V=lobpcg(A,X0,M=Mp,largest=False,tol=1e-7,maxiter=400)
    return S,s,M0,w,V,H
if __name__=='__main__':
    for name in ('cube','D','G'):
        for x in (.1,.3,1,2,3,6,12):
            n=17 if x<4 else 25
            if name=='cube': n+=1-(n%2)
            S,s,M0,w,V,H=solve(name,x,n)
            o=np.argsort(w); Z=V[:,o[:4]]; Z,_=np.linalg.qr(Z); N=n**3
            g=Z.conj().T@np.concatenate([Z[:2*N],-Z[2*N:]])
            c=np.linalg.eigvalsh(g)
            al=np.linalg.eigvalsh(Z.conj().T@np.concatenate([(lambda v:np.einsum('ij,jx->ix',AL[2],v.reshape(4,N)).ravel())(Z[:,i])[:,None] for i in range(4)],1))
            Gk=2*np.pi*np.fft.fftfreq(n,1/n); KK=np.add.outer(np.add.outer(Gk**2,Gk**2),Gk**2); F=np.abs(np.fft.fftn(S)/N)**2; KK[0,0,0]=np.inf
            pt=(F/KK).sum()*M0**2
            print(name,'x',x,'n',n,'levels^2',np.round(w[o[:5]],7),'c',round(c[-1],5),'true-left share',round((1+c[-1])/2,5),'wrong share',round((1-c[-1])/2,6),'2nd order',round(pt,6),'speed',round(al[-1],4),'mean',S.mean(),flush=True)
