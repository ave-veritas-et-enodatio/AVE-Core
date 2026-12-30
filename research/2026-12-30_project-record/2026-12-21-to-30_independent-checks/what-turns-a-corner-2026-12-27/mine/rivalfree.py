"""Rival WITHOUT a half unit at the corner, the same with time run backward, always the same strength: an end that crosses at port a turns its OWN half unit by the angle th about an axis for each seam of that corner
that is lit and comes before a in the corner's row. th = 360: a minus for each, that is the rule by counting. Very many kinds; the body = lit seams + one sign a corner (kappa)."""
import sys
sys.argv_=sys.argv; from whole import nets,bestsigns; from ff import *
import scipy.sparse as sp; from scipy.sparse.linalg import eigsh
nm=sys.argv[1]; f=nets(nm); NC,NS=f.NC,len(f.seams); rng=np.random.default_rng(1); ex,sg=bestsigns(f,rng); nq=(NC+1)//2; I=sp.identity(2,format='csr'); X=sp.csr_matrix([[0,1],[1,0]],dtype=complex); Y=sp.csr_matrix([[0,-1j],[1j,0]]); Z=sp.csr_matrix([[1,0],[0,-1]],dtype=complex)
def kr(l):
    r=sp.identity(1,format='csr')
    for z in l: r=sp.kron(r,z,format='csr')
    return r
K=[kr([Z]*(c//2)+[X if c%2==0 else Y]+[I]*(nq-c//2-1)) for c in range(NC)]; n=np.arange(1<<NS); slot=np.zeros((NC,4),int)
for e,(i,j,a,b) in enumerate(f.seams): slot[i,a]=e; slot[j,b]=e
B=[]
for e,(i,j,a,b) in enumerate(f.seams): B.append(sp.csr_matrix(sp.kron(sp.csr_matrix((np.ones(1<<NS),(n^(1<<e),n)),shape=(1<<NS,)*2),sp.csr_matrix(1j*(K[i]@K[j])))).tocsr())
def turned(th,ax):
    """L_e(n): (NS, 2^NS, 8, 8)"""
    out=[]
    for e,(i,j,a,b) in enumerate(f.seams):
        A=[]
        for c,s in ((i,a),(j,b)):
            M=np.broadcast_to(np.eye(2,dtype=complex),(1<<NS,2,2)).copy()
            for z in range(s):
                R=np.cos(th/2)*np.eye(2)+1j*np.sin(th/2)*np.tensordot(ax[c,s,z],sig,1); l=(n>>slot[c,z]&1).astype(bool); M[l]=M[l]@R
            A.append(M)
        V=np.zeros((1<<NS,8,8),complex); V[:,0:2,0:2]=A[0]; V[:,2:4,2:4]=A[1]; V[:,4:6,4:6]=A[0].conj(); V[:,6:8,6:8]=A[1].conj(); out.append(V.conj().transpose(0,2,1)@f.loc[e][1]@V)
    return out
def ends(Lm):
    h=np.zeros((2*f.n,2*f.n),complex); h[np.arange(f.n),np.arange(f.n)]=f.x; h[np.arange(f.n,2*f.n),np.arange(f.n,2*f.n)]=-f.x
    for (ix,_),L in zip(f.loc,Lm): h[np.ix_(ix,ix)]+=L
    w,v=np.linalg.eigh(h); r=v[:,:f.n]@v[:,:f.n].conj().T; return w[:f.n].sum()+f.n*f.x,[r[np.ix_(ix,ix)] for ix,_ in f.loc]
def solve(LL,phi):
    last=9
    for it in range(80):
        P=phi.reshape(1<<NS,-1); Lm=[]
        for e in range(NS):
            w=(P.conj()*(B[e]@phi).reshape(P.shape)).sum(1)     # <phi| at n^e after crossing from n -> stored at target; amplitude depends on n without e, the same for n and n^e
            Lm.append(np.tensordot(w,LL[e],1))
        Lm=[(L+L.conj().T)/2 for L in Lm]; e0,r=ends(Lm)
        if last-e0<1e-7: break
        last=e0; H=0
        for e in range(NS): g=np.einsum('nxy,yx->n',LL[e],r[e]).real; H=H+sp.diags(np.repeat(g,1<<nq))@B[e]
        w,v=eigsh(H,k=1,which='SA',tol=1e-7,v0=phi); phi=v[:,0]
    return e0,phi

"""Added 27 Dec, 16:15Z: the same rival, but every dial its own unit 4-vector g[c,s,z], started beside the rule (full turn = -1) and let go: alternate (a) lowest state for given dials, (b) dials downhill for a held body. Every level is an upper bound."""
from scipy.optimize import minimize
SQ=np.array([np.eye(2),1j*sig[0],1j*sig[1],1j*sig[2]])
def Lfree(g):
    out=[]; R=np.einsum('cszq,qxy->cszxy',g,SQ)
    for e,(i,j,a,b) in enumerate(f.seams):
        A=[]
        for c,s_ in ((i,a),(j,b)):
            M=np.broadcast_to(np.eye(2,dtype=complex),(1<<NS,2,2)).copy()
            for z in range(s_): l=(n>>slot[c,z]&1).astype(bool); M[l]=M[l]@R[c,s_,z]
            A.append(M)
        V=np.zeros((1<<NS,8,8),complex); V[:,0:2,0:2]=A[0]; V[:,2:4,2:4]=A[1]; V[:,4:6,4:6]=A[0].conj(); V[:,6:8,6:8]=A[1].conj(); out.append(V.conj().transpose(0,2,1)@f.loc[e][1]@V)
    return out
use=[(c,s_,z) for c in range(NC) for s_ in range(4) for z in range(s_)]
def full(y):
    g=np.zeros((NC,4,4,4)); g[...,0]=1; y=y.reshape(-1,4); y=y/np.linalg.norm(y,axis=1)[:,None]
    for k,u in enumerate(use): g[u]=y[k]
    return g
def held(y,phi):
    LL=Lfree(full(y)); P=phi.reshape(1<<NS,-1); Lm=[np.tensordot((P.conj()*(B[e]@phi).reshape(P.shape)).sum(1),LL[e],1) for e in range(NS)]; return ends([(L+L.conj().T)/2 for L in Lm])[0]
print(nm,'positron step sign',getattr(f,'tp',None),'the rule %.5f'%(ex/NC),flush=True)
import time
for t in range(int(sys.argv[2])):
    y=np.zeros((len(use),4)); y[:,0]=-1; y[:,1:]+=.05*rng.normal(size=(len(use),3)); y=y.ravel(); t0=time.time(); b=None
    for _ in range(3):
        p=rng.normal(size=(1<<NS)<<nq)+1j*rng.normal(size=(1<<NS)<<nq); r=solve(Lfree(full(y)),p/np.linalg.norm(p))
        if b is None or r[0]<b[0]: b=r
    print('  start beside the rule: %.5f'%(b[0]/NC),end=' ')
    for it in range(12):
        phi=b[1]; q=minimize(lambda z:held(z,phi),y,method='L-BFGS-B',options=dict(maxiter=6,maxfun=6*(len(y)+1)*2)); y=q.x; b=solve(Lfree(full(y)),phi); print('%.4f'%(b[0]/NC),end=' ',flush=True)
        if time.time()-t0>float(sys.argv[3]): break
    u=y.reshape(-1,4); u=u/np.linalg.norm(u,axis=1)[:,None]; print('| turns %d to %d degrees (360 = the rule)'%tuple(np.degrees(2*np.arccos(np.clip([u[:,0].max(),u[:,0].min()],-1,1)))),flush=True)
