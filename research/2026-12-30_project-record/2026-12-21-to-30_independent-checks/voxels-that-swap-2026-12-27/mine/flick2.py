"""Part 4 and 5, more: (a) pull at the short seams growing too: change goes as pull^2/step; (b) one new wall of three with the wrong sign (one inner seam turned over): what it costs at the moment; (c) an end's own price that is not its steps (added, by room or alike)."""
from flick import *
import flick
def lev(vol,S,inner,boost,gin,neg=(),add=0.,byroom=False):
    N=len(vol); H=np.zeros((4*N,4*N),complex); x=np.zeros(N); r=np.sqrt(vol)
    for k,(a,b,w) in enumerate(S):
        A=np.linalg.norm(w); g=A/2/(r[a]*r[b])/K_G; t=.75*g*(boost if k in inner else 1.); g*=gin if k in inner else 1.; z=-1 if k in neg else 1; M=z*g*np.tensordot(w/A,sig,1)@isy
        x[a]+=t*r[b]/r[a]; x[b]+=t*r[a]/r[b]
        for p in range(2): H[4*a+p,4*b+p]-=z*t; H[4*b+p,4*a+p]-=z*t; H[4*a+2+p,4*b+2+p]+=z*t; H[4*b+2+p,4*a+2+p]+=z*t
        H[4*a:4*a+2,4*b+2:4*b+4]+=M; H[4*b+2:4*b+4,4*a:4*a+2]+=M.conj().T; H[4*b:4*b+2,4*a+2:4*a+4]-=M; H[4*a+2:4*a+4,4*b:4*b+2]-=M.conj().T
    x+=add; H[np.arange(4*N),np.arange(4*N)]+=np.repeat(x,4)*np.tile([1,1,-1,-1],N); w=np.linalg.eigvalsh(H); return -np.abs(w).sum()/2+2*x.sum()
x,t,side,f=blocks("evened",24,0); T=[(x[c],t[c]) for c in range(len(t))]; vol,S=table(T,side); rng=np.random.default_rng(1); E0=lev(vol,S,set(),1,1); E3=lev(vol,S,set(),1,1,add=3.)
for c in rng.permutation(len(T))[:3]:
    y,nm=T[c]; cen=rng.dirichlet([3]*4)@y; new=[]
    for k in range(4): q=y.copy(); q[k]=cen; m=list(nm); m[k]=24; new.append((q,m))
    T2=[u for d,u in enumerate(T) if d!=c]+new; v2,S2=table(T2,side); inn=innerof(S2,set(range(len(T2)-4,len(T2)))); one=sorted(inn)[:1]
    print("corner",c,"| step x1e4, pull x1, x10, x100, x1000:",[round(lev(v2,S2,inn,1e4,g)-E0,4) for g in (1,10,100,1000)],"| step x1e6, pull x1000:",round(lev(v2,S2,inn,1e6,1e3)-E0,4),
          "| two new walls of the wrong sign, step x1, 1e2, 1e4:",[round(lev(v2,S2,inn,b,1,one)-lev(v2,S2,inn,b,1),4) for b in (1,1e2,1e4)],"| every end 3 dearer everywhere, step x1e4:",round(lev(v2,S2,inn,1e4,1,add=3.)-E3,4),flush=True)
