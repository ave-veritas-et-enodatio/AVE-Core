"""Endless tree with four branches (two sorts of corners, A and B, the four seams at tetrahedral angles, as in the net of four ports but without its rings).
Lowest state by letting imaginary time run on a tensor network; exact on a tree but for the bond size D. Minus between ends at different corners (a = -1): an operator over
seam l takes the parity of the branches 0..l-1 at both of its corners (my own derivation, checked against free fermions)."""
import os; os.environ.setdefault("OPENBLAS_NUM_THREADS","2")
import numpy as np, sys, time
from ed import sig, isy, tet, WAYS
def site_ops(b,c):
    ops=[]
    for m in range(4):
        O=np.zeros((16,16))
        for s in range(16):
            if s>>m&1: continue
            x=sum((s>>k&1) for k in range(m) if (b if (k<2)==(m<2) else c)<0); O[s|1<<m,s]=(-1)**x
        ops.append(O)
    return ops                                             # creators
num=np.diag([bin(s).count("1") for s in range(16)]).astype(float); Ps=np.array([(-1)**bin(s).count("1") for s in range(16)])
RNG=np.random.default_rng(7)
def rsvd(M,k,extra=12):
    if min(M.shape)<=3*(k+extra): return np.linalg.svd(M,full_matrices=False)
    Y=M@(RNG.normal(size=(M.shape[1],k+extra)))
    for _ in range(2): Y,_=np.linalg.qr(Y); Y=M@(M.conj().T@Y)
    Q,_=np.linalg.qr(Y); u,w,v=np.linalg.svd(Q.conj().T@M,full_matrices=False); return Q@u,w,v
