"""Endless tree, four seams a corner, corners that may hold closed (S) and open (T) pairs of one charge at costs C and O. After treeq.py; charge kept apart in every branch."""
import os; os.environ.setdefault("OPENBLAS_NUM_THREADS","1"); os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np, sys, time
import treeq
from treeq import Net as Net0, half, tet, sig, isy, tree_free3
from hand4 import charge_ops
def setup(kind,C,O,x,c,most=None):
    Cr,num,S,T=charge_ops(kind); n=len(num); P=np.diag((-1.)**num); I=np.eye(n); e=[np.kron(Cr[k],I) for k in (0,1)]; p=[np.kron(P if c<0 else I,Cr[k]) for k in (0,1)]
    on=np.diag(np.add.outer(x*num+C*S+O*T,x*num+C*S+O*T).ravel()); q=np.subtract.outer(num,num).ravel().astype(int); N=np.add.outer(num,num).ravel(); keep=np.arange(n*n)
    if most: keep=np.flatnonzero(np.add.outer(T,T).ravel()<=most)
    ix=np.ix_(keep,keep); return [m[ix] for m in e+p],on[ix],q[keep],N[keep],np.add.outer(T,T).ravel()[keep],np.add.outer(S,S).ravel()[keep]
class NetG(Net0):
    def __init__(s,a,c,kind,C,O,x,t,eta=1,tr=1,most=None,seed=0):
        cr,on1,q,N,s.nT,s.nS=setup(kind,C,O,x,c,most); d=len(q); s.d=d; s.a=a; s.x=x; pad=np.diag((-1.)**N); s.ps=(-1.)**N; s.Qp=q; s.N=N
        PAIR={K:[(u,v) for u in range(d) for v in range(d) if q[u]+q[v]==K] for K in range(-8,9)}; s.PAIR={K:p for K,p in PAIR.items() if p}; s.h=[]
        L=(lambda o: o@pad) if a<0 else (lambda o: o); f=1 if a>0 else -1
        for n in tet:
            M=np.tensordot(n,sig,1)@isy; U=half(n) if tr else np.eye(2); P1=M@U.conj(); P2=U.conj().T@M; terms=[]
            for k in range(2):
                for p in range(2):
                    for r in range(2): terms.append((L(cr[2*k+p].T),cr[2*k+r],f*(-t*(1 if k==0 else eta))*U[p,r].conjugate()))
            for p in range(2):
                for r in range(2): terms+=[(L(cr[p]),cr[2+r],P1[p,r]),(L(cr[2+r]),cr[p],-P2[p,r]*a)]
            hh={}
            for K,pr in s.PAIR.items():
                u=np.array([z[0] for z in pr]); v=np.array([z[1] for z in pr]); m=np.zeros((len(pr),)*2,complex)
                for A,B,z in terms: m+=z*A[np.ix_(u,u)]*B[np.ix_(v,v)]
                m=m+m.conj().T; o=np.diag((np.diag(on1)[u]+np.diag(on1)[v])/4.); hh[K]={z:o+z*m for z in (1,-1)}
            s.h.append(hh)
        rng=np.random.default_rng(seed); s.q=[np.array([0,1,1,-1,-1])]*4; s.lam=[np.array([1.,.3,.3,.3,.3])]*4; s.T=[]
        for sd in (1,-1):
            T=rng.normal(size=(5,)*4+(d,))*.02+0j; T[0,0,0,0,0]=1; g=np.indices(T.shape); cc=sd*sum(s.q[l][g[l]] for l in range(4))+q[g[4]]; s.T.append(T*(cc==0))
    def split(s,z,l):
        sd=1 if z==0 else -1; o=[m for m in range(4) if m!=l]; X=np.transpose(s.T[z],o+[l,4]).copy()
        for k,m in enumerate(o): X*=s.lam[m].reshape([-1 if q==k else 1 for q in range(5)])
        sh=X.shape; g=np.indices(sh[:3]).reshape(3,-1); ch=sd*sum(s.q[m][g[k]] for k,m in enumerate(o)); st=np.ones(len(ch),int)
        for k,m in enumerate(o):
            if m<l and s.a<0: st=st*(1-2*(s.q[m][g[k]]%2))
        X=X.reshape(-1,sh[3]*s.d); cls=[]
        for a in (1,-1):
            for c in np.unique(ch):
                r=np.flatnonzero((st==a)&(ch==c))
                if not len(r): continue
                Y=X[r]; col=np.flatnonzero(np.abs(Y).max(0)>0)
                if not len(col): continue
                q,rr=np.linalg.qr(Y[:,col]); good=np.linalg.norm(rr,axis=1)>1e-13; q,rr=q[:,good],rr[good]
                if not rr.shape[0]: continue
                R=np.zeros((rr.shape[0],X.shape[1]),complex); R[:,col]=rr; cls.append((a,int(c),r,q,R.reshape(rr.shape[0],sh[3],s.d)))
        return o,sh,cls
    def bond(s,l,dt=None,D=None,meas=False):
        A=s.split(0,l); B=s.split(1,l); lam=s.lam[l]; blk={}; nrm=e=0.; cnt=np.zeros(4); Q=s.Qp; d=s.d
        for ia,(sa,ca,ra,qa,RA) in enumerate(A[2]):
            for ib,(sb,cb,rb,qb,RB) in enumerate(B[2]):
                K=-ca-cb
                if K not in s.PAIR: continue
                p=s.PAIR[K]; a=[u for u,_ in p]; b=[v for _,v in p]; L=(RA[:,:,a]*lam[None,:,None]).transpose(2,0,1); Rr=RB[:,:,b].transpose(2,1,0); th=np.matmul(L,Rr).transpose(1,2,0); z=sa*sb
                if dt is None:
                    w=(abs(th)**2).sum((0,1)); nrm+=w.sum(); e+=np.vdot(th,th@s.h[l][K][z].T).real; cnt+=np.array([(w*s.N[a]).sum(),(w*s.nT[a]).sum(),(w*s.nS[a]).sum(),0]); continue
                blk[ia,ib]=(th@s.gate(l,dt)[K][z].T,p)
        if dt is None: s.cnt=cnt/nrm; return e/nrm
        got=[]; tot=0.
        for c in range(-14,15):
            rows=[(ia,a) for ia,(sa,ca,*_) in enumerate(A[2]) for a in range(d) if ca+Q[a]==-c]; cols=[(ib,b) for ib,(sb,cb,*_) in enumerate(B[2]) for b in range(d) if cb+Q[b]==c]
            if not rows or not cols: continue
            pr={}; n=0
            for w in rows: pr[w]=n; n+=A[2][w[0]][4].shape[0]
            pc={}; m=0
            for w in cols: pc[w]=m; m+=B[2][w[0]][4].shape[0]
            X=np.zeros((n,m),complex)
            for (ia,ib),(th,p) in blk.items():
                for k,(a,b) in enumerate(p):
                    if (ia,a) in pr and (ib,b) in pc: X[pr[ia,a]:pr[ia,a]+th.shape[0],pc[ib,b]:pc[ib,b]+th.shape[1]]=th[:,:,k]
            tot+=np.vdot(X,X).real; u,w,v=treeq.rsvd(X,D); got+=[(w[k],c,u[:,k],v[k],pr,pc) for k in range(min(len(w),D))]
        got.sort(key=lambda g:-g[0]); got=[g for g in got[:D] if g[0]>1e-9*got[0][0]]; k=len(got); w=np.array([g[0] for g in got]); s.cut=1-(w**2).sum()/tot; s.lam[l]=w/np.linalg.norm(w); s.q[l]=np.array([g[1] for g in got])
        for z,(o,sh,cls) in enumerate((A,B)):
            Y=np.zeros((int(np.prod(sh[:3])),k,d),complex)
            for i,(sa,ca,r,q,R) in enumerate(cls):
                m=np.zeros((R.shape[0],k*d),complex)
                for j,g in enumerate(got):
                    pos=g[4+z]; vec=g[2+z]
                    for f in range(d):
                        if (i,f) in pos: m[:,j*d+f]=vec[pos[i,f]:pos[i,f]+R.shape[0]]
                Y[r]=(q@m).reshape(len(r),k,d)
            Y=Y.reshape(sh[:3]+(k,d))
            for h,m in enumerate(o): Y=Y/s.lam[m].reshape([-1 if f==h else 1 for f in range(5)])
            s.T[z]=np.transpose(Y,np.argsort(o+[l,4]))
    def level(s): e=0; c=0
    def energy(s):
        e=0; c=0
        for l in range(4): e+=s.bond(l); c=c+s.cnt
        s.mean=c/4; return e/2
def solve(a,c,kind,C,O,x,t,eta=1,Ds=(5,13),most=None,tr=1):
    T=NetG(a,c,kind,C,O,x,t,eta,tr,most); r=[]
    for i,D in enumerate(Ds): T.run(D,((.3,12),(.1,12),(.03,12),(.01,8)) if not i else ((.1,5),(.03,10),(.01,10))); r.append(T.energy())
    return r,T
if __name__=="__main__":
    # words: sign between corners a, sign unlike c, kinds of pairs, C, O, price, step, positron's step; D list
    a,c=int(sys.argv[1]),int(sys.argv[2]); kind=sys.argv[3]; C,x,eta=float(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]); Ds=[int(k) for k in sys.argv[7].split(",")]
    for O in sys.argv[8].split(","):
        t0=time.time(); r,T=solve(a,c,kind,C,float(O),x,.75,eta,Ds); print("a %+d c %+d pairs %s C %g O %s x %g eta %+d: %s ends a corner %.4f open pairs %.5f closed %.5f | %.0f s"%(a,c,kind,C,O,x,eta," ".join("D%d %.5f"%z for z in zip(Ds,r)),*T.mean[:3],time.time()-t0),flush=True)
