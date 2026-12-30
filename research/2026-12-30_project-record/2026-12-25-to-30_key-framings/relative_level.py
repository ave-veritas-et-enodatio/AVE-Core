# Grant's 12:48 question: is minus geared or locked to plus? What does each lock give, by numbers.
# 1. A level that only counts against the neighbors, through walls both sides share, sums to zero over all voxels, whatever the sizes.
# 2. Does a zero sum already make the electron weightless? Test: an electron wave (two halves, one speed) in cubes at +3 and -1
#    (sum zero, but plus is strong and rare, minus weak and common), against cubes at +1 and -1 in turn.
# 3. Two and two at every corner: are plus and minus then equally many?
# Units: voxel spacing d=1, beat = hbar c/d = 1.
import numpy as np, itertools
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1.,-1.]).astype(complex)
rng=np.random.default_rng(5)
# --- 1
from scipy.spatial import Voronoi
N=400; L=1.0
P=rng.random((N,3)); sh=np.array(list(itertools.product((-1,0,1),repeat=3)))
Q=(P[None]+sh[:,None]).reshape(-1,3); V=Voronoi(Q); base=13*N
walls={}
for (a,b),rv in zip(V.ridge_points,V.ridge_vertices):
    if -1 in rv: continue
    if not(base<=a<base+N or base<=b<base+N): continue
    p=V.vertices[rv]; c=p.mean(0); e=p-c; A=0.5*np.linalg.norm(np.cross(e,np.roll(e,-1,0)).sum(0))
    i,j=a%N,b%N
    if i==j: continue
    g=np.linalg.norm(Q[a]-Q[b])
    key=(min(i,j),max(i,j),round(float(g),9),round(float(A),12)); walls[key]=A/g
x=rng.lognormal(0,1.5,N)                       # any lopsided quantity on the voxels
lev=np.zeros(N); 
for (i,j,_,_),w in walls.items(): lev[i]+=w*(x[i]-x[j]); lev[j]+=w*(x[j]-x[i])
print('1. random foam of',N,'voxels, walls per voxel',2*len(walls)/N)
print('   own value minus its plain mean? size of a level',np.abs(lev).mean(),' sum over all / sum of sizes',lev.sum()/np.abs(lev).sum(),' share of plus voxels',(lev>0).mean(),' skew',(lev**3).mean()/(lev**2).mean()**1.5)
# --- 2
def lowest(pattern,s,offset=0.,cut=4,k=(0,0,0)):
    n=pattern.shape[0]; B=2*np.pi/n
    r=range(-cut,cut+1); G=np.array([g for g in itertools.product(r,repeat=3) if np.dot(g,g)<=cut*cut])
    # Fourier parts of cubes with sharp walls
    F=np.fft.fftn(pattern)/n**3
    def co(q):
        f=F[q[...,0]%n,q[...,1]%n,q[...,2]%n]*np.exp(-1j*np.pi*q.sum(-1)/n)
        return f*np.prod(np.sinc(q/n),-1)
    q=G[:,None]-G[None]; M=s*co(q)+offset*np.eye(len(G)); M=(M+M.conj().T)/2
    p=G*B+np.array(k)
    S=sum(np.kron(np.diag(p[:,j]),m) for j,m in enumerate((sx,sy,sz)))
    T=np.kron(M,np.eye(2)); H=np.block([[S,T],[T.conj().T,-S]])
    return np.sort(np.abs(np.linalg.eigvalsh(H)))[:6]
a=np.indices((2,2,2)); even=np.where(a.sum(0)%2==0,1.,-1.)
lop=-np.ones((2,2,2)); lop[0,0,0]=lop[1,1,1]=3.; lop/=np.sqrt(3)
one=np.zeros((2,2,2)); one[...]=-1/7; one[0,0,0]=1.; one/=np.sqrt((one**2).mean())
print('2. mean, strength, skew: in turn',even.mean(),(even**2).mean()**.5,(even**3).mean(),' three to one',lop.mean().round(12),(lop**2).mean()**.5,(lop**3).mean().round(3),' seven to one',one.mean().round(12),(one**3).mean().round(3))
for cut in (4,5):
    for s in (0.03,0.1,0.3,1.,3.):
        e=lowest(even,s,cut=cut)[:4]; l=lowest(lop,s,cut=cut)[:4]; o=lowest(one,s,cut=cut)[:4]
        print(f'   cut {cut} swing {s:5.2f}: weight in turn {e.max():.2e} | three to one {l.max():.3e} = {l.max()/s**3:.4f} s^3 | seven to one {o.max():.3e} = {o.max()/s**3:.4f} s^3')
    print(f'   cut {cut} offset 0.001 on top: in turn, swing 1: {lowest(even,1.,1e-3,cut=cut)[:4].max():.3e}')
# --- 3
T=set()
V2=V
# corners: each Voronoi vertex touches four voxels
reg={}
for idx,rg in enumerate(V.point_region):
    for v in V.regions[rg]:
        if v>=0: reg.setdefault(v,[]).append(idx)
cor=[tuple(sorted(t)) for v,t in reg.items() if len(t)==4 and np.all((V.vertices[v]>=0)&(V.vertices[v]<1))]
nc=np.zeros(N,int)
for t in cor:
    for u in t: nc[u%N]+=1
print('3. corners per voxel in the random foam',len(cor)/N,' corners each voxel touches: mean',nc.mean(),'from',nc.min(),'to',nc.max())
