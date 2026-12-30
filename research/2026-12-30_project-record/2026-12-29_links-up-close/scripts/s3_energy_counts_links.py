"""Does energy E at distance x from a cut count for 2 pi E x/(hbar c) nats of links?
One chain with next to no weight, ground state, cut in the middle. Then a little noise in the shape of a smooth
bump at distance x is mixed in (a mixture, not a push: a push changes no count at all). Exact covariance matrices,
many digits, because far places have almost pure noise. Compare the change of the count with the energy put in.
Known curve for an endless-wave line of whole length Lam with walls: dS/dE = 2 Lam sin(pi x/Lam), near the cut 2 pi x."""
from mpmath import mp, mpf, matrix, eigsy, sqrt, log, pi, sin, exp, diag
import sys
mp.dps=90
N=30; w0=mpf('1e-6')
def chain(n,free_mid=None):
    K=matrix(n,n)
    for i in range(n):
        K[i,i]=w0**2+2
        if i+1<n: K[i,i+1]=K[i+1,i]=-1
    return K
K=chain(2*N); E,U=eigsy(K); w=[sqrt(e) for e in E]
X=matrix(2*N,2*N); P=matrix(2*N,2*N)
for i in range(2*N):
    for j in range(i,2*N):
        sx=sum(U[i,k]*U[j,k]/w[k] for k in range(2*N))/2; sp=sum(U[i,k]*U[j,k]*w[k] for k in range(2*N))/2
        X[i,j]=X[j,i]=sx; P[i,j]=P[j,i]=sp
def S(XA,PA):
    n=XA.rows; e,V=eigsy(XA); R=matrix(n,n)
    for i in range(n):
        for j in range(i,n):
            v=sum(V[i,k]*V[j,k]*sqrt(e[k]) for k in range(n)); R[i,j]=R[j,i]=v
    M=R*PA*R; M=(M+M.T)/2; nu2=eigsy(M,eigvals_only=True); s=mpf(0)
    for q in nu2:
        nu=sqrt(q); d=nu-mpf(1)/2
        if d>mpf(10)**(-mp.dps+15): s+=(nu+.5)*log(nu+.5)-d*log(d)
    return s
def sub(M): 
    A=matrix(N,N)
    for i in range(N):
        for j in range(N): A[i,j]=M[N+i,N+j]
    return A
XA,PA=sub(X),sub(P); S0=S(XA,PA); Lam=2*N+1
print(f"chain of {2*N} places, count across the middle {mp.nstr(S0,10)} nats")
print("   x    width   dS/dE (sum)   2 Lam sin(pi x/Lam)   2 pi x    sum/curve")
eta=mpf(10)**(-30)
for x0,wd in ((6,2.0),(8,2.5),(10,3.0),(14,3.5),(18,3.5)):
    v=[exp(-((i+1-mpf('0.5'))-x0)**2/(2*mpf(wd)**2)) for i in range(N)]
    # noise in the momenta only: energy = 1/2 eta sum v^2
    dE=eta*sum(q*q for q in v)/2; PB=PA.copy()
    for i in range(N):
        for j in range(N): PB[i,j]+=eta*v[i]*v[j]
    r1=(S(XA,PB)-S0)/dE
    # noise in the places: energy = 1/2 eta v K v
    KA=sub(K); dE2=eta*sum(v[i]*KA[i,j]*v[j] for i in range(N) for j in range(N))/2; XB=XA.copy()
    for i in range(N):
        for j in range(N): XB[i,j]+=eta*v[i]*v[j]
    r2=(S(XB,PA)-S0)/dE2
    ref=2*Lam*sin(pi*x0/Lam)
    print(f"{x0:5.0f} {wd:6.1f}   {mp.nstr(r1,7):>9s} / {mp.nstr(r2,7):<9s}  {mp.nstr(ref,7):>10s}   {mp.nstr(2*pi*x0,6):>8s}   {mp.nstr(r1/ref,5)} / {mp.nstr(r2/ref,5)}")
