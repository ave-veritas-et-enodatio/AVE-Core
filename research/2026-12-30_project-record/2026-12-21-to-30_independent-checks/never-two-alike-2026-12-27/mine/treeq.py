"""Endless tree with four seams a corner, all four ways, tensor network with the charge of each branch kept apart (own code, after ttn2.py). tr 1: end seams in line, as at flat walls; 0: staggered."""
import os; os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
import numpy as np, sys, time
from tree3 import site_ops, num, Ps, rsvd, half, tree_free3, tet, sig, isy
Q=np.array([(k&1)+(k>>1&1)-(k>>2&1)-(k>>3&1) for k in range(16)]); PAIR={K:[(a,b) for a in range(16) for b in range(16) if Q[a]+Q[b]==K] for K in range(-4,5)}
class Net:
    def __init__(s,way,x,t,eta=1,tr=1,seed=0):
        s.a=way[0]; s.x=x; cr=site_ops(way[1],way[2]); pad=np.diag(Ps).astype(float); s.h=[]
        on=x/4*(np.kron(num,np.eye(16))+np.kron(np.eye(16),num))
        for n in tet:
            M=np.tensordot(n,sig,1)@isy; U=half(n) if tr else np.eye(2); L=(lambda O: O@pad) if s.a<0 else (lambda O: O); h=np.zeros((256,256),complex); P1=M@U.conj(); P2=U.conj().T@M
            for k in range(2):
                for p in range(2):
                    for q in range(2): h+=np.kron(L(cr[2*k+p].T),cr[2*k+q])*(1 if s.a>0 else -1)*(-t*(1 if k==0 else eta))*U[p,q].conjugate()
            for p in range(2):
                for q in range(2): h+=P1[p,q]*np.kron(L(cr[p]),cr[2+q])-P2[p,q]*np.kron(L(cr[2+q]),cr[p])*s.a
            h=h+h.conj().T; s.h.append({K:{z:(on+z*h)[np.ix_(*[[16*a+b for a,b in PAIR[K]]]*2)] for z in (1,-1)} for K in PAIR})
        rng=np.random.default_rng(seed); s.q=[np.array([0,1,1,-1,-1])]*4; s.lam=[np.array([1.,.3,.3,.3,.3])]*4; s.T=[]
        for sd in (1,-1):
            T=rng.normal(size=(5,)*4+(16,))*.02+0j; T[0,0,0,0,0]=1; g=np.indices(T.shape); c=sd*sum(s.q[l][g[l]] for l in range(4))+Q[g[4]]; s.T.append(T*(c==0))
    def gate(s,l,dt):
        if (l,dt) not in s.G:
            o={}
            for K,d in s.h[l].items():
                o[K]={}
                for z,m in d.items(): w,V=np.linalg.eigh(m); o[K][z]=(V*np.exp(-dt*w))@V.conj().T
            s.G[l,dt]=o
        return s.G[l,dt]
    G={}
    def split(s,z,l):
        sd=1 if z==0 else -1; o=[m for m in range(4) if m!=l]; X=np.transpose(s.T[z],o+[l,4]).copy()
        for k,m in enumerate(o): X*=s.lam[m].reshape([-1 if q==k else 1 for q in range(5)])
        sh=X.shape; g=np.indices(sh[:3]).reshape(3,-1); ch=sd*sum(s.q[m][g[k]] for k,m in enumerate(o)); st=np.ones(len(ch),int)
        for k,m in enumerate(o):
            if m<l and s.a<0: st=st*(1-2*(s.q[m][g[k]]%2))
        X=X.reshape(-1,sh[3]*16); cls=[]
        for a in (1,-1):
            for c in np.unique(ch):
                r=np.flatnonzero((st==a)&(ch==c))
                if not len(r): continue
                Y=X[r]; col=np.flatnonzero(np.abs(Y).max(0)>0)
                if not len(col): continue
                q,rr=np.linalg.qr(Y[:,col]); good=np.linalg.norm(rr,axis=1)>1e-13; q,rr=q[:,good],rr[good]
                if not rr.shape[0]: continue
                R=np.zeros((rr.shape[0],X.shape[1]),complex); R[:,col]=rr; cls.append((a,int(c),r,q,R.reshape(rr.shape[0],sh[3],16)))
        return o,sh,cls
    def bond(s,l,dt=None,D=None):
        A=s.split(0,l); B=s.split(1,l); lam=s.lam[l]; blk={}; nrm=e=0.
        for ia,(sa,ca,ra,qa,RA) in enumerate(A[2]):
            for ib,(sb,cb,rb,qb,RB) in enumerate(B[2]):
                K=-ca-cb
                if K not in PAIR: continue
                p=PAIR[K]; a=[u for u,_ in p]; b=[v for _,v in p]; L=(RA[:,:,a]*lam[None,:,None]).transpose(2,0,1); Rr=RB[:,:,b].transpose(2,1,0); th=np.matmul(L,Rr).transpose(1,2,0)     # r s p
                z=sa*sb
                if dt is None: nrm+=np.vdot(th,th).real; e+=np.vdot(th,th@s.h[l][K][z].T).real; continue
                blk[ia,ib]=(th@s.gate(l,dt)[K][z].T,p)
        if dt is None: return e/nrm
        # sort into B-side charge
        offA,offB={},{}; got=[]; tot=0.
        for c in range(-12,13):
            rows=[(ia,a) for ia,(sa,ca,*_) in enumerate(A[2]) for a in range(16) if ca+Q[a]==-c]; cols=[(ib,b) for ib,(sb,cb,*_) in enumerate(B[2]) for b in range(16) if cb+Q[b]==c]
            if not rows or not cols: continue
            pr={}; n=0
            for w in rows: pr[w]=n; n+=A[2][w[0]][4].shape[0]
            pc={}; m=0
            for w in cols: pc[w]=m; m+=B[2][w[0]][4].shape[0]
            X=np.zeros((n,m),complex)
            for (ia,ib),(th,p) in blk.items():
                for k,(a,b) in enumerate(p):
                    if (ia,a) in pr and (ib,b) in pc: X[pr[ia,a]:pr[ia,a]+th.shape[0],pc[ib,b]:pc[ib,b]+th.shape[1]]=th[:,:,k]
            tot+=np.vdot(X,X).real; u,w,v=rsvd(X,D); got+=[(w[k],c,u[:,k],v[k],pr,pc) for k in range(min(len(w),D))]
        got.sort(key=lambda g:-g[0]); got=[g for g in got[:D] if g[0]>1e-9*got[0][0]]
        while len(got)>5 and len(got)==D and False: pass
        k=len(got); w=np.array([g[0] for g in got]); s.cut=1-(w**2).sum()/tot; s.lam[l]=w/np.linalg.norm(w); s.q[l]=np.array([g[1] for g in got])
        for z,(o,sh,cls) in enumerate((A,B)):
            Y=np.zeros((int(np.prod(sh[:3])),k,16),complex)
            for i,(sa,ca,r,q,R) in enumerate(cls):
                m=np.zeros((R.shape[0],k*16),complex)
                for j,g in enumerate(got):
                    pos=g[4+z]; vec=g[2+z]
                    for f in range(16):
                        if (i,f) in pos: m[:,j*16+f]=vec[pos[i,f]:pos[i,f]+R.shape[0]]
                Y[r]=(q@m).reshape(len(r),k,16)
            Y=Y.reshape(sh[:3]+(k,16))
            for h,m in enumerate(o): Y=Y/s.lam[m].reshape([-1 if f==h else 1 for f in range(5)])
            s.T[z]=np.transpose(Y,np.argsort(o+[l,4]))
    def energy(s): return sum(s.bond(l) for l in range(4))/2
    def run(s,D,steps):
        s.G={}
        for dt,n in steps:
            for _ in range(n):
                for l in range(4): s.bond(l,dt/s.x,D)
        return s.energy()
if __name__=="__main__":
    x,t=float(sys.argv[1]),float(sys.argv[2]); Ds=[int(k) for k in sys.argv[3].split(",")]; tr=int(sys.argv[4]); jobs=sys.argv[5:]
    for w in jobs:
        way=tuple(-1 if ch=="m" else 1 for ch in w[:3]); eta=1 if w[3]=="+" else -1; T=Net(way,x,t,eta,tr); t0=time.time(); out=[]
        for i,D in enumerate(Ds):
            T.run(D,((.3,15),(.1,15),(.03,15),(.01,10)) if not i else ((.1,6),(.03,12),(.01,14),(.003,8))); out.append("D %d %.5f (cut %.1e, charges %s)"%(len(T.lam[0]),T.energy(),T.cut,{int(c):int((T.q[0]==c).sum()) for c in np.unique(T.q[0])})); print("tree x %g t %g %s %s tr %d: %s | %.0f s"%(x,t,w[:3].replace("m","-").replace("p","+"),w[3],tr,out[-1],time.time()-t0),flush=True)
        if way==(-1,-1,-1): print("     exact %.5f"%tree_free3(x,t,eta,tr=tr),flush=True)
