"""Half unit at each corner, exact on small closed boxes of the net of four ports. One kind. python3 box.py"""
TOL=1e-7
import numpy as np, ctypes, itertools, sys
from scipy.sparse.linalg import LinearOperator, eigsh
lib=ctypes.CDLL('./libbox.so'); P=lambda a:a.ctypes.data_as(ctypes.c_void_p)
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex); isy=np.array([[0,1],[-1,0]],complex)
tet=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)/3**.5
def netbox(cells,shift):   # corners A_c = c, B_c = cells+c ; seam a joins A_c with B_{c+shift[a]}
    return [(c,cells+(c+shift[a])%cells,a) for c in range(cells) for a in range(4)]
class Box:
    def __init__(s,NC,seams,Q,mx=99):
        s.NC=NC; s.seams=seams; NS=len(seams); s.NS=NS
        # spanning tree
        seen={0}; tree=set(); ch=True
        while ch:
            ch=False
            for q,(i,j,a) in enumerate(seams):
                if (i in seen)!=(j in seen): seen|={i,j}; tree.add(q); ch=True
        s.bit=np.full(NS,-1,np.int32); k=0
        for q in range(NS):
            if q not in tree: s.bit[q]=k; k+=1
        s.nb=k; allo=np.arange(1<<(4*NC),dtype=np.int64); e=np.zeros(len(allo),int); p=e.copy()
        for c in range(NC):
            e+=((allo>>(4*c))&1)+((allo>>(4*c+1))&1); p+=((allo>>(4*c+2))&1)+((allo>>(4*c+3))&1)
        ok=(e-p==Q)&(e+p<=mx); s.occ=allo[ok].astype(np.int32); s.look=np.full(len(allo),-1,np.int32); s.look[s.occ]=np.arange(len(s.occ)); s.dim=len(s.occ)*(1<<s.nb)*(1<<NC)
        s.si=np.array([q[0] for q in seams],np.int32); s.sj=np.array([q[1] for q in seams],np.int32)
        s.pm=np.zeros((NS,2,2,2),complex)
        for q,(i,j,a) in enumerate(seams): m=np.tensordot(tet[a],sig,1)@isy; s.pm[q,0]=m; s.pm[q,1]=-m
    def op(s,phi,hands,x,t=.75,tp=None,sg=None):
        U=np.zeros((s.NC,s.NS,2,2,2),complex); phi=np.broadcast_to(phi,(s.NC,s.NS))
        for q,(i,j,a) in enumerate(s.seams):
            for c,o in ((i,1),(j,-1)):       # outward direction seen from the corner
                n=o*tet[a]*hands[c]; f=np.cos(phi[c,q]/2)*np.eye(2)-1j*np.sin(phi[c,q]/2)*np.tensordot(n,sig,1)
                if sg is not None and c==i: f=f*sg[q]
                U[c,q,0]=f; U[c,q,1]=f.conj().T
        tp=t if tp is None else tp; s.U=U
        def f(v):
            v=np.ascontiguousarray(v.ravel(),dtype=complex); w=np.empty_like(v)
            lib.mv(s.NC,s.NS,P(s.si),P(s.sj),P(s.bit),s.nb,ctypes.c_long(len(s.occ)),P(s.occ),P(s.look),P(U),P(s.pm),ctypes.c_double(x),ctypes.c_double(t),ctypes.c_double(tp),P(v),P(w)); return w
        return LinearOperator((s.dim,s.dim),matvec=f,dtype=complex)
    def low(s,*a,k=2,**kw):
        A=s.op(*a,**kw); return np.sort(eigsh(A,k=k,which='SA',tol=TOL,return_eigenvectors=False,ncv=max(16,4*k)))
if __name__=="__main__":
    S=netbox(2,(0,0,1,1)); b=Box(4,S,0,4); print("dim",b.dim)
    A=b.op(1.1,(1,-1,1,1),3.); r=np.random.default_rng(1); u,v=[r.normal(size=b.dim)+1j*r.normal(size=b.dim) for _ in 'ab']; print("hermitian:",abs(np.vdot(u,A@v)-np.conj(np.vdot(v,A@u))))
