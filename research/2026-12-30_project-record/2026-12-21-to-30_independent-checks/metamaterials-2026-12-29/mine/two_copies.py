# own check: two copies of ONE hand on one wall, three directions alike? slab of 16 stages, H = d.G + M G0, hop in depth as in the plain rule. Levels only.
import numpy as np, itertools
sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1,-1]).astype(complex);s0=np.eye(2)
G=[np.kron(sx,s) for s in (sx,sy,sz)]; G4=np.kron(sy,s0); G0=np.kron(sz,s0)
def slab(k,f,M,N=16):
    d=f(k); on=sum(d[i]*G[i] for i in range(3))+M(k)*G0; hop=0.5*G0+G4/(2j); H=np.zeros((4*N,4*N),complex)
    for i in range(N):
        H[4*i:4*i+4,4*i:4*i+4]=on
        if i+1<N: H[4*i:4*i+4,4*i+4:4*i+8]=hop; H[4*i+4:4*i+8,4*i:4*i+4]=hop.conj().T
    return H
c,s=np.cos,np.sin
rules={'plain m=-1.5':(lambda k:s(k),lambda k:-1.5+c(k).sum()),
 'two: d_x=sin kx (cos ky+cos kz)/2, M=-3+sum cos cos':(lambda k:np.array([s(k[i])*(c(k[(i+1)%3])+c(k[(i+2)%3]))/2 for i in range(3)]),lambda k:-3+c(k[0])*c(k[1])+c(k[1])*c(k[2])+c(k[0])*c(k[2]))}
for nm,(f,M) in rules.items():
    print(nm); g=np.linspace(-np.pi,np.pi,17); mins=[]
    for p in itertools.product(g,repeat=3):
        k=np.array(p); d=f(k); h=np.sqrt((d**2).sum())
        if h<1e-9 and abs(M(k))<1 and all(-np.pi+1e-9<x for x in p):
            # hand on the wall at stage 0: project onto its nought states and take sign of det dH/dk
            w,v=np.linalg.eigh(slab(k,f,M)); i=np.argsort(abs(w))[:4]; V=v[:,i]; P=np.diag([1. if q<4*8 else 0. for q in range(4*16)]); ww,u=np.linalg.eigh(V.conj().T@P@V); W=V@u[:,-2:]
            J=[]
            for a in range(3):
                e=np.zeros(3); e[a]=1e-4; dH=(slab(k+e,f,M)-slab(k-e,f,M))/2e-4; m=W.conj().T@dH@W; J.append(m-np.trace(m)/2*s0)
            hand=np.sign((np.trace(J[0]@J[1]@J[2])/2j).real); mins.append((tuple(np.round(k/np.pi,2)),int(hand),float(np.round(abs(w[i]).max(),6)),float(M(k))))
    for q in mins: print('  copy at',q)
    # any other place where d=0 and |M|<1 off the grid? scan of the slab gap
    r=np.random.default_rng(0).uniform(-np.pi,np.pi,(3000,3)); lo=[k for k in r if np.sqrt((f(k)**2).sum())<0.12 and abs(M(k))<1]; print('  low places in 3000 random waves:',[tuple(np.round(k/np.pi,2)) for k in lo])
