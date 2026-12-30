# third route: does any price make anything light, anywhere among the waves (not only at rest)?
# double ends sit on the corners of Kelvin's foam (6 a cell), they step along seams, pairs form along seams:
#   plain part s, half-turned part t along the way. Spin-1/2, pairs of like ends. Natural phases (plain and half-turned as in by_hand.py).
import numpy as np, itertools, sys
rng=np.random.default_rng(3)
# corners of the bcc truncated octahedron: permutations of (0,1,2)/4*L ; lattice bcc: L*(1/2,1/2,1/2) etc. with L=1
base=[]
for p in itertools.permutations((0,1,2)):
    for sg in itertools.product((1,-1),repeat=3):
        v=tuple(np.array(p)*np.array(sg)/4.0); 
        if v not in base: base.append(v)
base=[np.array(v) for v in set(tuple(np.round(b,6)+0.0) for b in base)]
A=np.array([[-.5,.5,.5],[.5,-.5,.5],[.5,.5,-.5]]); Ai=np.linalg.inv(A)
def red(v): f=v@Ai; f=f-np.floor(f+1e-9); return tuple(np.round(f,5)%1.0)
cls={}
for b in base: cls.setdefault(red(b),b)
sites=list(cls.values()); key={k:i for i,k in enumerate(cls)}
print("corners a cell",len(sites))
e=np.sqrt(2)/4   # seam length
bonds=[]
for i,r in enumerate(sites):
    for d in itertools.product((0,1,-1),repeat=3):
        dv=np.array(d)/4.0
        if abs(np.linalg.norm(dv)-e)<1e-9:
            k=red(r+dv)
            if k in key:
                # seams only: neighbour corner must be an edge of the foam: 4 a corner
                bonds.append((i,key[k],dv))
from collections import Counter
print("ways out of each corner",Counter(b[0] for b in bonds))
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1,-1]).astype(complex)
eps=1j*sy
def H(k,mu,hop,s,t):
    n=len(sites); h=np.zeros((2*n,2*n),complex); D=np.zeros((2*n,2*n),complex); hm=np.zeros((2*n,2*n),complex)
    for i,j,d in bonds:
        ph=np.exp(1j*k@d); R=d/np.linalg.norm(d)
        h[2*i:2*i+2,2*j:2*j+2]+=-hop*ph*np.eye(2)
        hm[2*i:2*i+2,2*j:2*j+2]+=-hop*np.conj(ph)*np.eye(2)
        D[2*i:2*i+2,2*j:2*j+2]+=(s*np.eye(2)+t*(R[0]*sx+R[1]*sy+R[2]*sz))@eps*ph
    h+=mu*np.eye(2*n); hm+=mu*np.eye(2*n)
    return np.block([[h,D],[D.conj().T,-hm.T]])
def low(k,mu,hop,s,t): return np.min(abs(np.linalg.eigvalsh(H(k,mu,hop,s,t))))
k=rng.normal(size=3); M=H(k,1.3,1,.3,.4); print("hermitian",np.allclose(M,M.conj().T), "levels twofold",np.allclose(*(lambda w:(w[::2],w[1::2]))(np.linalg.eigvalsh(M)),atol=1e-9))
# at rest, over all prices
for s,t in ((.5**.5,.5**.5),(.1**.5,.9**.5),(0,1)):
    best=min((low(np.zeros(3),mu,1,s,t),mu) for mu in np.linspace(-6,8,1401))
    print("plain share %.2f: least level at rest over all prices %.4f of the pair, at price %.2f; sum of plain pairs %.4f"%(s*s/(s*s+t*t),best[0],best[1],4*s))
