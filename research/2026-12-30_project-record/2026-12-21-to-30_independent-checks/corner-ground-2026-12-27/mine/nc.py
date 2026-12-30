"""New corners (157i): plain body at each corner, being wound up costs T. Exact on small closed pieces, one kind."""
import numpy as np, ctypes, itertools, sys
from scipy.sparse.linalg import LinearOperator, eigsh
lib=ctypes.CDLL('/home/user/audit34/mine/libnc.so'); P=lambda a:a.ctypes.data_as(ctypes.c_void_p)
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex); isy=np.array([[0,1],[-1,0]],complex)
tet=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)/3**.5
def turn(n,phi=2*np.pi/3): return np.cos(phi/2)*np.eye(2)-1j*np.sin(phi/2)*np.tensordot(n,sig,1)
def corner_table(tips):
    """places of the body by lit pattern L and sign: R = s R0(L); eps[a][L]: crossing seam a from pattern L; f[L] = cos(theta/2) at s=+"""
    q=[turn(n) for n in tips]; R0=[]
    for L in range(16):
        R=np.eye(2,dtype=complex); k=0
        for a in range(4):
            if L>>a&1: R=(q[a] if k%2==0 else q[a].conj().T)@R; k+=1
        R0.append(R)
    eps=np.zeros((4,16),np.int8)
    for a in range(4):
        for L in range(16):
            odd=bin(L).count('1')&1; R=(q[a].conj().T if odd else q[a])@R0[L]; z=np.trace(R0[L^(1<<a)].conj().T@R).real/2; assert abs(abs(z)-1)<1e-9,(a,L,z); eps[a,L]=round(z)
    return eps,np.array([np.trace(R).real/2 for R in R0])
def cost(T,law):
    """V(s,L)=a+b s"""
    def V(c): return T*(1-c)/2 if law=='cos' else T*(2*np.arccos(np.clip(c,-1,1))/(2*np.pi))**2
    return lambda f:((V(f)+V(-f))/2,(V(f)-V(-f))/2)
