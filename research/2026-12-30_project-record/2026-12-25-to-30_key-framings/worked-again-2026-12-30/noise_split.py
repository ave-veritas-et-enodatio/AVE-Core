"""Light's own noise in one of our voxels (Kelvin's foam), split by level. Lumped, lossless, small signal.
Wall: C = eps x area / distance. Seam: L = mu x area of the loop round it / its length. Quantum rule borrowed: half a beat for each level."""
import numpy as np, itertools
w=1e-31; a=(2*w**3)**(1/3)                      # bcc cube edge, two voxels in it
hbar=1.054571817e-34; c=2.99792458e8
rng=np.random.default_rng(1)
# voxel centres: bcc. walls of a voxel at 0: 6 square ones toward (a,0,0), 8 six-sided toward (a/2)(1,1,1)
N=[np.array(v,float) for v in itertools.product((-.5,.5),repeat=3)]+[np.array(v,float) for v in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]
half=[v for v in N if tuple(v)>tuple(-v)]       # one of each pair: 7 walls a voxel
edge=a/ (2*2**.5)                               # edge length of the truncated octahedron
Ahex=3*3**.5/2*edge**2; Asq=edge**2
def C(v): 
    d=np.linalg.norm(v)*a
    return (Ahex if abs(np.linalg.norm(v)-3**.5/2)<1e-9 else Asq)/d
# seams: triangles of three voxels that touch each other pairwise, one per triangle of centres {0,u,v}
key=lambda p:tuple(np.round(p*2).astype(int))
T={}
for u in N:
    for v in N:
        d=v-u
        if key(d) in {key(n) for n in N} and key(u)<key(v):
            tri=[np.zeros(3),u,v]
            m=min(tri,key=key); t=sorted([key(p-m) for p in tri]); T[tuple(t)]=1
tris=list(T); print('walls',len(half),'seams',len(tris))
idx={key(v):i for i,v in enumerate(half)}
def link(p,q,k):                               # current link from p to q written on the 7 walls, with the phase of its start
    d=q-p; s=1
    if key(d) in idx: i=idx[key(d)]; r=p
    else: i=idx[key(-d)]; r=q; s=-1
    return i,s*np.exp(1j*k@(r*a))
def levels(k):
    B=np.zeros((len(tris),7),complex); Li=np.zeros(len(tris))
    for j,t in enumerate(tris):
        P=[np.array(x)/2 for x in t]
        for p,q in ((P[0],P[1]),(P[1],P[2]),(P[2],P[0])):
            i,z=link(p,q,k); B[j,i]+=z
        area=np.linalg.norm(np.cross(P[1]-P[0],P[2]-P[0]))/2*a*a
        Li[j]=edge/area
    Ci=np.array([1/np.sqrt(C(v)) for v in half])
    M=(B.conj().T*Li)@B; M=Ci[:,None]*M*Ci[None,:]
    return np.sqrt(np.maximum(np.linalg.eigvalsh(M),0))*c
G=2*np.pi/a*np.array([[0,1,1],[1,0,1],[1,1,0]])  # reciprocal lattice of bcc
n=14; acc=np.zeros(7); cnt=0
for ijk in itertools.product(range(n),repeat=3):
    k=((np.array(ijk)+.5)/n)@G
    acc+=np.sort(levels(k)); cnt+=1
E=.5*hbar*acc/cnt
print('per level, joules:',[f'{x:.3e}' for x in E]); print(f'all {E.sum():.3e}, two light levels {E[1:3].sum():.3e}, four fast ones {E[3:].sum():.3e}')
k=2*np.pi/(20*w)*np.array([1,0,0]); l=levels(k); print('20 voxels a wave, lag of the two light levels in percent:',100*(1-l[1:3]/(c*np.linalg.norm(k))))
