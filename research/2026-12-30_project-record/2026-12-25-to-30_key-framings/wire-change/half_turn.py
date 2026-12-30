# Does an end that changes wires at a foam wall get exactly half a turn about the line straight across it?
# Own check of the foam swaps note of 2026-12-25, 16:58 Pacific. Only the turn at one wall, not the count of electrons.
# A line's end sits in a voxel, its partner's end at one of the voxel's corners. The two leans are half a unit
# of spin: at corner direction r they are the state along r (wire 1) or against r (wire 2).
# Crossing a wall keeps the partner's end at its corner, so r goes from "seen from A" to "seen from B".
import numpy as np
from scipy.spatial import Voronoi
S=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
I=np.eye(2,dtype=complex)
dot=lambda v:sum(a*s for a,s in zip(v,S))
P=lambda r,w:(I+w*dot(r))/2                       # w=+1 wire 1, w=-1 wire 2
def wall(A,B,corners):
    n=(B-A)/np.linalg.norm(B-A); W=np.zeros((2,2),complex); C=W.copy(); cos=[]
    for c in corners:
        ra=(c-A)/np.linalg.norm(c-A); rb=(c-B)/np.linalg.norm(c-B); cos.append(ra@n)
        m=P(rb,+1)@P(ra,+1); W+=m/np.sqrt(np.trace(m@m.conj().T).real)      # stays in its wire
        m=P(rb,-1)@P(ra,+1); C+=m/np.sqrt(np.trace(m@m.conj().T).real)      # changes wires
    part=lambda M:(np.trace(M)/2,np.array([np.trace(M@s)/2 for s in S]))
    out={}
    for k,M in (("walks on",W),("changes wires",C)):
        a,v=part(M); along=v@n; rest=v-along*n
        out[k]=(a,along,np.linalg.norm(rest))
    return out,np.mean(cos),len(corners)
# 1. Kelvin's foam: bcc centers
g=[np.array(p,float) for x in range(-2,3) for y in range(-2,3) for z in range(-2,3) for p in ((x,y,z),(x+.5,y+.5,z+.5))]
def run(pts,name,inside):
    V=Voronoi(np.array(pts)); res=[]
    for (a,b),vs in zip(V.ridge_points,V.ridge_vertices):
        if -1 in vs or not(inside(pts[a]) and inside(pts[b])): continue
        o,c,k=wall(np.array(pts[a]),np.array(pts[b]),V.vertices[vs]); res.append((o,c,k))
    print(f"{name}: {len(res)} walls")
    w=max(abs(o['walks on'][1])/k for o,c,k in res)
    t=max(abs(o['changes wires'][1]/k-.5) for o,c,k in res)
    q=np.array([(o['changes wires'][0]/o['changes wires'][1]).real for o,c,k in res])
    r=np.array([o['changes wires'][2]/abs(o['changes wires'][1]) for o,c,k in res])
    print(f"   walks on: largest part about the wall's line {w:.1e} (a half turn would be 0.5 a corner)")
    print(f"   changes wires: each corner gives 0.5 about the wall's line, off by at most {t:.1e}")
    print(f"   part without a turn against the half turn: middle {np.median(q):.3f}, from {q.min():.3f} to {q.max():.3f}; about lines in the wall: middle {np.median(r):.3f}")
    return res
res=run(g,"Kelvin's foam",lambda p:max(abs(p))<1.1)
for k in (4,6): print("   walls with",k,"corners:",np.round(np.mean([(o['changes wires'][0]/o['changes wires'][1]).real for o,c,kk in res if kk==k]),4),"by hand:",round({6:np.sqrt(.6),4:np.sqrt(.8)}[k],4))
rng=np.random.default_rng(5); tot=0
for s in range(5):
    p=rng.random((1200,3)); r=run(list(p),f"voxels thrown by chance {s+1}",lambda q:min(q)>.12 and max(q)<.88); tot+=len(r)
print("walls without order in all:",tot)
hop=1.054571817e-34*2.99792458e8/(2*3.5e-29)
print(f"\none hop at 3.5e-29 m {hop:.0f} J; an end 28 to 41 hops = {28*hop:.0f} to {41*hop:.0f} J = 14 to 20.5 beats")
print(f"moves win back 33.3 hops = {33.3*hop:.0f} J (ordered), 51 to 56 = {51*hop:.0f} to {56*hop:.0f} J (uneven)")
print(f"an electron's 8.187e-14 J against that: 1 part in {33.3*hop/8.187e-14:.1e}")