class Piece:
    def __init__(s,NC,seams,tips,pairdir,Q=0,mx=99,phase=None):
        """seams: (i,j); tips[c][k]: outward direction at corner c of its k-th seam; slot (i-slot,j-slot) given in seams as (i,j,ai,aj); pairdir[e]: 2x2 matrix for e at i,p at j; and the one for e at j, p at i"""
        s.NC=NC; s.NS=len(seams); s.seams=seams; seen={0}; tree=set(); ch=True
        while ch:
            ch=False
            for q,(i,j,ai,aj) in enumerate(seams):
                if (i in seen)!=(j in seen): seen|={i,j}; tree.add(q); ch=True
        s.bit=np.full(s.NS,-1,np.int32); k=0
        for q in range(s.NS):
            if q not in tree: s.bit[q]=k; k+=1
        s.nb=k; s.seamof=np.zeros((NC,4),np.int32)
        for q,(i,j,ai,aj) in enumerate(seams): s.seamof[i,ai]=q; s.seamof[j,aj]=q
        # lit configs: solve parity for tree seams
        inc=np.zeros((NC,s.NS),int)
        for q,(i,j,_,_) in enumerate(seams): inc[i,q]+=1; inc[j,q]+=1
        lit=np.zeros((1<<NC,1<<k),np.uint32); tr=sorted(tree)
        def solve(par,base):
            need=[(par>>c&1)^(sum(base>>q&1 for q in range(s.NS) if inc[c,q])&1) for c in range(NC)]; x=base; left=set(tr); need=need[:]
            while left:
                for c in range(NC):
                    l=[q for q in left if inc[c,q]]
                    if len(l)==1:
                        q=l[0]; 
                        if need[c]:
                            x|=1<<q; i,j=seams[q][:2]; need[i]^=1; need[j]^=1
                        left.discard(q)
            assert not any(need); return x
        nt=[q for q in range(s.NS) if q not in tree]
        for par in range(1<<NC):
            if bin(par).count('1')&1: continue
            for n in range(1<<k): lit[par,n]=solve(par,sum(1<<nt[b] for b in range(k) if n>>b&1))
        s.lit=lit
        allo=np.arange(1<<(4*NC),dtype=np.int64); e=np.zeros(len(allo),np.int16); p=e.copy()
        for c in range(NC):
            e+=((allo>>(4*c))&1).astype(np.int16)+((allo>>(4*c+1))&1).astype(np.int16); p+=((allo>>(4*c+2))&1).astype(np.int16)+((allo>>(4*c+3))&1).astype(np.int16)
        ok=(e-p==Q)&(e+p<=mx); s.occ=allo[ok].astype(np.int32); s.look=np.full(len(allo),-1,np.int32); s.look[s.occ]=np.arange(len(s.occ)); s.nocc=(e+p)[ok]
        s.shape=(len(s.occ),1<<s.nb,1<<NC); s.dim=int(np.prod(s.shape)); s.si=np.array([q[0] for q in seams],np.int32); s.sj=np.array([q[1] for q in seams],np.int32); s.ai=np.array([q[2] for q in seams],np.int32); s.aj=np.array([q[3] for q in seams],np.int32)
        s.eps=np.zeros((NC,4,16),np.int8); s.f=np.zeros((NC,16))
        for c in range(NC): s.eps[c],s.f[c]=corner_table(tips[c])
        s.pm=np.array(pairdir,complex); s.ph=np.ones(s.NS,complex) if phase is None else np.array(phase,complex)
    def op(s,T,x,law='cos',t=.75,tp=None):
        a,b=cost(T,law)(s.f); a=np.ascontiguousarray(a); b=np.ascontiguousarray(b); tp=t if tp is None else tp; s.hold=(a,b)
        def g(v):
            v=np.ascontiguousarray(np.asarray(v).ravel(),dtype=complex); w=np.empty_like(v)
            lib.mv(s.NC,s.NS,P(s.si),P(s.sj),P(s.ai),P(s.aj),P(s.bit),s.nb,ctypes.c_long(len(s.occ)),P(s.occ),P(s.look),P(s.lit),None,P(s.eps),P(s.seamof),P(a),P(b),P(s.pm),P(s.ph),ctypes.c_double(x),ctypes.c_double(t),ctypes.c_double(tp),P(v),P(w)); return w
        return LinearOperator((s.dim,s.dim),matvec=g,dtype=complex)
    def low(s,T,x,law='cos',k=1,F=None,v0=None,tol=1e-6,**kw):
        A=s.op(T,x,law,**kw); rng=np.random.default_rng(3)
        if v0 is None:
            v0=(rng.normal(size=s.shape)+1j*rng.normal(size=s.shape))*np.exp(-.7*s.nocc)[:,None,None]
            if F is not None: m=np.zeros(1<<s.NC); m[F]=1; v0=v0*m
        w,v=eigsh(A,k=k,which='SA',tol=tol,v0=v0.ravel(),ncv=max(16,3*k)); o=np.argsort(w); return w[o],v[:,o]
    def share(s,v):
        """share of the plain sort at each corner"""
        p=(abs(v.reshape(s.shape))**2).sum((0,1)); h=np.arange(1<<s.NC); return np.array([p[(h>>c&1)==0].sum() for c in range(s.NC)])
def ports(cells,shift):
    S=[(c,cells+(c+shift[a])%cells,a,a) for c in range(cells) for a in range(4)]; tips=[tet]*cells+[-tet]*cells; m=[np.tensordot(tet[a],sig,1)@isy for a in range(4)]
    return 2*cells,S,tips,[[m[q[2]],-m[q[2]]] for q in S]
if __name__=="__main__":
    eps,f=corner_table(tet); print("eps",eps.tolist()); print("cos(theta/2) by lit pattern",f.round(3).tolist())
    b=Piece(*ports(2,(0,0,1,1)),Q=0,mx=4); print("dim",b.dim)
    A=b.op(.3,3.); r=np.random.default_rng(1); u,v=[r.normal(size=b.dim)+1j*r.normal(size=b.dim) for _ in 'ab']; print("hermitian",abs(np.vdot(u,A@v)-np.conj(np.vdot(v,A@u)))/abs(np.vdot(u,A@v)))
    print("all right, T=0:",b.low(0,3.,F=15)[0],"(half unit box had -5.70150)   all plain:",b.low(0,3.,F=0)[0])
