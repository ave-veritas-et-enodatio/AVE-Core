# The footprint balance with the right law for a flywheel near light's speed. Mine, rough: a plain state for walls and ends, and one voxel
# with its 14 walls in full. Kelvin's foam, walls alike, steps r of a pair. Unit: one pair, 194 J at 3.5e-29 m; one beat = 14/3 pairs.
# A voxel's cost of turning f(J): slow law J(J+1)/2I, or a ring of weight m (beats) with its rim at d/2: root(m^2+4J(J+1))-m.
import sys, numpy as np
from math import comb
from scipy.optimize import minimize_scalar
from scipy.stats import binom, poisson
import fp_quick as q
b=14/3; Z=14; NMAX=44
def slow(I): return lambda j2: b*.5*np.maximum(j2,0)/I
def ring(m): return lambda j2: b*(np.sqrt(m*m+4*np.maximum(j2,0))-m)
JJ=np.arange(0,NMAX+1)/2; J2=JJ*(JJ+1)                     # J by index 2J
P=np.zeros((NMAX+1,NMAX+1)); P[0,0]=1                      # P[n,2J]: n halves at random add up to J
def add(p):                                                # one more half at random
    out=np.zeros_like(p); J=JJ; up=(J+1)/(2*J+1); out[1:]+= (p*up)[:-1]; out[:-1]+=(p*(1-up))[1:]; return out
for n in range(NMAX): P[n+1]=add(P[n])
def basis0():                                              # 14 walls, near and far halves together at rest
    B=[(ns,nt) for nt in range(0,Z+1,2) for ns in range(Z+1-nt)]; ix={c:i for i,c in enumerate(B)}; X=np.zeros((len(B),)*2); F=np.zeros_like(X)
    for (ns,nt),i in ix.items():
        X[i,i]=.25*(2*ns*nt+3*ns+nt)
        if nt>=2: j=ix[(ns+2,nt-2)]; X[i,j]=X[j,i]=.25*np.sqrt(nt*(nt+1))*np.sqrt((ns+1)*(ns+2))
        if ns+nt<Z: j=ix[(ns+1,nt)]; F[i,j]=F[j,i]=-np.sqrt((Z-ns-nt)*(ns+1))
    return X,F,np.array([float(ns+nt) for ns,nt in B]),np.array([nt==0 for ns,nt in B])
def basis1():                                              # the same with one loose half on the voxel
    B=[(ns,nt) for nt in range(Z+1) for ns in range(Z+1-nt)]; ix={c:i for i,c in enumerate(B)}; Y=np.zeros((len(B),)*2); G=np.zeros_like(Y)
    for (ns,nt),i in ix.items():
        L=nt%2; LL=L*(L+1); Y[i,i]=.25*(LL+2*ns*nt+3*ns+nt)-(1. if L else 0.)
        if ns+nt<Z: j=ix[(ns+1,nt)]; G[i,j]=G[j,i]=-np.sqrt((Z-ns-nt)*(ns+1))
        if nt>=2: j=ix[(ns+2,nt-2)]; Y[i,j]=Y[j,i]=.25*np.sqrt(nt*(nt+1)-LL)*np.sqrt((ns+1)*(ns+2))
        if L==0:
            if ns>=1: j=ix[(ns-1,nt+1)]; Y[i,j]=Y[j,i]=np.sqrt(ns*(nt+3)/4)
            if nt>=1: j=ix[(ns+1,nt-1)]; Y[i,j]=Y[j,i]=np.sqrt((ns+1)*nt/4)
    return Y+.75*np.eye(len(B)),G,np.array([float(ns+nt) for ns,nt in B])
