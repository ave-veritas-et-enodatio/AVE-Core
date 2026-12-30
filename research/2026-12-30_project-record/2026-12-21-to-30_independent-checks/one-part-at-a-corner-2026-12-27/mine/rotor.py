"""157v, own model. A body (turns that come home after two full ones) at corner 0. States |j,m,n>, j = 0 ... J2/2; a port turns it from the left, D^j(q) on m.
Ties: (T/2)(1 - cos(angle/2)) = T/2 (1 - chi_1/2 / 2). Energy B j(j+1), J = 3B/4."""
import sys; sys.dont_write_bytecode=True
import numpy as np, scipy.sparse as sp, itertools
from math import factorial as F
from scipy.sparse.linalg import eigsh, LinearOperator
sys.path.insert(0,'/home/user/audit42/mine')
from ed import *
def Jm(j):
    m=np.arange(j,-j-1,-1); up=np.diag(np.sqrt(j*(j+1)-m[1:]*(m[1:]+1)),1); return [(up+up.T)/2,(up-up.T)/2j,np.diag(m).astype(complex)]
def cg(j,m,s,J,M):          # <j m 1/2 s | J M>
    if abs(m+s-M)>1e-9 or abs(M)>J or abs(m)>j: return 0.
    if J>j: return np.sqrt((j+1+ (1 if s>0 else -1)*M -.5+0.)/(2*j+1)+0.) if False else np.sqrt((j+.5+(M if s>0 else -M))/(2*j+1))
    return (-1 if s>0 else 1)*np.sqrt((j+.5-(M if s>0 else -M))/(2*j+1))
class Rotor:
    def __init__(s,J2):
        s.js=[k/2 for k in range(J2+1)]; s.lab=[(j,j-a,j-b) for j in s.js for a in range(int(2*j+1)) for b in range(int(2*j+1))]; s.d=len(s.lab); s.jj=np.array([l[0] for l in s.lab]); s.S={j:Jm(j) for j in s.js}
        ix={l:i for i,l in enumerate(s.lab)}; X=np.zeros((s.d,s.d))
        # chi_1/2 * D^j_mn = sum_a D^1/2_aa D^j_mn = sum_J cg(j m a|J M) cg(j n a|J N) D^J_MN ; D^j_mn has norm^2 1/(2j+1)
        for i,(j,m,n) in enumerate(s.lab):
            for a in (.5,-.5):
                for J in (j-.5,j+.5):
                    k=ix.get((J,m+a,n+a))
                    if k is not None: X[k,i]+=cg(j,m,a,J,m+a)*cg(j,n,a,J,n+a)*np.sqrt((2*j+1)/(2*J+1))
        s.chi=X; assert abs(X-X.T).max()<1e-12
    def H(s,J,T): return np.diag(4*J/3*s.jj*(s.jj+1)).astype(complex)+T/2*(np.eye(s.d)-s.chi/2)
    def U(s,q):          # q unit 4-vector: exp(-i angle n.S)
        q=np.asarray(q)/np.linalg.norm(q); v=np.linalg.norm(q[1:]); an=2*np.arctan2(v,q[0]); n=q[1:]/v if v>1e-14 else np.array([0,0,1.]); out=np.zeros((s.d,s.d),complex); p=0
        for j in s.js:
            D=int(2*j+1); w,V=np.linalg.eigh(np.tensordot(n,np.array(s.S[j]),1)); R=(V*np.exp(-1j*an*w))@V.conj().T; out[p:p+D*D,p:p+D*D]=np.kron(R,np.eye(D)); p+=D*D
        return out
