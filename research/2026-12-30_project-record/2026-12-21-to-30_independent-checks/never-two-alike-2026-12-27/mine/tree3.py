"""The open part of any foam with flat walls: endless tree, four seams a corner at 109.47 degrees, seams at the two ends of a seam in line (cis), so B's frame = A's inverted and
turned by half a turn about the seam. tr = 1: foam; tr = 0: net of four ports (staggered), the old tree. Quarter on a tree = positron's step turned over (gauge_test.py)."""
from ttn2 import *
import ttn2
def half(n): return 1j*np.tensordot(np.array(n),sig,1)
class Tree3(Tree):
    def __init__(s,way,x,t,eta=1,dirs=tet,seed=0,D=8,tr=1):
        super().__init__(way,x,t,eta,0,dirs,seed,D); cr=site_ops(way[1],way[2]); pad=np.diag(s.ps).astype(float); s.odd=[]
        for n in dirs:
            M=np.tensordot(n,sig,1)@isy; U=half(n) if tr else np.eye(2); L=(lambda O: O@pad) if s.a<0 else (lambda O: O)
            h=np.zeros((s.d**2,)*2,complex); P1=M@U.conj(); P2=U.conj().T@M
            for k in range(2):
                for p in range(2):
                    for q in range(2): h+=np.kron(L(cr[2*k+p].T),cr[2*k+q])*(1 if s.a>0 else -1)*(-t*(1 if k==0 else eta))*U[p,q].conjugate()   # kill p at A, make q at B
            for p in range(2):
                for q in range(2):
                    h+=P1[p,q]*np.kron(L(cr[p]),cr[2+q]); h+=-P2[p,q]*np.kron(L(cr[2+q]),cr[p])*s.a
            s.odd.append(h+h.conj().T)
def tree_free3(x,t,eta=1,dirs=tet,nw=80,tr=1):
    y,w=np.polynomial.legendre.leggauss(nw); om=2*x*np.tan(np.pi/4*(y+1)); dw=2*x*np.pi/4*w/np.cos(np.pi/4*(y+1))**2
    n=len(dirs); H0=np.diag([x,x,-x,-x]).astype(complex); V=[]
    for v in dirs:
        M=np.tensordot(np.array(v),sig,1)@isy; U=half(v) if tr else np.eye(2); h=np.zeros((4,4),complex); h[:2,:2]=-t*np.eye(2); h[2:,2:]=eta*t*np.eye(2); h[:2,2:]=M; h[2:,:2]=(-M).conj().T
        W=np.zeros((4,4),complex); W[:2,:2]=U; W[2:,2:]=U.conj(); V.append(h@W)
    E=0.
    for o,d in zip(om,dw):
        z=1j*o*np.eye(4); gA=[np.linalg.inv(z-H0)]*n; gB=gA[:]
        for _ in range(400):
            nA=[np.linalg.inv(z-H0-sum(V[m]@gB[m]@V[m].conj().T for m in range(n) if m!=l)) for l in range(n)]
            nB=[np.linalg.inv(z-H0-sum(V[m].conj().T@gA[m]@V[m] for m in range(n) if m!=l)) for l in range(n)]
            e=max(abs(nA[l]-gA[l]).max() for l in range(n)); gA=[(p+q)/2 for p,q in zip(gA,nA)]; gB=[(p+q)/2 for p,q in zip(gB,nB)]
            if e<1e-13: break
        GA=np.linalg.inv(z-H0-sum(V[m]@gB[m]@V[m].conj().T for m in range(n)))
        E+=d/np.pi*(np.trace(H0@GA).real+sum(np.trace(V[l]@gB[l]@V[l].conj().T@GA) for l in range(n)).real)
    return E+2*x
if __name__=="__main__":
    x,t,D,tr=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
    for way in ((-1,-1,-1),(1,-1,1),(-1,-1,1),(1,-1,-1)):
        for eta in (1,-1):
            t0=time.time(); T=Tree3(way,x,t,eta,D=5,tr=tr); T.run(((.3,20),(.1,15))); e5=T.energy(); T.D=D; T.run(((.1,8),(.03,15),(.01,12),(.003,10)))
            print("%s x %g t %g %s eta %+d D %d: %.5f (D 5 %.4f) exact %.5f cut %.1e %.0f s"%("cis" if tr else "staggered",x,t,"".join("+-"[z<0] for z in way),eta,D,T.energy(),e5,tree_free3(x,t,eta,tr=tr) if way==(-1,-1,-1) else float('nan'),T.cut,time.time()-t0),flush=True)
