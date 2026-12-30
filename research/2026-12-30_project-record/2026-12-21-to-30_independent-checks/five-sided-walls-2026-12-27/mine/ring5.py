"""157m: one flat even wall with L corners, all states, against its open pieces. Ways (a,b,c), positron step sign eta, quarter of a cycle on or off, kept sign u of the wall.
W(L) = E(ring) - L (E(path of L corners) - E(path of L-1 corners)): what the closed wall brings beyond all its open pieces."""
from ed import *
import sys
def seamq(w,i,j,n,t,q):
    if not q: return w.seam(i,j,n,t)
    M=np.tensordot(np.array(n,float),sig,1)@isy; K=sp.csr_matrix((w.D,w.D),dtype=complex)
    for m in range(4): K=K+w.term([(j,m,1),(i,m,-1)],-1j*t*(1 if m<2 else w.eta))
    for x in (0,1):
        for y in (0,1):
            if abs(M[x,y])>1e-14: K=K+w.term([(i,x,1),(j,2+y,1)],1j*M[x,y])+w.term([(j,x,1),(i,2+y,1)],1j*M[x,y])
    return K+K.getH()
FAIR=[(-1,-1,-1),(1,-1,1),(-1,-1,1),(1,-1,-1)]
def dirs(L): return [np.array([np.cos(2*np.pi*k/L),np.sin(2*np.pi*k/L),0]) for k in range(L)]
def e0(w,H,x):
    if w.D<1500: return np.linalg.eigvalsh(H.toarray())[0]
    v0=np.exp(-.7*w.num)*(1+.01*np.random.default_rng(1).normal(size=w.D)); return sla.eigsh(H,k=1,which='SA',return_eigenvectors=False,v0=v0.astype(complex),tol=1e-10,ncv=20)[0]
def wall(L,way,eta,x,t,q):
    d=dirs(L); w=Way(L,*way,eta); X=sp.diags(x*w.num); S=[seamq(w,k,(k+1)%L,d[k],t,q) for k in range(L)]; op=sum(S[:-1])+X; e=[e0(w,op+u*S[-1],x) for u in (1,-1)]; eL=e0(w,op,x)
    w=Way(L-1,*way,eta); eM=e0(w,sum((seamq(w,k,k+1,d[k],t,q) for k in range(L-2)),sp.diags(x*w.num)*1.),x); return [z-L*(eL-eM) for z in e]
if __name__=="__main__":
    Ls=[int(z) for z in sys.argv[1].split(',')]; xs=[float(z) for z in sys.argv[2].split(',')]; t=float(sys.argv[3]) if len(sys.argv)>3 else .75
    for x in xs:
        for L in Ls:
            for q in (1,0):
                for eta in (1,-1):
                    print("x %g L %d %s eta %+d |"%(x,L,"quarter" if q else "no quarter",eta)," | ".join("%s %+.5f %+.5f"%("".join("+-"[z<0] for z in w),*wall(L,w,eta,x,t,q)) for w in FAIR),flush=True)
