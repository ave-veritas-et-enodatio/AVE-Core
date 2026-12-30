"""Check of O = 8x+3C by full sums: one corner with two seams (three corners), corners hold up to two ends of a charge, closed (S) or open (T). Fourth-order part from large x."""
import numpy as np, itertools, scipy.sparse as sp, scipy.sparse.linalg as sla
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex); isy=np.array([[0,1],[-1,0]],complex)
def charge_ops(kind):
    """one charge at one corner: states 0, up, dn, then S (kind S), or uu, ud+du, dd (kind T), or both (ST). creators c_up, c_dn. S: like Pauli ends; T: like ends that share (root 2 for uu)"""
    n=3+('S' in kind)+3*('T' in kind); C=np.zeros((2,n,n)); num=np.zeros(n); num[1:3]=1; num[3:]=2; S=np.zeros(n); T=np.zeros(n); C[0][1,0]=C[1][2,0]=1; k=3
    if 'S' in kind: C[0][k,2]=1; C[1][k,1]=-1; S[k]=1; k+=1            # c_up c_dn = S, c_dn c_up = -S
    if 'T' in kind: r=2**.5; C[0][k,1]=r; C[0][k+1,2]=1; C[1][k+1,1]=1; C[1][k+2,2]=r; T[k:k+3]=1
    return C,num,S,T
class Model:
    """a: sign between corners, c: electron with positron at one corner"""
    def __init__(s,N,a,c,kind,C,O,x):
        Cr,num,S,T=charge_ops(kind); n=len(num); P=np.diag((-1.)**num); I=np.eye(n); s.d=n*n; s.a=a
        s.e=[np.kron(Cr[k],I) for k in (0,1)]; s.p=[np.kron(P if c<0 else I,Cr[k]) for k in (0,1)]; s.par=np.kron(P,P); s.on=np.kron(np.diag(x*num+C*S+O*T),I)+np.kron(I,np.diag(x*num+C*S+O*T)); s.q=np.add.outer(num,-num).ravel(); s.N=N
        s.keep=None; Q=np.zeros(1)
        for _ in range(N): Q=np.add.outer(Q,s.q).ravel()
        s.keep=np.flatnonzero(Q==0)
    def op(s,i,o):
        r=sp.identity(1)
        for k in range(s.N): r=sp.kron(r,sp.csr_matrix(o if k==i else (s.par if (k<i and s.a<0) else np.eye(s.d))),format='csr')
        return r
    def even(s,i,o):
        r=sp.identity(1)
        for k in range(s.N): r=sp.kron(r,sp.csr_matrix(o if k==i else np.eye(s.d)),format='csr')
        return r
    def ham(s,seams,t,eta=1):
        H=sum(s.even(i,s.on) for i in range(s.N)); e=[[s.op(i,o) for o in s.e] for i in range(s.N)]; p=[[s.op(i,o) for o in s.p] for i in range(s.N)]
        for (i,j,n) in seams:
            M=np.tensordot(np.array(n,float),sig,1)@isy; K=sum(-t*(e[j][k]@e[i][k].T+eta*p[j][k]@p[i][k].T) for k in (0,1))
            for k in (0,1):
                for l in (0,1): K=K+M[k,l]*(e[i][k]@p[j][l])-M[k,l]*(e[j][k]@p[i][l])
            H=H+K+K.getH()
        return H.tocsr()[s.keep][:,s.keep]
def low(H): return np.linalg.eigvalsh(H.toarray())[0] if H.shape[0]<900 else sla.eigsh(H,k=1,which='SA',return_eigenvectors=False,tol=1e-12)[0]
if __name__=="__main__":
    two=[(0,1,[0,0,1]),(0,2,[.8,0,-.6])]
    print("what two seams at one corner bring beyond two single ones, times x^3, step 0")
    for name,a,c,kind in (("flip rule",-1,-1,"S"),("share, + for unlike",1,1,"T"),("share, - for unlike",1,-1,"T"),("minus between corners, open pairs",-1,-1,"T"),("plus between corners, closed pairs",1,1,"S"),("plus between corners, both",1,1,"ST"),("minus between corners, both",-1,-1,"ST")):
        for x in (30.,60.):
            r=[]
            for (C,O) in ((0,0),(0,8*x),(x,11*x)):
                one=low(Model(2,a,c,kind,C,O,x).ham(two[:1],0.)); r.append((low(Model(3,a,c,kind,C,O,x).ham(two,0.))-2*one)*x**3)
            print("%-36s x %g:  C=O=0 %+.3f | C=0 O=8x %+.3f | C=x O=11x %+.3f"%(name,x,*r),flush=True)
