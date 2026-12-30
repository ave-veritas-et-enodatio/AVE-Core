"""Two or more ALIKE at one corner allowed, flicker on, closed boxes of the net of four ports, 120 degrees. The half units are used up: ends at different corners and unlike ends change sign, ALIKE ends at one corner share
(and may be there together, cost U a couple), each seam a fixed sign. States with at most M electrons and M' positrons. python3 alike_box.py cells M price U mode..."""
import numpy as np, itertools, scipy.sparse as sp, sys
from scipy.sparse.linalg import eigsh
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex); isy=np.array([[0,1],[-1,0]],complex)
tet=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)/3**.5
def multis(m,k,cap):
    out=[]
    def rec(q,left,cur):
        if q==m:
            if left==0: out.append(tuple(cur))
            return
        for n in range(min(left,cap)+1): rec(q+1,left-n,cur+[n])
    rec(0,k,[]); return np.array(out,np.int8).reshape(-1,m)
class Box:
    # mode number: corner*4 + (eu ed pu pd)
    def __init__(s,NC,seams,Q,M,cap):
        em=[c*4+q for c in range(NC) for q in (0,1)]; pm=[c*4+q for c in range(NC) for q in (2,3)]; blocks=[]
        for ne in range(Q,M+Q+1):
            E=multis(2*NC,ne,cap); P=multis(2*NC,ne-Q,cap); X=np.zeros((len(E)*len(P),4*NC),np.int8); X[:,em]=np.repeat(E,len(P),0); X[:,pm]=np.tile(P,(len(E),1)); blocks.append(X)
        X=np.concatenate(blocks); s.w=(cap+1)**np.arange(4*NC,dtype=np.int64)if (cap+1)**(4*NC)<2**62 else None
        if s.w is None: s.w=np.random.default_rng(5).integers(1,2**55,4*NC)
        code=X.astype(np.int64)@s.w; o=np.argsort(code); s.X=X[o]; s.code=code[o]; assert np.all(np.diff(s.code)>0); s.NC=NC; s.seams=seams; s.cap=cap
        s.cum=np.concatenate([np.zeros((len(X),1),int),np.cumsum(s.X,1)],1)
    def term(s,ops):   # ops: list of (mode, +1/-1), applied right to left ; returns matrix
        X=s.X.astype(np.int16).copy(); amp=np.ones(len(X)); ok=np.ones(len(X),bool)
        for m,d in ops[::-1]:
            amp*=(-1.)**X[:,:m].sum(1)
            if d>0: amp*=np.sqrt(X[:,m]+1); ok&=X[:,m]<s.cap; X[:,m]+=1
            else: ok&=X[:,m]>0; amp*=np.sqrt(np.maximum(X[:,m],0)); X[:,m]-=1
        c=X[ok].astype(np.int64)@s.w; r=np.searchsorted(s.code,c); r=np.minimum(r,len(s.code)-1); g=s.code[r]==c; col=np.flatnonzero(ok)[g]; return sp.csr_matrix((amp[ok][g],(r[g],col)),shape=(len(X),)*2)
    def parts(s,t=.75):
        n=s.X.sum(1).astype(float); two=(s.X*(s.X.astype(int)-1)/2).sum(1); S=[]
        for i,j,a in s.seams:
            m=np.tensordot(tet[a],sig,1)@isy; V=0
            for q in range(4): V=V+(-t)*s.term([(4*i+q,1),(4*j+q,-1)])
            for u in range(2):
                for v in range(2): 
                    if abs(m[u,v])>1e-12: V=V+m[u,v]*s.term([(4*i+u,1),(4*j+2+v,1)])-m[u,v]*s.term([(4*j+u,1),(4*i+2+v,1)])
            S.append((V+V.conj().T).tocsr())
        return n,two,S
def netbox(shift):
    from math import prod
    dims=shift['dims']; cells=list(itertools.product(*[range(d) for d in dims])); idx={c:k for k,c in enumerate(cells)}; N=len(cells)
    return 2*N,[(idx[c],N+idx[tuple((c[k]+r[k])%dims[k] for k in range(len(dims)))],a) for c in cells for a,r in enumerate(shift['r'])]
BOX={4:dict(dims=(2,),r=((0,),(0,),(1,),(1,))),6:dict(dims=(3,),r=((0,),(0,),(1,),(2,))),8:dict(dims=(2,2),r=((0,0),(1,0),(0,1),(1,1)))}
def free(NC,seams,sg,x,Q,t=.75):
    H=np.zeros((4*NC,4*NC),complex)
    for (i,j,a),c in zip(seams,sg):
        m=np.tensordot(tet[a],sig,1)@isy; e=lambda k:slice(4*k,4*k+2); p=lambda k:slice(4*k+2,4*k+4)
        H[e(i),e(j)]+=-t*c*np.eye(2); H[p(i),p(j)]+=t*c*np.eye(2); H[e(i),p(j)]+=c*m; H[p(i),e(j)]+=(-c*m).conj().T
    H+=H.conj().T; H[np.diag_indices(4*NC)]=np.tile([x,x,-x,-x],NC); w=np.linalg.eigvalsh(H); return w[:2*NC+Q].sum()+2*x*NC