X0,F0,N0,S0=basis0(); Y1,G1,N1=basis1()
e0,V0=np.linalg.eigh(X0); e1,V1=np.linalg.eigh(Y1)
def index2J(e): t=np.round(np.sqrt(1+4*np.maximum(e,0))-1).astype(int); assert abs(t/2*(t/2+1)-e).max()<1e-6; return t
t0,t1=index2J(e0),index2J(e1)
def solve(N,r,f,kap=.57,pairs="triplet",ends=True,it=60,full=False):
    fJ=f(J2); fbar=P@fJ                                    # cost of n halves at random
    M=14*r*.97; lam=0.; own=fbar[8]-fbar[7]
    for k in range(it):
        ne=poisson.pmf(np.arange(16),lam) if ends else np.eye(16)[0]
        ne=ne/ne.sum()
        g=sum(ne[a]*fbar[a:a+Z+1] for a in range(16))      # n walls lit, with the ends' halves on top, at random
        g1=sum(ne[a]*fbar[a+1:a+Z+2] for a in range(16))
        E=lambda x: binom.pmf(np.arange(Z+1),Z,x)@g+N*q.sea(M,2*np.sqrt(x*(1-x)),r)
        x=minimize_scalar(E,bounds=(.02,.5),method='bounded',options=dict(xatol=1e-7)).x; s=2*np.sqrt(x*(1-x))
        pm=binom.pmf(np.arange(Z+1),Z,x); own=pm@(g1-g)
        lam1=(q.sea(M+1e-3,s,r)-q.sea(M-1e-3,s,r))/2e-3; lamn=N*lam1
        Mn=14*r*s
        M=.5*M+.5*Mn; lam=.5*lam+.5*lamn if ends else 0.
    h=-N*(q.sea(M,s+1e-4,r)-q.sea(M,s-1e-4,r))/2e-4/7      # pull on each wall's flip
    # f with the ends' halves at random on top of a given J
    feff=np.zeros(NMAX+1)
    for t in range(0,NMAX-15):
        p=np.zeros(NMAX+1); p[t]=1; tot=0
        for a in range(16): tot+=ne[a]*(p@fJ); p=add(p)
        feff[t]=tot
    H0=h*F0+np.diag(own*N0)+V0@np.diag(feff[t0])@V0.T
    w0=np.linalg.eigvalsh(H0)[0]
    Hm=(h*F0+np.diag(own*N0))[np.ix_(S0,S0)]+np.diag(g[N0[S0].astype(int)]); wm=np.linalg.eigvalsh(Hm)[0]
    H1=h*G1+np.diag(own*N1)+V1@np.diag(feff[t1])@V1.T; w1=np.linalg.eigvalsh(H1)[0]
    back=wm-w0; pull=own-(w1-w0); cm=own-kap*pull; M0=M-cm
    if pairs=="triplet": dark=-28*(.5/(2*M0+fJ[2])+.5/(2*M0+2*fJ[2]))
    else: dark=-28*(.25/(2*M0)+.75/(2*M0+2*fJ[2]))
    Efull=pm@g-own*lam+N*q.sea(M,s,r)
    lead=N*dark-Efull+back
    return (lead,x,M,M0,own,pull,back,lam,N*dark,Efull) if full else lead
if __name__=="__main__":
    print("slow law; the other thread has -0.47 at 0.5, 1.98 at 0.8, 3.04 at 1.045, 4.77 at 2 (24 kinds)")
    print(" I      lead(trip) lead(sing)   lit   price  bare  own  pull  back  ends")
    for I in (.5,.8,1.045,2,5,10):
        t=solve(24,.85,slow(I),full=True); u=solve(24,.85,slow(I),pairs="singlet")
        print(f"{I:6.3f} {t[0]:9.2f} {u:9.2f}   {t[1]:.3f} {t[2]:6.2f} {t[3]:6.2f} {t[4]:5.2f} {t[5]:5.2f} {t[6]:5.2f} {t[7]:5.2f}")
    print("right law; weight m in beats (903 J each at 3.5e-29 m)")
    for m in (0,.25,.5,1,2,3,4.2,8,12.4,20,40):
        t=solve(24,.85,ring(m),full=True); u=solve(24,.85,ring(m),pairs="singlet")
        print(f"{m:6.2f} {t[0]:9.2f} {u:9.2f}   {t[1]:.3f} {t[2]:6.2f} {t[3]:6.2f} {t[4]:5.2f} {t[5]:5.2f} {t[6]:5.2f} {t[7]:5.2f}")
