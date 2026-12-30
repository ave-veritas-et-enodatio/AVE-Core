"""rivals WITHOUT a half unit on a whole net, very many kinds: the body is the lit seams themselves (plus one common sign a corner that keeps ends of different corners apart).
A: every lit seam 'before' the crossed one, at each of the two corners, counts a phase alpha. B: real strength (1-s)+s*(sign of the lit seams before)."""
from whole import *
import scipy.sparse as sp
nm=sys.argv[1]; f=nets(nm); NC,NS=f.NC,len(f.seams); rng=np.random.default_rng(1); ex,sg=bestsigns(f,rng)
nq=(NC+1)//2; D=1<<nq; X=sp.csr_matrix([[0,1],[1,0]],dtype=complex); Y=sp.csr_matrix([[0,-1j],[1j,0]]); Z=sp.csr_matrix([[1,0],[0,-1]],dtype=complex); I=sp.identity(2,format='csr')
def kr(l):
    r=sp.identity(1,format='csr')
    for z in l: r=sp.kron(r,z,format='csr')
    return r
K=[kr([Z]*(c//2)+[X if c%2==0 else Y]+[I]*(nq-c//2-1)) for c in range(NC)]
KK=[sp.csr_matrix(1j*(K[i]@K[j])) for i,j,a,b in f.seams]; n=np.arange(1<<NS); slot=np.zeros((NC,4),int)
for e,(i,j,a,b) in enumerate(f.seams): slot[i,a]=e; slot[j,b]=e
def ops(kind,p):
    O=[]
    for e,(i,j,a,b) in enumerate(f.seams):
        amp=np.ones(1<<NS,complex)
        for c,s in ((i,a),(j,b)):
            cnt=sum((n>>slot[c,z])&1 for z in range(s))+0*n
            amp=amp*(np.exp(1j*p*cnt) if kind=='A' else (1-p)+p*(1-2*(cnt&1)))
        low=(n>>e)&1==0; r=n[low]|(1<<e); M=sp.csr_matrix((amp[low],(r,n[low])),shape=(1<<NS,)*2); M=M+M.conj().T; O.append(sp.csr_matrix(sp.kron(M,KK[e])))
    return O
def lowest_net(O,tries,starts):
    best=None
    for t in range(tries):
        kp=starts[t] if t<len(starts) else rng.normal(size=NS)*.5; last=9; v=None
        for it in range(60):
            e,d=f.E(kp,True)
            if last-e<1e-7: break
            last=e; H=sum(z*o for z,o in zip(d,O)); w,v=eigsh(H,k=1,which='SA',tol=1e-7,v0=None if v is None else v[:,0]); kp=np.array([np.vdot(v[:,0],o@v[:,0]).real for o in O])
        if best is None or e<best[0]: best=(e,kp)
    return best
print(nm,"exclude %.5f, body"%(ex/NC),(1<<NS)*D,flush=True)
kp=[]
for kind,ps in (('A',np.radians([0,10,30,60,90,120,150,180])),('B',[0,.02,.1,.2,.3,.4,.5,.6,.8,1.])):
    prev=[]
    for p in ps:
        b=lowest_net(ops(kind,p),int(sys.argv[2]),prev); prev=[b[1]]; print(nm,kind,"%.3f"%(np.degrees(p) if kind=='A' else p),"level a corner %.5f"%(b[0]/NC),"seams",np.round(np.sort(np.abs(b[1])),2),flush=True)
