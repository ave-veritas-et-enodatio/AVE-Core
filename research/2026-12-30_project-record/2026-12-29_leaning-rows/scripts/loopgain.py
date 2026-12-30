"""One full loop inside a hole, turning number by turning number: a short wave runs out from a spot between the two edges, turns round at the OUTER edge into long waves,
these fall in, meet the INNER edge and come out short again. How many waves come back for each one sent? (Shells in space, answers at one beat each, nothing stepped in time.)
A damper that only short waves feel sits between the place where they are sent and the place where they are read, so there is just one loop.
Outside, waves run off for good (stretched radius). beta2 = mean of (all that comes back - 1)/2 over the two kinds sent (more than no energy, less than no energy): 0 = no gain."""
import sys, numpy as np
from scipy.linalg import solve_banded
from scipy.optimize import brentq
from rows2d import lean
def loop(W,l,z,vmax=1.5,core=0.3,t0=1.05,t1=1.4,L=1.7,cut=None,leanf=None):
    """z = beat + i*growth, in c/W... given in c/R (R = W parts)"""
    om=z/W; n=int(round(L*W)); r=np.arange(n)+0.5; rm=np.arange(1,n)*1.0   # sites, link middles
    v=(lean(rm,W,vmax,core,t0,t1) if leanf is None else leanf(rm/W))
    # stretched radius beyond t1*W
    def st(x):
        y=np.clip((x/W-t1)/(L-t1),0,None); return y
    G=40.0*(L-t1)/3/((L-t1)/3)        # total damping of a wave that goes out and back
    s=lambda x: 1+1j*(G/ (W*(L-t1)))*3*st(x)**2/om
    X=lambda x: x+1j*(G/om)*st(x)**3
    rt=X(r); rmt=X(rm); H=s(r); h=s(rm)
    w=rt**2; wl=rmt**2; cen=l*(l+1)
    # V: phi -> A^T(wl v G phi)/w ; tri-diagonals (sub, dia, sup)
    av=wl*v/2
    Vs=np.zeros(n,complex);Vd=np.zeros(n,complex);Vu=np.zeros(n,complex)
    # link j between j and j+1: d=phi[j+1]-phi[j]; adds av*d to rows j and j+1
    Vd[:-1]-=av/w[:-1]; Vu[:-1]+=av/w[:-1]; Vd[1:]+=av/w[1:]; Vs[1:]-=av/w[1:]
    # Vt: pi -> G^T(wl v A pi)/w, G^T: -x at j, +x at j+1
    Ts=np.zeros(n,complex);Td=np.zeros(n,complex);Tu=np.zeros(n,complex)
    Td[:-1]-=av/w[:-1]; Tu[:-1]-=av/w[:-1]; Td[1:]+=av/w[1:]; Ts[1:]+=av/w[1:]
    # Laplacian
    Ls=np.zeros(n,complex);Ld=np.zeros(n,complex);Lu=np.zeros(n,complex); q=wl/h
    Ld[:-1]-=q/(w*H)[:-1]; Lu[:-1]+=q/(w*H)[:-1]; Ld[1:]-=q/(w*H)[1:]; Ls[1:]+=q/(w*H)[1:]; Ld-=cen/rt**2
    # damper for short waves: -D pi, D = w^-1 S^T gs w S /16, S second difference
    a,b=0.35*W,0.395*W; x=(r-a)/(b-a); gs=np.where((x>0)&(x<1),np.sin(np.pi*np.clip(x,0,1))**2,0)*min(8.0,400/(b-a))
    c=np.zeros(n); c[1:-1]=(gs*r**2)[1:-1]/16
    D={}   # five diagonals
    def add(off,i,val): D.setdefault(off,np.zeros(n)); D[off][i]+=val
    j=np.arange(1,n-1); co=(1.,-2.,1.)
    for p in range(3):
        for q2 in range(3): add(q2-p,j+p-1,co[p]*co[q2]*c[1:-1])
    for o in D: D[o]=D[o]/r**2
    # operator on phi: (-i om + Vt + D)(-i om - V) phi - Lp phi = source ; pi=(-i om - V)phi - s_phi(=0)
    P={-1:-Vs,0:-1j*om-Vd,1:-Vu}; Q={-1:Ts,0:-1j*om+Td,1:Tu}
    for o in D: Q[o]=Q.get(o,0)+D[o]
    M={}
    for o1,q1 in Q.items():
        for o2,p2 in P.items():
            o=o1+o2; t=np.zeros(n,complex)
            i=np.arange(n); k=i+o1; ok=(k>=0)&(k<n); t[ok]=(q1*np.ones(n))[ok]*p2[k[ok]]; M[o]=M.get(o,np.zeros(n,complex))+t
    for o,lo in ((-1,Ls),(0,Ld),(1,Lu)): M[o]=M[o]-lo
    bw=max(abs(o) for o in M); ab=np.zeros((2*bw+1,n),complex)
    for o,m in M.items():
        i=np.arange(n); k=i+o; ok=(k>=0)&(k<n); ab[bw-o,k[ok]]=m[ok]
    # the two short waves on the plateau, lean vmax, at the damper
    qq=cen/(0.375*W)**2
    F=lambda k: 2*np.sqrt(np.sin(k/2)**2+qq/4)
    kp0=2*np.arccos(1/vmax)
    def root(sg):
        k=sg*kp0+0j
        for _ in range(60):
            f=-vmax*np.sin(k)+sg*F(k)-om if sg>0 else -vmax*np.sin(k)-F(k)-om
            df=-vmax*np.cos(k)+sg*np.sin(k)/F(k); k=k-f/df
        return k
    kk={+1:root(1),-1:root(-1)}
    A=(0.303*W,0.348*W); B=(0.408*W,0.442*W)
    def win(rng):
        x=(r-rng[0])/(rng[1]-rng[0]); g=np.where((x>0)&(x<1),np.sin(np.pi*np.clip(x,0,1))**4,0); return g/g.sum()
    wa,wb=win(A),win(B); r0=0.40*W; env=np.exp(-((r-r0)/8.0)**2/2)*(abs(r-r0)<60); mid=0.375*W
    rhs=np.stack([env*np.exp(1j*kk[sg]*(r-mid))/r for sg in (1,-1)],1); Y=solve_banded((bw,bw),ab,rhs)
    T=np.zeros((2,2),complex); vg=lambda k,sg: (-vmax*np.cos(k)+sg*np.sin(k)/F(k)).real; nm={sg:abs(F(kk[sg])*vg(kk[sg],sg)) for sg in (1,-1)}
    leak=0
    for c_,sg in enumerate((1,-1)):
        y=Y[:,c_]*r; ain=(wb*y*np.exp(-1j*kk[sg]*(r-mid))).sum(); aw=(wb*y*np.exp(-1j*kk[-sg]*(r-mid))).sum(); leak=max(leak,abs(aw/ain))
        for d_,s2 in enumerate((1,-1)): T[d_,c_]=(wa*y*np.exp(-1j*kk[s2]*(r-mid))).sum()/ain*np.sqrt(nm[s2]/nm[sg])
    return T,leak
def beta2(T): return ((abs(T)**2).sum()-2)/4
if __name__=='__main__':
    for W in (2000,8000,32000):
        for l in (0,1,2,3,5,8):
            out=[]
            for z in (1.0,0.3,0.1,0.03,0.01,0.003):
                T,k=loop(W,l,z); out.append('%8.4g'%beta2(T))
            print('W=%6d l=%d  beat 1 .3 .1 .03 .01 .003: gain %s | norms kept %.4f %.4f leak %.0e'%(W,l,' '.join(out),abs(T[0,0])**2-abs(T[1,0])**2,abs(T[1,1])**2-abs(T[0,1])**2,k),flush=True)
