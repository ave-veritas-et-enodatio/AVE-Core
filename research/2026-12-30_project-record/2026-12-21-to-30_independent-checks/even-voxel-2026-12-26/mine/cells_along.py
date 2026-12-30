"""Every pattern of seam signs that repeats with the cube (2 voxels, 12 corners, 24 seams; 2^13 up to turning corners over), Kelvin's corner net, for the ways of C7.
kind: own (both charges in one voxel), mix, near (charges in neighboring voxels). 4 wave numbers (8 with their opposites)."""
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys, itertools, numpy as np
from multiprocessing import Pool
kind=sys.argv[1]; r=.75
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
base=sorted({p for q in ((0,2,1),(0,2,3)) for p in itertools.permutations(q)}); cid={c:i for i,c in enumerate(base)}
BC=[tuple(4*np.array(c)+s) for c in itertools.product(range(-2,3),repeat=3) for s in (0,2)]
def vox(c): return sorted(tuple(np.array(v)-c) for v in BC if sum((np.array(v)-c)**2)==5)       # offsets from the corner
place={(i,v):k for k,(i,v) in enumerate((i,v) for i,c in enumerate(base) for v in vox(np.array(c)))}; P=len(place); assert P==48
seams=[]
for i,c in enumerate(base):
    for d in itertools.product((-1,0,1),repeat=3):
        if sum(x*x for x in d)==2 and tuple(d)>(0,0,0):
            q=np.array(c)+d; j=cid.get(tuple(q%4)); 
            if j is not None: seams.append((i,j,np.array(d)))
assert len(seams)==24
uc=.0446 if kind=="near" else 0.; E={"own":1.75,"near":3*(r+uc),"mix":3*r}[kind]
waves=[np.array(k)*np.pi/2/4 for k in ((1,1,1),(1,1,-1),(1,-1,1),(-1,1,1))]
F=[]; fix=np.zeros((P,2,P,2),complex); fix[range(P),:,range(P),:]=E*np.eye(2)
if uc:
    for i,c in enumerate(base):
        vs=vox(np.array(c))
        for v in vs:
            for w in vs:
                if v!=w: fix[place[i,v],:,place[i,w],:]-=uc*np.eye(2)
for k in waves:
    G=[]
    for i,j,d in seams:
        S=np.tensordot(d/np.sqrt(2),sig,1); f=np.exp(1j*k@d); A={v:place[i,v] for v in vox(np.array(base[i]))}; B={tuple(np.array(v)+d):place[j,v] for v in vox(np.array(base[j]))}
        sh=sorted(set(A)&set(B)); assert len(sh)==3; wa=[v for v in A if v not in sh][0]; wb=[v for v in B if v not in sh][0]
        same=[(A[u],B[u]) for u in sh]; oth=[(A[u],B[v]) for u in sh for v in sh if u!=v]; en=[(A[wa],B[v]) for v in sh]+[(A[u],B[wb]) for u in sh]
        pr={"own":[(*x,1.) for x in same],"near":[(*x,1/3) for x in oth+en],"mix":[(*x,2/3) for x in same]+[(*x,1/3) for x in en]}[kind]
        m=np.zeros((P,2,P,2),complex)
        for a,b in [(A[u],B[v]) for u in sh for v in sh]: m[b,:,a,:]-=r/3*f*np.eye(2); m[a,:,b,:]-=r/3*np.conj(f)*np.eye(2)
        for a,b,w in pr: m[b,:,a,:]+=w*f*S; m[a,:,b,:]-=w*np.conj(f)*S
        G.append(m.reshape(2*P,2*P))
    F.append(np.array(G))
fx=fix.reshape(2*P,2*P)
# a tree of seams set to +1: turning corners over does the rest
par=list(range(12)); 
def find(x):
    while par[x]!=x: x=par[x]
    return x
free=[]
for e,(i,j,_) in enumerate(seams):
    a,b=find(i),find(j)
    if a==b: free.append(e)
    else: par[a]=b
assert len(free)==13
def one(n):
    s=np.ones(24); s[[e for b,e in enumerate(free) if n>>b&1]]=-1
    return 2*E*P/2-np.mean([np.linalg.svd(fx+np.tensordot(s,G,1),compute_uv=False).sum() for G in F])/2     # a voxel
if __name__=="__main__":
    with Pool(8) as p: L=np.array(p.map(one,range(2**13),64))
    o=np.sort(L-L[0]); print(kind,"all plus %.4f a voxel; lowest others"%L[0],np.round(o[:12],4),"highest %.3f"%o[-1])
