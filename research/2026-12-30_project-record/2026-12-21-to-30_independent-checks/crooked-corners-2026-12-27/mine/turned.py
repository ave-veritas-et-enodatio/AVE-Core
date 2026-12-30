"""Own code, after the seal and after the skeptic: one corner of a whole foam counts a plus for an electron with a positron (the way (- - +)), all other corners keep the flip rule. Whole foam with all its walls,
ring signs all plus. The sea of free ends is brought to a chain of blocks of four (block Lanczos from the corner), the corner with its first L blocks is solved in full, for both ways; the difference is what the
turned corner costs. usage: turned.py kind voxels seed law factor how_many layers ... (layers: 10 = one more layer, 12 = one and two orbitals of the next)"""
import sys,time; import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, itertools
from foamtree import net,sig,isy
from foams import longest
def one(F,x,eta):
    N=F["N"]; H=np.zeros((4*N,4*N),complex)
    for c in range(N): H[4*c:4*c+4,4*c:4*c+4]=np.diag([x[c],x[c],-x[c],-x[c]])
    for l,(a,b) in enumerate(zip(F["a"],F["b"])):
        V=np.zeros((4,4),complex); M=F["g"][l]*(np.tensordot(F["n"][l],sig,1)@isy); V[:2,2:]=M; V[2:,:2]=-M.conj().T; V[:2,:2]=-F["t"][l]*np.eye(2); V[2:,2:]=eta[l]*F["t"][l]*np.eye(2)
        H[4*a:4*a+4,4*b:4*b+4]+=V; H[4*b:4*b+4,4*a:4*a+4]+=V.conj().T
    return H
def chain(H,d,L):
    """block Lanczos: first block the modes d, then L blocks"""
    n=len(H); Q=[np.eye(n)[:,d].astype(complex)]; done=Q[0]
    for k in range(L):
        W=H@Q[-1]; 
        for _ in range(3): W=W-done@(done.conj().T@W)
        U,s,_=np.linalg.svd(W,full_matrices=False); U=U[:,s>1e-10]
        if not U.shape[1]: break
        Q.append(U); done=np.hstack([done,U])
    return done.conj().T@H@done
def active(H,d,K,extra=0,wU=None):
    """the modes d and what they share with the filled and the empty states, K more layers of each (Krylov): the flip rule's own sea is exact in it, the turned corner's level is a strict limit from above"""
    w,U=np.linalg.eigh(H) if wU is None else wU; n=len(w)//2; parts=[]
    for ix in (slice(0,n),slice(n,None)):
        ws=w[ix]; X=U[d][:,ix].conj().T; Q=None                  # d's part in this half, in eigenstates
        for k in range(K+1+(extra>0)):
            if Q is not None:
                for _ in range(3): X=X-Q@(Q.conj().T@X)
            u,sv,_=np.linalg.svd(X,full_matrices=False); u=u[:,sv>1e-9]
            if k==K+1: u=u[:,:extra]
            Q=u if Q is None else np.hstack([Q,u]); X=ws[:,None]*u
        parts.append(U[:,ix]@Q)
    A=np.hstack(parts); nf=parts[0].shape[1]; D=np.zeros((len(H),len(d)),complex); D[d,range(len(d))]=1
    R=A-D@(D.conj().T@A); u,sv,_=np.linalg.svd(R,full_matrices=False); B=np.hstack([D,u[:,:A.shape[1]-len(d)]]); return B.conj().T@H@B,nf,(w[:n]).sum()
class ED:
    cache={}
    def __init__(s,M,n):
        st=np.array([sum(1<<i for i in c) for c in itertools.combinations(range(M),n)],dtype=np.int64); s.st=np.sort(st); s.M=M; s.D=len(st)
    def ham(s,h,turned=()):
        """turned: list of (electron modes, positron modes) of turned corners"""
        st=s.st; R=[];C=[];Z=[]; diag=sum(h[p,p].real*((st>>p)&1) for p in range(s.M)).astype(complex); idx=np.arange(s.D)
        P=[1-2*(sum((st>>q)&1 for q in pm)&1) for em,pm in turned]
        for p in range(s.M):
            for q in range(s.M):
                if p==q or abs(h[p,q])<1e-12: continue
                ok=(((st>>q)&1)==1)&(((st>>p)&1)==0); a=st[ok]; i=idx[ok]; lo,hi=min(p,q),max(p,q); m=((1<<hi)-1)&~((1<<(lo+1))-1); sg=1-2*(np.bitwise_count(a&m).astype(int)&1); z=h[p,q]*sg
                for (em,pm),Pk in zip(turned,P):
                    if (p in em)!=(q in em): z=z*Pk[ok] if not ((p in pm) or (q in pm)) else z
                b=a^(1<<q)^(1<<p); R.append(np.searchsorted(st,b)); C.append(i); Z.append(z)
        return sp.csr_matrix((np.concatenate(Z),(np.concatenate(R),np.concatenate(C))),shape=(s.D,s.D))+sp.diags(diag)
def ground(H,tol=1e-7): return np.linalg.eigvalsh(H.toarray())[0] if H.shape[0]<400 else sla.eigsh(H,k=1,which='SA',tol=tol,return_eigenvectors=False)[0]
def prices(F,fac):
    r=np.sqrt(F["room"]); x=np.zeros(F["N"]); np.add.at(x,F["a"],F["t"]*r[F["b"]]/r[F["a"]]); np.add.at(x,F["b"],F["t"]*r[F["a"]]/r[F["b"]]); return fac*x
if __name__=="__main__":
    kind,vox,seed,law,fac,many=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]); Ls=list(map(int,sys.argv[7:])); t0=time.time(); F=net(kind,vox,seed,law); x=prices(F,fac); H=one(F,x,np.ones(len(F["a"]))); e=np.linalg.eigvalsh(H)
    N=F["N"]; print(kind,vox,seed,'law',law,'price x',fac,N,'corners; flip rule %.5f a corner; lightest end %.4f'%((e[e<0].sum()+2*x.sum())/N,abs(e).min()),flush=True)
    s=F["seam"]; g=F["g"][s]; t=F["t"][s]; u=(g*t)[:,:,None]*F["n"][s]*F["sign"][:,:,None]; G=((g**2).sum(1)**2-(g**4).sum(1))/2; hand=(2*G-(u.sum(1)**2).sum(1))/x**3; o=np.argsort(hand)
    pick=np.unique(np.r_[o[:many//2],np.random.default_rng(1).choice(N,many-many//2,replace=False)]) if many<N else np.arange(N); pick=pick[np.argsort(hand[pick])]; out=[]; eds={}; wU=np.linalg.eigh(H)
    for c in pick:
        d=[4*c+i for i in range(4)]; row=[]
        for L in Ls:
            h,nf,_=active(H,d,L//10,L%10,wU); eds.setdefault((len(h),nf),ED(len(h),nf)); ed=eds[len(h),nf]; w=np.linalg.eigvalsh(h); fl=w[:nf].sum(); T=ed.ham(h,[((0,1),(2,3))]); row.append((ground(T)-fl,))
        out.append([r[0] for r in row]); print('corner %3d hand %+.3f strongest step %.2f price %.2f | turned corner costs'%(c,hand[c],t[c].max(),x[c]),np.round(out[-1],4),'%d s'%(time.time()-t0),flush=True)
    out=np.array(out); print('least %s, mean %s, gains at %d of %d'%(np.round(out.min(0),4),np.round(out.mean(0),4),(out[:,-1]<0).sum(),len(out)))