Q4=[np.eye(2),-1j*sig[0],-1j*sig[1],-1j*sig[2]]          # U_1/2(q) = sum q_mu Q4_mu
def qmul(a,b): return np.r_[a[0]*b[0]-a[1:]@b[1:],a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]
def turn(n,ang): return np.r_[np.cos(ang/2),np.sin(ang/2)*np.asarray(n)/np.linalg.norm(n)]
class Net:
    """corner 0 carries the body. others: 'plain' (ends of two corners commute, ring signs numbers) or 'right' (the rule holds there; corner 0's crossings carry four anticommuting kappa, chirality chi)."""
    def __init__(s,N,seams,others,rot,most=None,eta=1,t=.75,x=3.,signs=None,chir=1):
        s.N,s.rot,s.others=N,rot,others; w=Way(N,*((1,-1,-1) if others=='plain' else (-1,-1,-1)),eta=eta)
        if most is not None:
            keep=w.num<=most; w.st=w.st[keep]; w.D=len(w.st); w.num=w.num[keep]
        s.w=w; s.D=w.D; s.x=x; par=np.zeros(w.D,int)
        for m in range(4): par^=(w.st>>m)&1
        ev=sp.diags((par==0).astype(float)); s.port=[]; H0=sp.diags(x*w.num).tocsr().astype(complex); signs=np.ones(len(seams)) if signs is None else signs
        for (i,j,n),g in zip(seams,signs):
            K=g*w.seam(i,j,n,t)
            if 0 in (i,j): s.port.append((K@ev).tocsr())          # corner 0 even before: K maps even to odd
            else: H0=H0+K
        s.H0=H0.tocsr(); s.kap=[np.eye(1)]*len(s.port) if others=='plain' else [Q4[0]]+[chir*Q4[k].conj() if k==3 else Q4[k].conj() for k in (1,2,3)]
        s.M=len(s.kap[0]); s.R=s.M*rot.d
    def op(s,q,J,T):
        HR=np.kron(np.eye(s.M),s.rot.H(J,T)); U=[np.kron(k,s.rot.U(p)) for k,p in zip(s.kap,q)]; A=s.port; Ad=[a.conj().T.tocsr() for a in A]; n=s.D*s.R
        def mv(v):
            P=v.reshape(s.D,s.R); o=s.H0@P+P@HR.T
            for a,ad,u in zip(A,Ad,U): o=o+(a@P)@u.T+(ad@P)@u.conj()
            return o.ravel()
        return LinearOperator((n,n),matvec=mv,dtype=complex)
    def low(s,q,J,T,v0=None,tol=1e-7,k=1):
        w,v=eigsh(s.op(q,J,T),k=k,which='SA',v0=v0,tol=tol,ncv=max(20,2*k+8)); o=np.argsort(w); return w[o],v[:,o]
    def grad(s,q,v,h=1e-4):          # d E / d(small turn w about x,y,z put on top of q_p): q -> turn(w) q
        P=v.reshape(s.D,s.R); g=np.zeros((len(q),3))
        for p,(a,k) in enumerate(zip(s.port,s.kap)):
            C=(a@P).conj().T@P          # C[r',r]= sum_F conj((a P)[F,r']) P[F,r]; need <P| a P u^T>: = sum conj(P[F,r]) (aP)[F,r'] u[r,r']
            C=P.conj().T@(a@P)          # [r,r']
            for c in range(3):
                e=np.zeros(3); e[c]=1; g[p,c]=2*np.real(sum((C*np.kron(k,s.rot.U(qmul(turn(e,z*h),q[p])))).sum()*z for z in (1,-1)))/(2*h)
        return g
    def gears(s,v): P=(abs(v.reshape(s.D,s.M,s.rot.d))**2).sum((0,1)); return np.array([P[s.rot.jj==j].sum() for j in s.rot.js])
tetra=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3)
STAR=[(0,k+1,tetra[k]) for k in range(4)]
def star(rot,most,eta=1): return Net(5,STAR,'plain',rot,most,eta)
if __name__=="__main__":
    r=Rotor(4); w=np.linalg.eigvalsh(r.chi); print('chi/2 ranges',w.min()/2,w.max()/2,'(must lie in -1..1)')
    q=turn((1,2,3),1.1); p=turn((0,1,-1),.7); print('product rule',abs(r.U(q)@r.U(p)-r.U(qmul(q,p))).max())
    thirds=[turn(n,2*np.pi/3) for n in tetra]; print('right angles',np.round(np.array(thirds)@np.array(thirds).T,12)[0])
    half=Rotor(1)
    for eta in (1,-1):
        for most in (2,4,6):
            n=star(half,most,eta); a=n.low([turn((0,0,1),0)]*4,0,0)[0][0]; b=n.low(thirds,0,0)[0][0]
            ex={}
            for e2 in (1,-1):
                W=Way(5,-1,-1,-1,eta=e2); H=sp.diags(3*W.num)+sum(W.seam(i,j,m,.75) for i,j,m in STAR); keep=np.flatnonzero(W.num<=most); ex[e2]=low(H.tocsr()[keep][:,keep],1)[0]
            print('eta',eta,'most',most,'no turn %.5f'%a,'thirds %.5f'%b,'exact rule',{k:round(v,5) for k,v in ex.items()},flush=True)
