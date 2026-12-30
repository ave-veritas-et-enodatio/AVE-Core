"""The one-handed three-contact net (srs), its ten-rings and its cells, built from geometry only.
Lengths in units of the cubic repeat a; contact length d = a/(2 sqrt 2).
Everything about what touches what is kept in whole numbers."""
import itertools, numpy as np
from collections import defaultdict
# srs vertices: Wyckoff 8a of I4_132, in eighths of a
V8 = [(1,1,1),(3,7,5),(7,5,3),(5,3,7)]
V8 = V8 + [tuple((c+4)%8 for c in v) for v in V8]       # body centring
VSET = set(V8)
def is_vertex(p): return tuple(c%8 for c in p) in VSET
STEPS = [s for s in itertools.product((-2,0,2),repeat=3) if sum(c*c for c in s)==8]  # length sqrt8/8 = a/(2 sqrt2)
def neighbours(p):
    return [tuple(np.add(p,s)) for s in STEPS if is_vertex(tuple(np.add(p,s)))]
def ten_rings_through(p):
    """all closed walks of ten different vertices through p that are shortest rings"""
    rings=set()
    def go(path):
        last=path[-1]
        if len(path)==10:
            if p in neighbours(last):
                rings.add(frozenset(path)); ORDER.setdefault(frozenset(path),tuple(path))
            return
        for q in neighbours(last):
            if q in path: continue
            # cannot get back in time?
            if max(abs(q[i]-p[i]) for i in range(3))>2*(10-len(path)): continue
            go(path+[q])
    go([p]); return rings
ORDER={}
BCC=[np.array(v) for v in ((-4,4,4),(4,-4,4),(4,4,-4))]
def reduce_pt(p2):
    """translate a point given in sixteenths (doubled eighths) by the bcc lattice to a standard place"""
    p=np.array(p2)
    best=None
    B=np.array([2*b for b in BCC]).T                 # in sixteenths
    n=np.floor(np.linalg.solve(B,p)+1e-9).astype(int)
    q=p-B@n
    return tuple(int(x) for x in q), tuple(int(x) for x in B@n)
if __name__=="__main__":
    for v in V8: assert len(neighbours(v))==3
    allr=set()
    for v in V8: allr|=ten_rings_through(v)
    print("ten-rings through one vertex:",len(ten_rings_through(V8[0])))
