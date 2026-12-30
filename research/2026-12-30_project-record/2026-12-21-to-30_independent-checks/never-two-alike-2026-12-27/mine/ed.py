"""Own code. Corners with four sorts of ends (e up, e down, p up, p down), ways to count (a,b,c), eta = sign of the positron's step against the electron's.
H = x N + sum over seams u_l [ -t (e steps + eta p steps) + pairs ], lit seams follow from the count, ring signs u_l fixed."""
import numpy as np, itertools, scipy.sparse as sp, scipy.sparse.linalg as sla
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex); isy=np.array([[0,1],[-1,0]],complex)
def basis(N,Q=0,room=None):
    st=np.arange(16**N,dtype=np.int64); e=np.zeros(len(st),int); p=e.copy(); ok=np.ones(len(st),bool)
    for i in range(N):
        n=(st>>(4*i))&15; c=np.zeros(len(st),int)
        for m in range(4): c+=(n>>m)&1
        e+=((n>>0)&1)+((n>>1)&1); p+=((n>>2)&1)+((n>>3)&1)
        if room: ok&=c<=room
    return st[ok&(e-p==Q)]
class Way:
    def __init__(s,N,a,b,c,eta=1,Q=0,room=None):
        s.N,s.a,s.b,s.c,s.eta=N,a,b,c,eta; s.st=basis(N,Q,room); s.D=len(s.st)
        s.num=sum(((s.st>>k)&1) for k in range(4*N)).astype(float); s.room=room
    def sgn(s,st,i,m):
        """sign that an operator on mode m of corner i meets: modes before it at the corner (b, c), all modes of corners before (a)."""
        x=np.zeros(len(st),int)
        for k in range(m):
            same=(k<2)==(m<2); f=s.b if same else s.c
            if f<0: x+=(st>>(4*i+k))&1
        if s.a<0:
            low=st&((1<<(4*i))-1)
            for k in range(4*i): x+=(low>>k)&1
        return 1-2*(x&1)
    def term(s,ops,amp):
        """ops: list (corner, mode, +1 create/-1 kill) applied right to left"""
        st=s.st.copy(); idx=np.arange(s.D); v=np.full(s.D,amp,complex)
        for i,m,d in reversed(ops):
            b=(st>>(4*i+m))&1; ok=(b==0) if d>0 else (b==1); st,idx,v=st[ok],idx[ok],v[ok]; v=v*s.sgn(st,i,m); st=st^(1<<(4*i+m))
        j=np.searchsorted(s.st,st); ok=j<s.D; ok[ok]&=s.st[j[ok]]==st[ok]
        return sp.csr_matrix((v[ok],(j[ok],idx[ok])),shape=(s.D,s.D))
    def seam(s,i,j,n,t):
        n=np.array(n,float); M=np.tensordot(n,sig,1)@isy; K=sp.csr_matrix((s.D,s.D),dtype=complex)
        for m in range(4): K=K+s.term([(j,m,1),(i,m,-1)],-t*(1 if m<2 else s.eta))
        for x in (0,1):
            for y in (0,1):
                if abs(M[x,y])>1e-14:
                    K=K+s.term([(i,x,1),(j,2+y,1)],M[x,y]); K=K+s.term([(j,x,1),(i,2+y,1)],-M[x,y])
        return K+K.getH()
def low(H,k=1,**kw):
    if H.shape[0]<1500: return np.linalg.eigvalsh(H.toarray())[:k]
    return np.sort(sla.eigsh(H,k=k,which="SA",return_eigenvectors=False,**kw))
WAYS=[(a,b,c) for a in (-1,1) for b in (-1,1) for c in (-1,1)]
tet=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3)
