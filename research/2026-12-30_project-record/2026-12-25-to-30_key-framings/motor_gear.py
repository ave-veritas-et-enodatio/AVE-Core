"""Grant's motor-drive picture (11:51 on December 25) against a wall and a seam. Plain checks."""
import numpy as np, itertools
c=299792458.0; h=6.62607015e-34; me=9.1093837015e-31
T=h/(me*c*c)
for d in (3.5e-29,1.616e-35):
    print('spacing %.3g m: one beat %.3g s, one electron ring %.3g s, beats a ring %.3g'%(d,d/c,T,T/(d/c)))
# the eight switch states of an inverter, seen without the in-step part
S=np.array(list(itertools.product([0,1],repeat=3)),float)
D=S-S.mean(1,keepdims=True)
w=np.array([[2,-1,-1],[-1,2,-1],[-1,-1,2]])/3          # the three colors
print('active states',int((np.abs(D).sum(1)>1e-9).sum()),'zero states',int((np.abs(D).sum(1)<1e-9).sum()))
print('one leg high = a color, two legs high = an anticolor:',
      all(any(np.allclose(x,y) for y in np.vstack([w,-w])) for x in D if np.abs(x).sum()>1e-9))
r=np.array([1,-1,0.]);
ang=np.degrees(np.arccos(r@w[0]/np.linalg.norm(r)/np.linalg.norm(w[0])))
print('line to line over phase, as color charges: %.4f, turned by %.1f degrees'%(np.linalg.norm(r)/np.linalg.norm(w[0]),ang))
# which turns can hops between sides make? closure of the algebra
def E(i,j):
    m=np.zeros((3,3),complex); m[i,j]=m[j,i]=1; return m
def closure(gens):
    basis=[]
    def add(m):
        m=m-np.trace(m)/3*np.eye(3)
        v=np.concatenate([m.real.ravel(),m.imag.ravel()])
        A=np.array(basis+[v]) if basis else np.array([v])
        if np.linalg.matrix_rank(A,tol=1e-9)>len(basis): basis.append(v); mats.append(m); return True
        return False
    mats=[]
    for g in gens: add(1j*g)
    k=0
    while k<len(mats):
        for j in range(k+1):
            add(mats[k]@mats[j]-mats[j]@mats[k])
        k+=1
    return len(basis)
print('hops between all three pairs make',closure([E(0,1),E(1,2),E(0,2)]),'kinds of turn; between two pairs only',closure([E(0,1),E(1,2)]))
# plain swaps (settings, not rates): a finite set, however often you repeat them
P=[np.eye(3)[list(p)] for p in itertools.permutations(range(3))]
print('plain swaps of whole sides: ',len({tuple((a@b).ravel()) for a in P for b in P}),'settings, closed')
# averaging: rates against settings
from numpy.linalg import eigh
def U(H,t):
    e,v=eigh(H); return (v*np.exp(-1j*e*t))@v.conj().T
duty=np.array([.5,.3,.2]); hs=[E(0,1),E(1,2),E(0,2)]; T0=1.0
goal=U(sum(d*q for d,q in zip(duty,hs)),T0)
for n in (1,10,100,1000):
    s=np.eye(3,dtype=complex); 
    for _ in range(n):
        for d,q in list(zip(duty,hs)): s=U(q,d*T0/n/2)@s
        for d,q in list(zip(duty,hs))[::-1]: s=U(q,d*T0/n/2)@s
    print('switching %4d times a turn: miss of the smooth turn %.2e'%(n,np.abs(s-goal).max()))
psi=np.array([1,0,0],complex); rho=np.outer(psi,psi)
mix=sum(d*(p@rho@p.T) for d,p in zip(duty,[np.eye(3)[[1,0,2]],np.eye(3)[[0,2,1]],np.eye(3)[[2,1,0]]]))
print('averaging settings instead: largest phase link left between sides %.3f, purity %.3f'%(np.abs(mix-np.diag(np.diag(mix))).max(),np.trace(mix@mix).real))
# how many steps a turn does light's own phase need at 1/137, if it can only click? freezing at b=A/(1-cos 2pi/N)
al=1/137.036; b=1/(4*np.pi*al)
for A in (0.78,1.0):
    N=2
    while A/(1-np.cos(2*np.pi/N))<b: N+=1
    print('light: 1/e^2 = %.2f; with A = %.2f at least %d clicks a turn'%(b,A,N))
for als in (1/36.2,):
    print('color at one voxel: beta = 6/g^2 = %.1f'%(6/(4*np.pi*als)))
