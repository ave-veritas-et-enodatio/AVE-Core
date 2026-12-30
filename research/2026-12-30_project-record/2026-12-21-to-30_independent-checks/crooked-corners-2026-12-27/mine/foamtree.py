"""Light electron on the open (loopless) copy of a foam without order: tensor network with one tensor for each corner, bond by bond (simple update), for all ways; exact for exclusion by cavity equations (own code after treeq.py).
Signs for a minus between corners: at the first corner of a seam the legs before it, at the second one the legs after it (planar order), checked against the exact number.
usage: foamtree.py kind voxels seed law price(m=mean longest wave times) D,D ways..."""
import os; os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
import sys, time, numpy as np
sys.path.insert(0,'/home/user/audit36/mine')
from tree3 import site_ops, num, Ps, rsvd, tet, sig, isy
from foams import net, longest
Q=np.array([(k&1)+(k>>1&1)-(k>>2&1)-(k>>3&1) for k in range(16)]); PAIR={K:[(a,b) for a in range(16) for b in range(16) if Q[a]+Q[b]==K] for K in range(-4,5)}
class FT:
    def __init__(s,F,way,x,eta,seed=0):
        """eta: one number or one for each seam; x: one number or one for each corner"""
        s.a=way[0]; N=F["N"]; M=len(F["a"]); s.N,s.M=N,M; s.x=np.broadcast_to(x,(N,)).astype(float); eta=np.broadcast_to(eta,(M,)); cr=site_ops(way[1],way[2]); pad=np.diag(Ps).astype(float); s.h=[]
        s.A,s.B=F["a"],F["b"]; s.leg=np.zeros((M,2),int)
        for c in range(N):
            for l in range(4):
                e=F["seam"][c,l]; s.leg[e,0 if F["sign"][c,l]>0 else 1]=l
        L=(lambda O: O@pad) if s.a<0 else (lambda O: O); n1,n2=np.kron(num,np.eye(16)),np.kron(np.eye(16),num)
        for e in range(M):
            g,t=F["g"][e],F["t"][e]; Mm=g*np.tensordot(F["n"][e],sig,1)@isy; h=np.zeros((256,256),complex); on=(s.x[s.A[e]]*n1+s.x[s.B[e]]*n2)/4
            for m in range(4): h+=np.kron(L(cr[m].T),cr[m])*(1 if s.a>0 else -1)*(-t*(1 if m<2 else eta[e]))
            for p in range(2):
                for q in range(2): h+=Mm[p,q]*np.kron(L(cr[p]),cr[2+q])-Mm[p,q]*np.kron(L(cr[2+q]),cr[p])*s.a
            h=h+h.conj().T; s.h.append({K:{z:(on+z*h)[np.ix_(*[[16*a+b for a,b in PAIR[K]]]*2)] for z in (1,-1)} for K in PAIR})
        rng=np.random.default_rng(seed); s.q=[np.array([0,1,1,-1,-1])]*M; s.lam=[np.array([1.,.3,.3,.3,.3])]*M; s.T=[]; s.at=F["seam"]; s.sd=np.where(F["sign"]>0,1,-1)
        for c in range(N):
            T=rng.normal(size=(5,)*4+(16,))*.02+0j; T[0,0,0,0,0]=1; g=np.indices(T.shape); ch=sum(s.sd[c,l]*s.q[s.at[c,l]][g[l]] for l in range(4))+Q[g[4]]; s.T.append(T*(ch==0))
        s.G={}
    def gate(s,e,dt):
        if (e,dt) not in s.G:
            o={}
            for K,d in s.h[e].items():
                o[K]={}
                for z,m in d.items(): w,V=np.linalg.eigh(m); o[K][z]=(V*np.exp(-dt*w))@V.conj().T
            s.G[e,dt]=o
        return s.G[e,dt]
    def split(s,c,l,first):
        o=[m for m in range(4) if m!=l]; X=np.transpose(s.T[c],o+[l,4]).copy(); se=s.at[c]
        for k,m in enumerate(o): X*=s.lam[se[m]].reshape([-1 if q==k else 1 for q in range(5)])
        sh=X.shape; g=np.indices(sh[:3]).reshape(3,-1); ch=sum(s.sd[c,m]*s.q[se[m]][g[k]] for k,m in enumerate(o)); st=np.ones(len(ch),int)
        for k,m in enumerate(o):
            if s.a<0 and (m<l if first else m>l): st=st*(1-2*(s.q[se[m]][g[k]]%2))
        X=X.reshape(-1,sh[3]*16); cls=[]
        for a in (1,-1):
            for v in np.unique(ch):
                r=np.flatnonzero((st==a)&(ch==v))
                if not len(r): continue
                Y=X[r]; col=np.flatnonzero(np.abs(Y).max(0)>0)
                if not len(col): continue
                q,rr=np.linalg.qr(Y[:,col]); good=np.linalg.norm(rr,axis=1)>1e-13; q,rr=q[:,good],rr[good]
                if not rr.shape[0]: continue
                R=np.zeros((rr.shape[0],X.shape[1]),complex); R[:,col]=rr; cls.append((a,int(v),r,q,R.reshape(rr.shape[0],sh[3],16)))
        return o,sh,cls
    def bond(s,e,dt=None,D=None):
        cA,cB=s.A[e],s.B[e]; A=s.split(cA,s.leg[e,0],True); B=s.split(cB,s.leg[e,1],False); lam=s.lam[e]; blk={}; nrm=en=0.
        for ia,(sa,ca,ra,qa,RA) in enumerate(A[2]):
            for ib,(sb,cb,rb,qb,RB) in enumerate(B[2]):
                K=-ca-cb
                if K not in PAIR: continue
                p=PAIR[K]; a=[u for u,_ in p]; b=[v for _,v in p]; L=(RA[:,:,a]*lam[None,:,None]).transpose(2,0,1); Rr=RB[:,:,b].transpose(2,1,0); th=np.matmul(L,Rr).transpose(1,2,0); z=sa*sb
                if dt is None: nrm+=np.vdot(th,th).real; en+=np.vdot(th,th@s.h[e][K][z].T).real; continue
                blk[ia,ib]=(th@s.gate(e,dt)[K][z].T,p)
        if dt is None: return en/nrm
        got=[]; tot=0.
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
        k=len(got); w=np.array([g[0] for g in got]); s.cut=1-(w**2).sum()/tot; s.lam[e]=w/np.linalg.norm(w); s.q[e]=np.array([g[1] for g in got])
        for z,(c,l,(o,sh,cls)) in enumerate(((cA,s.leg[e,0],A),(cB,s.leg[e,1],B))):
            Y=np.zeros((int(np.prod(sh[:3])),k,16),complex)
            for i,(sa,ca,r,q,R) in enumerate(cls):
                m=np.zeros((R.shape[0],k*16),complex)
                for j,g in enumerate(got):
                    pos=g[4+z]; vec=g[2+z]
                    for f in range(16):
                        if (i,f) in pos: m[:,j*16+f]=vec[pos[i,f]:pos[i,f]+R.shape[0]]
                Y[r]=(q@m).reshape(len(r),k,16)
            Y=Y.reshape(sh[:3]+(k,16))
            for h,m in enumerate(o): Y=Y/s.lam[s.at[c][m]].reshape([-1 if f==h else 1 for f in range(5)])
            s.T[c]=np.transpose(Y,np.argsort(o+[l,4]))
    def energy(s): return sum(s.bond(e) for e in range(s.M))/s.N
    def run(s,D,steps,rng=np.random.default_rng(3)):
        s.G={}; X=s.x.mean()
        for dt,n in steps:
            for _ in range(n):
                for e in rng.permutation(s.M): s.bond(e,dt/X,D)
        return s.energy()
