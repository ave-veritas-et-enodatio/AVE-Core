import numpy as np, itertools, math, json, collections
from scipy.spatial import cKDTree
a=4/math.sqrt(2)
base=np.array([[1,1,1],[3,7,5],[5,3,7],[7,5,3]])/8.0
def frac_net(b):
    return np.array([x+np.array(n)+np.array(c) for n in itertools.product(range(-3,4),repeat=3) for c in [(0,0,0),(.5,.5,.5)] for x in b])
S=frac_net(base); T=cKDTree(S); dn=math.sqrt(2)/4
adj={i:[] for i in range(len(S))}
for i,j in T.query_pairs(dn+1e-6): adj[i].append(j); adj[j].append(i)
def bfs(src,maxd):
    dist={src:0}; q=collections.deque([src])
    while q:
        x=q.popleft()
        if dist[x]==maxd: continue
        for y in adj[x]:
            if y not in dist: dist[y]=dist[x]+1; q.append(y)
    return dist
def partners(i):
    di=bfs(i,5); res=[]
    def paths(x):
        if x==i: return [[i]]
        out=[]
        for y in adj[x]:
            if y in di and di[y]==di[x]-1: out+=[p+[x] for p in paths(y)]
        return out
    for t,dd in di.items():
        if dd!=5: continue
        sp=paths(t)
        for trip in itertools.combinations(sp,3):
            inner=[set(p[1:-1]) for p in trip]
            if len(set(p[1] for p in trip))==3 and not (inner[0]&inner[1] or inner[0]&inner[2] or inner[1]&inner[2]): res.append(t); break
    return res
near=[i for i in range(len(S)) if np.all(np.abs(S[i]-0.5)<1.3)]
cent=[]
for i in near:
    for t in partners(i): cent.append((S[i]+S[t])/2)
C=np.unique(np.round(np.array(cent),6),axis=0)
Cm=np.unique(np.round(np.mod(C,1),6),axis=0)
print('cell centres, in cube sides, within one cube:',len(Cm)); print(Cm*8)
print('spheres within one cube (x8):'); print(np.unique(np.round(np.mod(S,1),6),axis=0)*8)
# candidate: mirror image by inversion through the origin: -base mod 1
inv=np.unique(np.round(np.mod(-frac_net(base),1),6),axis=0)
print('inverted net (x8):'); print(inv*8)
print('centres == inverted net:', Cm.shape==inv.shape and np.allclose(Cm,inv))
# handedness by a proper invariant: sign of the screw along a fourfold-type helix is awkward; use the test above only
