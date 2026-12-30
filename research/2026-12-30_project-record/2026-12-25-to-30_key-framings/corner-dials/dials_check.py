# Independent look at the simple math behind "one shaft, two dials" and the braid rule at a foam's corner.
import cmath, math
from itertools import permutations, product
def rot(axis,ang):
    n=math.sqrt(sum(a*a for a in axis)); x,y,z=[a/n for a in axis]; c,s=math.cos(ang/2),math.sin(ang/2)
    return ((c-1j*z*s,(-1j*x-y)*s),((-1j*x+y)*s,c+1j*z*s))
def mul(A,B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in (0,1)) for j in (0,1)) for i in (0,1))
def app(A,v): return (A[0][0]*v[0]+A[0][1]*v[1],A[1][0]*v[0]+A[1][1]*v[1])
def dist(A,B): return max(abs(A[i][j]-B[i][j]) for i in (0,1) for j in (0,1))
seams=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
def ang(a,b): return math.degrees(math.acos(sum(p*q for p,q in zip(a,b))/3))
print("angle between two seams: %.4f degrees"%ang(seams[0],seams[1]))
T=2*math.pi/3
worst=0
for a,b in permutations(seams,2):
    A,B=rot(a,T),rot(b,T); worst=max(worst,dist(mul(A,mul(B,A)),mul(B,mul(A,B))))
print("aba=bab for a third of a turn, all 12 pairs, largest miss %.1e"%worst)
for deg in (90,108,120,180):
    th=math.radians(deg); print("click %3d degrees fits axes %.2f degrees apart"%(deg,math.degrees(math.acos(0.5*(1/math.tan(th/2)**2-1)))))
A=rot(seams[0],T); I=((1,0),(0,1)); m=mul(A,mul(A,A)); print("three clicks at one port = minus one:",dist(m,((-1,0),(0,-1)))<1e-12)
W=lambda u,v:u**8+14*u**4*v**4+v**8
X=lambda u,v:u**12-33*u**8*v**4-33*u**4*v**8+v**12
t=lambda u,v:u*v*(u**4-v**4)
u,v=0.6+0.2j,-0.3+0.7j; print("tie chi^2 = W^3 - 108 t^4, miss %.1e"%abs(X(u,v)**2-W(u,v)**3+108*t(u,v)**4))
def rounds(path,f):
    tot=0; p=f(*path[0])
    for s in path[1:]:
        q=f(*s); tot+=cmath.phase(q/p); p=q
    return tot/(2*math.pi)
def arc(axis,ang,start,n=4000): return [app(rot(axis,ang*k/n),start) for k in range(n+1)]
z0=(1+0j,0j)                         # half unit points along one of the three axes
# in one go: half a turn about that same axis
p=arc((0,0,1),math.pi,z0); print("straight through: rounds against the seams %.3f, between the axes %.3f"%(abs(rounds(p,W)),abs(rounds(p,X))))
# click by click: a third about one seam, then a third back about another
res=set()
for a,b in permutations(seams,2):
    for s in ((1,1),(1,-1)):
        p1=arc(a,s[0]*T,z0); p2=arc(b,s[1]*T,p1[-1])
        r=[rounds(q,f) for q in (p1,p2) for f in (W,X)]
        res.add(tuple(round(x,3) for x in r))
print("click by click (first click W, chi; second click W, chi):",sorted(res))
near=min(abs(X(*s)) for s in arc(seams[0],T,z0)); print("smallest chi on the way through a click %.4f, smallest W %.4f"%(near,min(abs(W(*s)) for s in arc(seams[0],T,z0))))
P=1769; print("joules:",[round(P*x) for x in (0.205,0.210,0.202,0.161,0.212,0.0592,0.0007,1.3214,1.1165)])