class Tree:
    def __init__(s,way,x,t,eta=1,room=0,dirs=tet,seed=0,D=8):
        s.a=way[0]; cr=site_ops(way[1],way[2]); s.D=D; s.x=x; s.drop=1e-5
        keep=[k for k in range(16) if not room or bin(k).count("1")<=room]; s.keep=keep; s.d=len(keep); s.ps=Ps[keep]; sub=np.ix_(keep,keep); cr=[c[sub] for c in cr]; s.num=num[sub]; pad=np.diag(s.ps).astype(float)
        s.odd=[]
        for n in dirs:
            M=np.tensordot(n,sig,1)@isy; L=(lambda O: O@pad) if s.a<0 else (lambda O: O)      # A stands left of B
            h=np.zeros((s.d**2,)*2,complex)
            for m in range(4): h+=np.kron(L(cr[m].T),cr[m])*(1 if s.a>0 else -1)*(-t*(1 if m<2 else eta))     # kill at A, make at B: c+_B c_A = - c_A c+_B
            for p in (0,1):
                for q in (0,1):
                    h+=M[p,q]*np.kron(L(cr[p]),cr[2+q]); h+=-M[p,q]*np.kron(L(cr[2+q]),cr[p])*s.a          # e+_B p+_A = a p+_A e+_B
            s.odd.append(h+h.conj().T)
        s.on=x/4*(np.kron(s.num,np.eye(s.d))+np.kron(np.eye(s.d),s.num))
        rng=np.random.default_rng(seed); s.par=[np.array([1,-1]) for _ in range(4)]; s.lam=[np.array([1.,.3]) for _ in range(4)]
        def T():
            t=np.zeros((2,)*4+(s.d,),complex); t[0,0,0,0,0]=1; t+=.1*rng.normal(size=t.shape); return t*s.mask()
        s.T=[T(),T()]
    def mask(s): 
        p=s.par; return (np.einsum("a,b,c,d,e->abcde",*p,s.ps)>0)
    def gates(s,l,dt):
        """exp(-dt h) split in the part even and odd in the strings"""
        w,V=np.linalg.eigh(s.on+s.odd[l]); g1=(V*np.exp(-dt*w))@V.conj().T; w,V=np.linalg.eigh(s.on-s.odd[l]); g2=(V*np.exp(-dt*w))@V.conj().T
        return ((g1+g2)/2).astype(np.complex64),((g1-g2)/2).astype(np.complex64)
    def split(s,T,l):
        """T with the weights of the other legs, as Q R by classes (string sign, parity of the other legs)"""
        o=[m for m in range(4) if m!=l]; X=np.transpose(T,o+[l,4]).copy()
        for k,m in enumerate(o): X*=s.lam[m].reshape([-1 if q==k else 1 for q in range(5)])
        sh=X.shape; st=np.ones(sh[:3]); pr=np.ones(sh[:3])
        for k,m in enumerate(o):
            v=s.par[m].reshape([-1 if q==k else 1 for q in range(3)]); pr=pr*v
            if m<l: st=st*v
        X=X.reshape(-1,sh[3]*sh[4]); norm=np.linalg.norm(X*np.repeat(s.lam[l],sh[4])); st=st.ravel(); pr=pr.ravel(); Q=[];R=[];S=[];Pp=[]
        for a in (1,-1):
            for b in (1,-1):
                r=np.flatnonzero((st==a)&(pr==b)); 
                if not len(r): continue
                q,rr=np.linalg.qr(X[r]); lw=np.repeat(s.lam[l],sh[4]); uu,ww,vv=np.linalg.svd(rr*lw,full_matrices=False); good=ww>s.drop*norm; q,rr=q@uu[:,good],uu[:,good].conj().T@rr
                full=np.zeros((X.shape[0],q.shape[1]),complex); full[r]=q; Q.append(full); R.append(rr); S+=[a]*q.shape[1]; Pp+=[b]*q.shape[1]
        return o,sh,np.hstack(Q),np.vstack(R).reshape(-1,sh[3],sh[4]),np.array(S),np.array(Pp)
    def bond(s,l,G=None):
        """apply gate parts on bond l and cut to D; or, without a gate, the energy of the bond"""
        oA,shA,QA,RA,SA,PA=s.split(s.T[0],l); oB,shB,QB,RB,SB,PB=s.split(s.T[1],l)
        th=np.tensordot(RA*s.lam[l][None,:,None],RB,((1,),(1,))).astype(np.complex64); d=s.d; X=th.transpose(0,2,1,3).reshape(-1,d*d); ss=(np.outer(SA,SB) if s.a<0 else np.ones((len(SA),len(SB)))).reshape(-1,1)
        if G is None:
            X=X.astype(complex); nrm=np.vdot(X,X).real; return (np.vdot(X,X@s.on.T).real+np.vdot(X,ss*(X@s.odd[l].T)).real)/nrm
        X=X.astype(np.complex64); X=X@G[0].T+ss.astype(np.float32)*(X@G[1].T); X=X.reshape(len(SA),len(SB),d,d).transpose(0,2,1,3); sides=[np.outer(p,s.ps).ravel() for p in (PA,PB)]; X=X.reshape(len(SA)*d,len(SB)*d)
        got=[]
        for a in (1,-1):
            i,j=np.flatnonzero(sides[0]==a),np.flatnonzero(sides[1]==a); u,w,v=rsvd(X[np.ix_(i,j)],s.D)
            for k in range(min(len(w),s.D)): got.append((w[k],a,i,j,u[:,k],v[k]))
        got.sort(key=lambda g:-g[0]); tot=np.vdot(X,X).real; got=[g for g in got[:s.D] if g[0]>1e-5*got[0][0]]; k=len(got); w=np.array([g[0] for g in got]); s.cut=1-(w**2).sum()/tot
        U=np.zeros((X.shape[0],k),complex); W=np.zeros((k,X.shape[1]),complex)
        for q,g in enumerate(got): U[g[2],q]=g[4]; W[q,g[3]]=g[5]
        s.lam[l]=w/np.linalg.norm(w); s.par[l]=np.array([g[1] for g in got])
        U=U.reshape(len(SA),d,k); W=W.reshape(k,len(SB),d)
        for z,(o,sh,Q,M) in enumerate(((oA,shA,QA,U.transpose(0,2,1)),(oB,shB,QB,W.transpose(1,0,2)))):
            Y=np.tensordot(Q,M,(1,0)).reshape(sh[:3]+(k,d))
            for q,m in enumerate(o): Y=Y/s.lam[m].reshape([-1 if h==q else 1 for h in range(5)])
            s.T[z]=np.transpose(Y,np.argsort(o+[l,4]))
    def energy(s): return sum(s.bond(l) for l in range(4))/2          # a corner
    def run(s,steps=((.3,25),(.1,25),(.03,40),(.01,60),(.002,40)),say=False):
        for dt,n in steps:
            dt=dt/s.x
            G=[s.gates(l,dt) for l in range(4)]
            for _ in range(n):
                for l in range(4): s.bond(l,G[l])
            if say: print("     dt",dt,"E %.6f"%s.energy(),"cut %.1e"%s.cut,flush=True)
        return s.energy()
