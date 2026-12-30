# 1. A whole unit on a seam that three voxels share. 2. The family of charges from two ends and three sides.
# 3. The pull between quarks in tonnes. 4. The price of a line's end when the line's own field is counted.
import numpy as np, itertools
from fractions import Fraction as F
from scipy.spatial import Voronoi
rng=np.random.default_rng(1)
# random foam, periodic: seams = edges of the Voronoi cells; count voxels per seam and per corner
n=400; p=rng.random((n,3)); sh=np.array(list(itertools.product((-1,0,1),repeat=3)))
P=(p[None]+sh[:,None]).reshape(-1,3); own=np.tile(np.arange(n),27); V=Voronoi(P)
seam={}
for (a,b),r in zip(V.ridge_points,V.ridge_vertices):
    if -1 in r: continue
    for u,v in zip(r,r[1:]+r[:1]): seam.setdefault((min(u,v),max(u,v)),set()).update((a,b))
inside=[s for s in seam if all(((V.vertices[list(s)]>0)&(V.vertices[list(s)]<1)).all(1))]
print('seams looked at',len(inside),' voxels on each:',set(len(seam[s]) for s in inside))
corner={}
for s in inside:
    for u in s: corner.setdefault(u,set()).update(seam[s])
print('voxels at a corner (corners fully inside):',np.bincount([len(c) for c in corner.values()])[-3:])
# whole units on seams at random: sum of all voxel counts = 3 x units, so one count is worth 1/3
q=rng.integers(-3,4,len(inside)); cnt={}
for s,x in zip(inside,q):
    for v in seam[s]: cnt[v]=cnt.get(v,0)+int(x)
print('units on seams',q.sum(),' sum of the voxels\' counts',sum(cnt.values()),' ratio',F(sum(cnt.values()),int(q.sum())))
# family: ends n1,n2 (0/1), sides m1,m2,m3 (0/1). Charge = one end counts 1, the other 0, a side counts -1/3 (in the
# mean of the two ends: a half each). Take patterns with an even number of marks.
fam={}
for b in itertools.product((0,1),repeat=5):
    if sum(b)%2: continue
    Q=F(b[0])-F(sum(b[2:]),3); Y=F(b[0]+b[1],2)-F(sum(b[2:]),3)
    fam.setdefault((str(Q),str(Y),b[2:].count(1)),[]).append(b)
for k,v in sorted(fam.items()): print('charge',k[0],' mean of the two ends',k[1],' sides marked',k[2],' ways',len(v))
# pull
e=1.602176634e-19; hbarc=197.3269804
for s in (420,440,460):
    f=(s/1000)**2/(hbarc/1000)*1e9*e/1e-15; print('sqrt tension',s,'MeV:',round(f/1e5,3),'x 10^5 N =',round(f/9.80665/1000,1),'tonnes,',round((s/1000)**2/(hbarc/1000),2),'GeV per fm')
print('line end, whole-turn unit, field outside one radius:',137.035999/8,'x hbar c / radius')
