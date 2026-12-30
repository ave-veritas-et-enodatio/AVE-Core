"""Kelvin's corner net: does the plane that cuts a seam in half meet no corner, turn the net into itself, hold the three voxels round the seam, and cut every 4- and 6-ring in two halves?"""
import itertools, numpy as np
R=3
base={p for q in ((0,2,1),(0,2,3)) for p in itertools.permutations(q)}; isc=lambda x: tuple(np.mod(x,4)) in base
pts=[np.array(p) for p in itertools.product(range(-4*R,4*R+1),repeat=3) if isc(np.array(p))]
D=[np.array(d) for d in itertools.product((-1,0,1),repeat=3) if sum(x*x for x in d)==2]
nb=lambda c:[c+d for d in D if isc(c+d)]
seams=[(c,c+d) for c in pts if max(abs(c))<=3 for d in D if isc(c+d)]
for a,b in seams:
    d=b-a; m=(a+b)@d                       # plane x.d = m/2
    assert all(2*(p@d)!=m for p in pts)
    ref=lambda x: x-d*((2*(x@d)-m)//2) if (2*(x@d)-m)%2==0 else None
    for p in pts[::7]: q=ref(p); assert q is not None and isc(q)
    # signs of the three voxels: centres 4Z^3 or +2
    v=[np.array(c)*4+s for c in itertools.product(range(-3,4),repeat=3) for s in (0,2)]; sh=[x for x in v if ((x-a)@(x-a))==5 and ((x-b)@(x-b))==5]; assert len(sh)==3 and all(2*(x@d)==m for x in sh)
rings=set()
def walk(path,n):
    if len(path)==n:
        if any((path[0]==x).all() for x in nb(path[-1])): rings.add(frozenset(map(tuple,path)))
        return
    for x in nb(path[-1]):
        if not any((x==y).all() for y in path): walk(path+[x],n)
for c in base: 
    for n in (4,6): walk([np.array(c)],n)
cut=[]
for ring in rings:
    rp=[np.array(x) for x in ring]; E=[(p,q) for p in rp for q in rp if ((p-q)@(p-q))==2]; good=0
    for p,q in E:
        d=q-p; m=(p+q)@d; side=[2*(x@d)>m for x in rp]; good+= sum(side)*2==len(rp) and sum((2*(x@d)>m)!=(2*(y@d)>m) for x,y in E)==4
    cut.append((len(rp),good==len(E)))
print("seams tried",len(seams),"all planes free of corners; rings",{k:cut.count(k) for k in set(cut)})
