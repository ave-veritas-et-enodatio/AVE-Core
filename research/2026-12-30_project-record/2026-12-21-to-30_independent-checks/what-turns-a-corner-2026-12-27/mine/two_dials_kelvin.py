"""As two_dials.py on Kelvin's foam (96 corners) and the net of four ports; needs the walls' best signs first: greedy, energies by first order from the density, then exact."""
import sys; sys.path.insert(0,'/home/user/audit39/mine'); sys.dont_write_bytecode=True
import numpy as np
from foams import net
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]); isy=np.array([[0,1],[-1,0]])
F=net(sys.argv[1],int(sys.argv[2]),0,1); N=F["N"]; a,b=F["a"],F["b"]; NS=len(a); x=3.; t=.75; rng=np.random.default_rng(int(sys.argv[3]))
tp=float(sys.argv[4])*t
L=np.zeros((NS,4,8,8),complex)
for e in range(NS):
    M=np.tensordot(F["n"][e],sig,1)@isy; I=np.eye(2)
    L[e,0][0:2,2:4]=-t*I; L[e,0][2:4,0:2]=-t*I; L[e,1][4:6,6:8]=tp*I; L[e,1][6:8,4:6]=tp*I
    L[e,2][0:2,6:8]=M; L[e,2][6:8,0:2]=M.conj().T; L[e,3][2:4,4:6]=-M; L[e,3][4:6,2:4]=-M.conj().T
n=2*N; ix=np.stack([2*a,2*a+1,2*b,2*b+1,n+2*a,n+2*a+1,n+2*b,n+2*b+1],1); d0=np.diag(np.r_[np.full(n,x),np.full(n,-x)]).astype(complex)
def amp(s,ri,rj): return np.stack([s,s*ri*rj,s*rj,s*ri],1)
def E(y,rho=False):
    H=d0.copy(); np.add.at(H,(ix[:,:,None],ix[:,None,:]),np.einsum('eq,eqij->eij',amp(*y),L))
    if not rho: w=np.linalg.eigvalsh(H); return (w[:n].sum()+n*x)/N
    w,v=np.linalg.eigh(H); v=v[:,:n]; return (w[:n].sum()+n*x)/N
def greedy(y,rows,e):
    """flip one at a time; second-order exact by low rank is not used, plain diagonalisation"""
    mv=[(q,k) for q in rows for k in range(NS)]; ch=1; sweep=0
    while ch and sweep<6:
        ch=0; sweep+=1
        for z in rng.permutation(len(mv)):
            q,k=mv[z]; y[q,k]*=-1; g=E(y)
            if g<e-1e-10: e=g; ch+=1
            else: y[q,k]*=-1
        print("   sweep",sweep,"level %.5f"%e,"changes",ch,flush=True)
    return e
y=np.ones((3,NS)); e=E(y); print(sys.argv[1],N,"corners, all signs plus %.5f"%e,flush=True)
e1=greedy(y,(0,),e) if sys.argv[5]=='ring' else e
print("one dial, best found %.5f"%e1,flush=True); y2=y.copy(); y2[1:]=np.where(rng.random((2,NS))<float(sys.argv[6]),-1,1); e2=greedy(y2,(0,1,2),E(y2)); print("two dials %.5f"%e2,"ports with r=-1: %.2f"%(y2[1:]<0).mean(),flush=True)
