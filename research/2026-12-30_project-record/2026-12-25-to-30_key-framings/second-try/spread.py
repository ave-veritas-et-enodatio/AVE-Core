# how much do voxel sizes differ in a foam without order? pure chance, and none nearer than 0.8 (unit: side of a cube with one voxel's room)
import numpy as np, time
from scipy.spatial import Voronoi, ConvexHull, cKDTree
t0=time.time(); rng=np.random.default_rng(7)
def vols(P,L):
    n=len(P); sh=np.array([(i,j,k) for i in(-1,0,1) for j in(-1,0,1) for k in(-1,0,1)])*L
    order=np.argsort(np.abs(sh).sum(1)); A=np.concatenate([P+s for s in sh[order]])
    m=((A>-3.2)&(A<L+3.2)).all(1); idx=np.where(m)[0]; B=A[m]
    first=np.searchsorted(idx,np.arange(n)); V=Voronoi(B); out=[]
    for i in range(n):
        r=V.regions[V.point_region[first[i]]]
        out.append(ConvexHull(V.vertices[r]).volume)
    return np.array(out),V
def rsa(n,L,d):
    P=[]; 
    while len(P)<n:
        Q=rng.random((4000,3))*L
        for q in Q:
            if P:
                D=np.abs(np.array(P)-q); D=np.minimum(D,L-D)
                if (np.einsum('ij,ij->i',D,D)<d*d).any(): continue
            P.append(q)
            if len(P)==n: break
    return np.array(P)
def show(name,vs):
    v=np.concatenate(vs); s=v**(1/3)
    print(f'{name}: {len(v)} voxels, room mean {v.mean():.4f}, room spread {v.std()/v.mean():.3f}, side spread {s.std()/s.mean():.3f}, rms/mean of side {np.sqrt((s**2).mean())/s.mean():.4f}, cube-root of mean room / mean side {v.mean()**(1/3)/s.mean():.4f}')
n=1000; L=n**(1/3)
show('pure chance',[vols(rng.random((n,3))*L,L)[0] for _ in range(4)])
F=[rsa(n,L,0.8) for _ in range(3)]
show('as they fell (0.8)',[vols(P,L)[0] for P in F])
print('sec',round(time.time()-t0,1))
print('15 percent: rms/mean =',round((1+.15**2)**.5,4),'; range 7.3 to 12.2 about its middle: +-',round((12.2-7.3)/(12.2+7.3)*100,1),'percent, top over bottom',round(12.2/7.3,2))