def tree_free(x,t,eta=1,dirs=tet,nw=60):
    """exclusion on the endless tree, exact: recursion for the branch's answer, sum over imaginary frequencies"""
    y,w=np.polynomial.legendre.leggauss(nw); om=2*x*np.tan(np.pi/4*(y+1)); dw=2*x*np.pi/4*w/np.cos(np.pi/4*(y+1))**2
    n=len(dirs); H0=np.diag([x,x,-x,-x]).astype(complex); V=[]
    for v in dirs:
        M=np.tensordot(np.array(v),sig,1)@isy; h=np.zeros((4,4),complex); h[:2,:2]=-t*np.eye(2); h[2:,2:]=eta*t*np.eye(2); h[:2,2:]=M; h[2:,:2]=(-M).conj().T          # from B to A: psi_A+ V psi_B
        V.append(h)
    # energy = sum of filled levels + trace part; a corner: (1/2)[ - integral dw/2pi tr log-like ] -> use E = d/ds trick: E = <H>: on-site + half of bonds
    E=0.
    for o,d in zip(om,dw):
        z=1j*o*np.eye(4)
        gA=[np.linalg.inv(z-H0)]*n; gB=gA[:]
        for _ in range(400):
            nA=[np.linalg.inv(z-H0-sum(V[m]@gB[m]@V[m].conj().T for m in range(n) if m!=l)) for l in range(n)]
            nB=[np.linalg.inv(z-H0-sum(V[m].conj().T@gA[m]@V[m] for m in range(n) if m!=l)) for l in range(n)]
            e=max(abs(nA[l]-gA[l]).max() for l in range(n)); gA=[(p+q)/2 for p,q in zip(gA,nA)]; gB=[(p+q)/2 for p,q in zip(gB,nB)]
            if e<1e-13: break
        GA=np.linalg.inv(z-H0-sum(V[m]@gB[m]@V[m].conj().T for m in range(n)))
        bonds=sum(np.trace(V[l]@gB[l]@V[l].conj().T@GA) for l in range(n))          # tr V G_BA, once a bond
        # density matrix = 1/2 + int dw/(2 pi) G(iw) over -inf..inf ; G(-iw)=G(iw)^+ -> real part twice
        E+=d/np.pi*(np.trace(H0@GA).real+bonds.real)                      # bond terms counted 2 x (1/2 a corner)
    return E+2*x      # sum over filled (1/2 of the trace: tr H0/2 = 0) + positrons' constant 2x
if __name__=="__main__":
    x,t,D=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]); print("free on the tree",tree_free(x,t),tree_free(x,t,-1))
    T=Tree((-1,-1,-1),x,t,1,D=D); t0=time.time(); print("network D",D,T.run(say=True),"%.0f s"%(time.time()-t0))
