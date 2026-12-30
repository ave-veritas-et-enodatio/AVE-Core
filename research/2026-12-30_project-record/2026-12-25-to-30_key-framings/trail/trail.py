# An end on Kelvin's foam where every wall swaps a line's two wires, coils round seams of three walls only.
# Second working of point W6 of the check of 2026-12-26 07:26Z, own code. Units: hops (half a beat, 452 J at a voxel spacing of 3.5e-29 m).
# A line is a whole number on a link (voxel, wire) -> (neighbor, other wire). Two links on each wall: A = (i,1)-(j,2), B = (i,2)-(j,1).
import numpy as np, itertools, sys
import scipy.sparse as sp, scipy.sparse.linalg as sla
rng=np.random.default_rng(1)
HOP=452.
# ---- Kelvin's foam as a periodic box of L^3 cubes, two voxels each. lengths in units of half the cube's side
def foam(L):
    pos=[(2*x+o,2*y+o,2*z+o) for x in range(L) for y in range(L) for z in range(L) for o in (0,1)]
    at={p:n for n,p in enumerate(pos)}; M=2*L
    six=[v for v in itertools.product((1,-1),repeat=3)]; four=[tuple(s*2*(k==a) for k in range(3)) for a in range(3) for s in (1,-1)]
    walls=[];idx={}
    for n,p in enumerate(pos):
        for kind,vs in ((6,six),(4,four)):
            for v in vs:
                q=tuple((np.array(p)+v)%M); m=at[q]
                if n<m and (n,m) not in idx: idx[(n,m)]=len(walls); walls.append((n,m,kind))
    nb=[set() for _ in pos]
    for a,b,_ in walls: nb[a].add(b); nb[b].add(a)
    seams=set()
    for a,b,_ in walls:
        for c in nb[a]&nb[b]: seams.add(tuple(sorted((a,b,c))))
    return pos,walls,idx,nb,sorted(seams)
# strengths: a wall's area over its gap, a seam's length over its loop's area, distances in units of the mean spacing of neighbors (edge of a voxel = 1 below)
mean=(8*np.sqrt(6)+6*2*np.sqrt(2))/14
AoverL={6:1.5*np.sqrt(3)/np.sqrt(6)/mean,4:1/(2*np.sqrt(2))/mean}
def cost(kind,push): return 4*np.pi*push/AoverL[kind]      # energy of n lines on one link = cost n^2, in hops
if __name__=='__main__':
    print('one line on one link at 1/137: six-sided wall %.4f hops = %.1f J, four-sided %.4f hops = %.1f J'%(cost(6,1/137.036),HOP*cost(6,1/137.036),cost(4,1/137.036),HOP*cost(4,1/137.036)))
    # ---- A. the rule itself, tried on a box: lines laid by a walk, coils fired at random, then every voxel and random regions are counted
    L=4; pos,walls,idx,nb,seams=foam(L); N=len(pos)
    print('box %d: %d voxels, %.0f walls and %.0f seams a voxel'%(L,N,len(walls)/N,len(seams)/N))
    E=np.zeros((len(walls),2),int)                          # lines on links A and B of each wall, counted from the lower voxel to the higher
    def lay(i,w,j):                                          # one line from (i,w) to (j,other wire); returns the other wire
        if i<j: E[idx[(i,j)],w]+=1                           # w=0 is wire 1 at the lower voxel: link A
        else:   E[idx[(j,i)],1-w]-=1                         # the far end is (j,1-w): link A if 1-w=0
        return 1-w
    v,w=0,0; crossed=np.zeros(len(walls),int)
    for _ in range(400):
        u=rng.choice(sorted(nb[v])); crossed[idx[(min(u,v),max(u,v))]]+=1; w=lay(v,w,u); v=u
    d0=E[:,0]-E[:,1]
    for _ in range(20000):
        t=list(seams[rng.integers(len(seams))]); 
        if rng.random()<.5: t=t[::-1]
        a,ww=t[0],0
        for b in (t[1],t[2],t[0],t[1],t[2],t[0]): ww=lay(a,ww,b); a=b
        assert ww==0
    d=E[:,0]-E[:,1]; print('20,000 coils fired: difference of the two links changed on',int((d!=d0).sum()),'walls; sum changed on',int((E.sum(1)!=0).sum()))
    print('difference odd exactly where the walk crossed an odd number of times:',bool(((d%2)==(crossed%2)).all()))
    out=np.zeros((N,2),int)
    for k,(a,b,_) in enumerate(walls): out[a,0]+=E[k,0]; out[b,1]-=E[k,0]; out[a,1]+=E[k,1]; out[b,0]-=E[k,1]
    print('ends found by counting lines out of each place:',{(int(a),int(b)):int(out[a,b]) for a,b in zip(*np.nonzero(out))},'walk ended at',(int(v),w))
    ok=0;T=2000
    for _ in range(T):
        inside=rng.random(N)<rng.random(); inside[0]=True; inside[v]=False
        skin=sum(d[k] for k,(a,b,_) in enumerate(walls) if inside[a]!=inside[b]); ok+=skin%2
    print('regions with one end of the two inside: %d of %d have an odd difference on their skin'%(ok,T))
