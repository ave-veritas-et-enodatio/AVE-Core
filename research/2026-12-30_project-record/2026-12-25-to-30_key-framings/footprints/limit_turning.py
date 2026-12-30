# The least inertia at which a voxel's rim doesn't outrun light, and the balance there. Mine: one plain trial state (walls all alike)
# plus one voxel with its 14 walls counted in full. Kelvin's foam, walls alike. Unit: one pair, 194 J at 3.5e-29 m.
import sys, numpy as np
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import fp_quick as q
from scipy.optimize import minimize_scalar
def D2(z=14):                                   # basis and (sum of near halves)^2 in it, total turning 0
    B=[(ns,nt) for nt in range(0,z+1,2) for ns in range(z+1-nt)]; ix={b:i for i,b in enumerate(B)}; X=np.zeros((len(B),)*2)
    for (ns,nt),i in ix.items():
        X[i,i]=.25*(2*ns*nt+3*ns+nt)
        if nt>=2: j=ix[(ns+2,nt-2)]; X[i,j]=X[j,i]=.25*np.sqrt(nt*(nt+1))*np.sqrt((ns+1)*(ns+2))
    return B,ix,X
B,ix,X=D2(); NL=np.diag([float(ns+nt) for ns,nt in B])
F=np.zeros_like(X)
for (ns,nt),i in ix.items():
    if ns+nt<14: j=ix[(ns+1,nt)]; F[i,j]=F[j,i]=-np.sqrt((14-ns-nt)*(ns+1))
def B1(z=14):                                   # the same with one loose half on the voxel, total turning 1/2: L = nt mod 2
    b=[(ns,nt) for nt in range(z+1) for ns in range(z+1-nt)]; jx={c:i for i,c in enumerate(b)}; Y=np.zeros((len(b),)*2); G=np.zeros_like(Y); L_=np.zeros_like(Y)
    for (ns,nt),i in jx.items():
        L=nt%2; LL=L*(L+1); Y[i,i]=.25*(LL+2*ns*nt+3*ns+nt)-(1. if L else 0.); L_[i,i]=ns+nt
        if ns+nt<z: j=jx[(ns+1,nt)]; G[i,j]=G[j,i]=-np.sqrt((z-ns-nt)*(ns+1))
        if nt>=2: j=jx[(ns+2,nt-2)]; Y[i,j]=Y[j,i]=.25*np.sqrt(nt*(nt+1)-LL)*np.sqrt((ns+1)*(ns+2))
        if L==0:
            if ns>=1: j=jx[(ns-1,nt+1)]; Y[i,j]=Y[j,i]=np.sqrt(ns*(nt+3)/4)
            if nt>=1: j=jx[(ns+1,nt-1)]; Y[i,j]=Y[j,i]=np.sqrt((ns+1)*nt/4)
    return Y,G,L_
Y,G,L_=B1()
def low(h,hop,X,F,NL): return np.linalg.eigh(h*F+(2*.75*hop-.75*hop)*NL+hop*X)
def solve(N,r,I):
    hop=q.hop/I; own=.75*hop; lit=2*own; M=14*r
    for _ in range(80):
        E=lambda x: 7*lit*x+N*q.sea(M,2*np.sqrt(x*(1-x)),r)
        x=minimize_scalar(E,bounds=(.02,.5),method='bounded').x; s=2*np.sqrt(x*(1-x)); e=1e-4
        h=-N*(q.sea(M,s+e,r)-q.sea(M,s-e,r))/(2*e)/7
        w,v=low(h,hop,X,F,NL); g=v[:,0]; w1,_=low(h,hop,Y,G,L_)
        pull=w[0]-w1[0]; M=.5*M+.5*(14*r*s+pull)
    w0=np.linalg.eigvalsh(h*F+lit*NL)[0]; back=w0-w[0]; d2=g@X@g
    M0=M-own; dark=-7*4*(.5/(2*M0+2*hop)+.5/(2*M0+4*hop))
    return M,g@NL@g/14,d2,pull,N*dark-E(x)+back
if __name__=="__main__":
    print("   r  inertia  price  lit  <turning^2>  pull  rim speed  rings lower than dark by")
    for r in (.85,1.):
        I=1.
        for _ in range(12): I=.5*np.sqrt(solve(24,r,I)[2])
        for J in (1.,1.04,I):
            M,l,d2,p,m=solve(24,r,J); print(f"{r:5} {J:7.3f} {M:7.2f} {l:.3f} {d2:8.2f} {p:9.2f} {.5*np.sqrt(d2)/J:8.3f} {m:12.2f}")
