# T1, own sums 2d: is the far-off part of the sum good at 1e-19? then: weight and stages with the force on, whole matrix, 40 digits
import numpy as np, importlib.util
from mpmath import mp, matrix, mpf, inverse, lu_solve
sp=importlib.util.spec_from_file_location("l4","/home/user/audit61/sk/T1/loop4.py"); l4=importlib.util.module_from_spec(sp); sp.loader.exec_module(l4)
mp.dps=40
N=61
for W,s2 in ((1.5,1e-3),(-0.45,0.02),(0.9,1.1),(1.3,0.4)):
    A=W*np.eye(N)-np.eye(N,k=1); Q=np.linalg.inv(s2*np.eye(N)+A@A.T); B=A.T@Q
    Am=matrix(N,N)
    for i in range(N):
        Am[i,i]=mpf(W)
        if i+1<N: Am[i,i+1]=mpf(-1)
    X=Am*Am.T
    for i in range(N): X[i,i]+=mpf(s2)
    Qm=inverse(X); Bm=Am.T*Qm
    print("W=%.2f s2=%.3f: corner %.6e / exact %s ; other corner %.6e / %s"%(W,s2,B[0,-1],mp.nstr(Bm[0,N-1],7),B[-1,0],mp.nstr(Bm[N-1,0],7)))
def weight(W0,N,kind="even",n=16):
    S=l4.sig(W0,N,kind,n); 
    def low(use):
        A=matrix(N,N)
        for i in range(N):
            for j in range(N): A[i,j]=mpf(float(S[i,j])) if use(i,j) else mpf(0)
            A[i,i]+=mpf(W0)
            if i+1<N: A[i,i+1]-=1
        # inverse power steps for the smallest singular value
        v=matrix(N,1)
        for i in range(N): v[i]=mpf(1)
        for _ in range(3):
            u=lu_solve(A.T,v); x=lu_solve(A,u); nx=mp.sqrt(sum(t*t for t in x)); v=x/nx
        y=A*v; return float(mp.sqrt(sum(t*t for t in y)))
    return low(lambda i,j:True), low(lambda i,j:abs(i-j)<=N//2)
E0=1.9733e24
from math import log
for M,Ns in ((0.5,(61,69)),(1.5,(50,56,61,66)),(1.562,(61,74)),(0.438,(74,85))):
    for N in Ns:
        a,b=weight(1-M,N); print("time even M=%.3f N=%d: bare %.3g eV | with light's force %.3g eV | the same without the straight jumps over half the stack %.3g eV"%(M,N,(1-(1-M)**2)*abs(1-M)**N*E0,a*E0,b*E0),flush=True)
