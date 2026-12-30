"""Own table for footprints along the seams, charge going along. Kelvin's foam, box of L cubes a side (2 voxels, 12 corners, 24 seams a cube).
Corners: points with coordinates a permutation of (0, 1/2, +-1/4) + integers. A seam joins corners sqrt(2)/4 apart; voxel centres: integers and half integers (all three)."""
import os; os.environ["OPENBLAS_NUM_THREADS"]="4"
import itertools, sys, numpy as np
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
L=int(sys.argv[1]); r=.75; rng=np.random.default_rng(5)
base=set()
for p in itertools.permutations((0,2,1)): base.add(p)
for p in itertools.permutations((0,2,3)): base.add(p)
base=sorted(base); assert len(base)==12
M=4*L; corners=[tuple(np.array(b)+4*np.array(c)) for c in itertools.product(range(L),repeat=3) for b in base]; cid={c:i for i,c in enumerate(corners)}
vox=[tuple(4*np.array(c)+s) for c in itertools.product(range(L),repeat=3) for s in (0,2)]; vid={tuple(np.array(v)%M):i for i,v in enumerate(vox)}
near=lambda p,q: ((np.array(q)-p+M/2)%M-M/2)
def voxels_of(c):                                   # centres at distance sqrt5/4 (5 in quarter units squared)
    out=[]
    for d in itertools.product(range(-2,3),repeat=3):
        if d[0]**2+d[1]**2+d[2]**2==5:
            q=tuple((np.array(c)+d)%M)
            if q in vid: out.append(vid[q])
    return sorted(set(out))
V=[voxels_of(c) for c in corners]; assert all(len(v)==4 for v in V)
seams=[]
for i,c in enumerate(corners):
    for d in itertools.product((-1,0,1),repeat=3):
        if sum(x*x for x in d)==2:
            q=tuple((np.array(c)+d)%M)
            if q in cid and cid[q]>i or (q in cid and cid[q]==i): seams.append((i,cid[q],np.array(d)/np.sqrt(2)))
print("voxels",len(vox),"corners",len(corners),"seams",len(seams),"(6 and 12 a voxel)")
place={(i,v):k for k,(i,v) in enumerate((i,v) for i in range(len(corners)) for v in V[i])}; P=len(place)
def parts(ph):
    T=[]
    for e,(a,b,n) in enumerate(seams):
        sh=set(V[a])&set(V[b]); assert len(sh)==3
        T.append([(place[a,u],place[b,v],u==v) for u in sh for v in sh])
    return T
T=parts(0)
def table(s,E,along=True):
    N=P if along else len(corners); q=np.zeros((N,2,N,2),complex); q[range(N),:,range(N),:]=E*np.eye(2)
    for e,(a,b,n) in enumerate(seams):
        S=np.tensordot(n,sig,1)
        for i,j,same in (T[e] if along else [(a,b,True)]):
            rr=r/3 if along else r
            q[j,:,i,:]+=s[e]*(-rr*np.eye(2)+(S if same else 0)); q[i,:,j,:]+=s[e]*(-rr*np.eye(2)-(S if same else 0))
    return q.reshape(2*N,2*N)
nv=len(vox)
for along in (False,True):
    one=np.ones(len(seams))
    for E in ((4*r,) if not along else (1.6,1.75,1.9)):
        sv=np.linalg.svd(table(one,E,along),compute_uv=False); 
        N=P if along else len(corners); lev=lambda sv: (2*N*E-sv.sum())/nv
        l1=lev(sv); D=[lev(np.linalg.svd(table(rng.choice([-1.,1.],len(seams)),E,along),compute_uv=False))-l1 for _ in range(4)]
        t=[ (lambda s: (lev(np.linalg.svd(table(s,E,along),compute_uv=False))-l1)*nv)(np.where(np.arange(len(seams))==w,-1.,1.)) for w in (0,7,50)]
        print("charge along" if along else "half alone  ","E",E,"lowest sv %.4f level a voxel %.4f, chance signs over it %.4f (+-%.4f) -> floor 2D/L = %.4f; one seam over %s"%(sv[-1],l1,np.mean(D),np.std(D),2*np.mean(D)/12,np.round(t,3)))