def exact(F,x,eta=1,nw=48,tol=1e-11):
    """exclusion on the open copy: cavity equations on the foam's own graph, one 4 by 4 block for each way along each seam"""
    N,M=F["N"],len(F["a"]); x=np.broadcast_to(x,(N,)).astype(float); eta=np.broadcast_to(eta,(M,)); X=x.mean(); y,w=np.polynomial.legendre.leggauss(nw); om=2*X*np.tan(np.pi/4*(y+1)); dw=2*X*np.pi/4*w/np.cos(np.pi/4*(y+1))**2
    H0=np.zeros((N,4,4),complex); H0[:,[0,1],[0,1]]=x[:,None]; H0[:,[2,3],[2,3]]=-x[:,None]; V=np.zeros((M,4,4),complex)                      # V[e]: row corner a, column corner b
    for e in range(M):
        Mm=F["g"][e]*np.tensordot(F["n"][e],sig,1)@isy; V[e,:2,:2]=-F["t"][e]*np.eye(2); V[e,2:,2:]=eta[e]*F["t"][e]*np.eye(2); V[e,:2,2:]=Mm; V[e,2:,:2]=(-Mm).conj().T
    src=np.concatenate([F["b"],F["a"]]); dst=np.concatenate([F["a"],F["b"]]); W=np.concatenate([V,V.conj().transpose(0,2,1)]); rev=np.concatenate([np.arange(M,2*M),np.arange(M)]); Wh=W.conj().transpose(0,2,1); E=0.   # message src -> dst
    for o,d in zip(om,dw):
        z=1j*o*np.eye(4); g=np.linalg.inv(z-H0)[src]
        for it in range(2000):
            S=W@g@Wh; tot=np.zeros((N,4,4),complex); np.add.at(tot,dst,S); new=np.linalg.inv(z-H0[src]-tot[src]+S[rev]); err=np.abs(new-g).max(); g=(g+new)/2
            if err<tol: break
        S=W@g@Wh; tot=np.zeros((N,4,4),complex); np.add.at(tot,dst,S); GA=np.linalg.inv(z-H0-tot); E+=d/np.pi*(np.einsum("cij,cji->",H0,GA).real+np.einsum("cij,cji->",tot,GA).real)
    return (E+2*x.sum())/N
if __name__=="__main__":
    kind,vox,seed,law=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); f=float(sys.argv[5]); Ds=[int(k) for k in sys.argv[6].split(",")]; F=net(kind,vox,seed,law); x=f*longest(F)
    if len(sys.argv)>8 and sys.argv[8]=="own": e0=np.zeros(F["N"]); np.add.at(e0,F["a"],F["t"]*np.sqrt(F["room"][F["b"]]/F["room"][F["a"]])); np.add.at(e0,F["b"],F["t"]*np.sqrt(F["room"][F["a"]]/F["room"][F["b"]])); x=f*e0
    print(kind,vox,"voxels",F["N"],"corners law",law,"price mean %.4f"%np.mean(x),flush=True); t0=time.time(); ex=exact(F,x); print("  exclusion exact, alike %.5f, other sign %.5f"%(ex,exact(F,x,-1)),"%.0f s"%(time.time()-t0),flush=True)
    for w in sys.argv[7].split(","):
        way=tuple(-1 if ch=="m" else 1 for ch in w[:3]); eta=1 if w[3]=="+" else -1; T=FT(F,way,x,eta); t0=time.time()
        for i,D in enumerate(Ds):
            T.run(D,((.3,8),(.1,12),(.03,12),(.01,6)) if not i else ((.1,5),(.03,8),(.01,8))); print("  way",w,"D",D,"%.5f"%T.energy(),"%.0f s"%(time.time()-t0),flush=True)
