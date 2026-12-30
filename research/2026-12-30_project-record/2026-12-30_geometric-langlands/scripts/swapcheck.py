"""Check, in whole numbers, why light's two hands run equally fast on the one-handed net.
Spheres at x go to cells at -x (point inversion), contacts to rings, rings to contacts.
M(e,e',T) = +1/-1/0 : contact e'+T is on the edge of the ring that the partner of contact e goes through."""
import itertools, numpy as np
from srsnet import *
def latt(p):   # split a point (sixteenths) into standard representative + lattice vector
    return reduce_pt(p)
# --- spheres of one primitive cell
verts=sorted({latt(tuple(2*c for c in v))[0] for v in V8})
assert len(verts)==4
# --- contacts: oriented once, from the end that comes first
contacts={}   # midpoint representative (sixteenths) -> (direction vector in eighths)
for v in V8:
    for w in neighbours(v):
        mid=tuple(v[i]+w[i] for i in range(3))           # in sixteenths (doubled eighths /... mid*2)
        r,_=latt(mid)
        d=tuple(w[i]-v[i] for i in range(3))
        if r not in contacts: contacts[r]=d
cm=sorted(contacts); cv=[np.array(contacts[m]) for m in cm]
assert len(cm)==6
# --- rings with their middles
allr=set()
for v in V8: allr|=ten_rings_through(v)
rings={}
for r in allr:
    P=[np.array(p) for p in ORDER[r]]
    s=sum(P); assert all((2*c)%10==0 for c in s)          # middle in sixteenths is whole
    mid=tuple(int(2*c//10) for c in s)
    rep,T=latt(mid)
    shift=np.array(T)//2
    rings.setdefault(rep,[p-shift for p in P])
rm=sorted(rings); print("contacts per primitive cell",len(cm)," rings per primitive cell",len(rm))
assert len(rm)==6
# is every ring's middle minus a contact's middle?
inv={m:latt(tuple(-c for c in m)) for m in cm}
print("point inversion sends the 6 contact middles onto the 6 ring middles:",sorted(v[0] for v in inv.values())==rm)
# --- incidence, exact
def oriented_boundary(loop,normal):
    """contacts round the loop with sign, loop turned right-handed about 'normal'"""
    c=sum(loop)/len(loop); area=np.zeros(3)
    for i in range(len(loop)): area+=np.cross(loop[i]-c,loop[(i+1)%len(loop)]-c)
    if area@normal<0: loop=loop[::-1]
    assert abs(area@normal)>1e-9
    out=[]
    for i in range(len(loop)):
        a,b=loop[i],loop[(i+1)%len(loop)]
        mid=tuple(int(x) for x in a+b); rep,T=latt(mid)
        j=cm.index(rep); s=int(np.sign((b-a)@cv[j]))
        assert (b-a==s*cv[j]).all()
        out.append((j,T,s))
    return out
M={}
for i,m in enumerate(cm):
    rep,T0=inv[m]                       # ring middle = -m = rep+T0
    loop=[p+np.array(T0)//2 for p in rings[rep]]
    # partner of contact i runs from cell(-start) to cell(-end): direction -cv ; ring is turned about it
    for j,T,s in oriented_boundary(loop,-cv[i].astype(float)):
        M[(i,j,T)]=s
print("entries of M:",len(M),"(6 rings x 10 contacts)")
# swap rule: contact e'(=j)+T on ring partner of e(=i)  <->  contact e(=i)+T' on ring partner of e'(=j)
# positions: ring(-x_i), contact x_j+T : separation x_j+T+x_i ; the mirror statement has the same separation, so T'=T
anti=all(M.get((j,i,T),0)==-s for (i,j,T),s in M.items())
sym =all(M.get((j,i,T),0)== s for (i,j,T),s in M.items())
print("M(e',e) = -M(e,e') for every pair, in whole numbers:",anti,"   (with + instead:",sym,")")
import pickle; pickle.dump((cm,[tuple(int(x) for x in v) for v in cv],M,verts),open("M.pkl","wb"))
# --- waves
a=1.0; d=a/(2*np.sqrt(2)); X=np.array(cm)/16.0
def Mk(k):
    A=np.zeros((6,6),complex)
    for (i,j,T),s in M.items(): A[i,j]+=s*np.exp(1j*(k@(X[j]+np.array(T)/16.0+X[i])))
    return A
rng=np.random.default_rng(1); worst=0; worst_disp=0
for _ in range(5000):
    k=rng.uniform(-1,1,3)*4*np.pi
    s=np.linalg.svd(Mk(k),compute_uv=False); w2=s**2
    worst=max(worst,abs(s[0]-s[1])/max(s[0],1e-9), s[2]/max(s[0],1e-9))
    Xx=np.sqrt(2)*k*d; c=np.cos(Xx); f=30-24*c.prod()-2*np.cos(2*Xx).sum()
    worst_disp=max(worst_disp,abs(w2[0]-f)/30)
print("5000 random wave vectors: largest difference between the two waves (relative) %.1e; against the project's formula %.1e"%(worst,worst_disp))
