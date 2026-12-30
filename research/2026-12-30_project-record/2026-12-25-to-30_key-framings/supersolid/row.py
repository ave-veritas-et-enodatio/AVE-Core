# As row.py, but "thrown out" counts only what leaves both light halves (the leak between the halves is the electron's own weight, not a loss).
import numpy as np
A,B,M=0.633,0.258,14
def D(w):
    m=np.zeros((M,M))
    for s in range(M):
        m[s,s]=w
        if s+1<M: m[s,s+1]=A
        if s>0: m[s,s-1]=B
    return m
def H(w):
    m=np.zeros((2*M,2*M)); m[:M,M:]=D(w); m[M:,:M]=D(w).T; return m
def halves(w):
    u,s,vt=np.linalg.svd(D(w)); L=np.concatenate([np.zeros(M),vt[-1]]); R=np.concatenate([u[:,-1],np.zeros(M)]); return L,R
def run(N,w0,w1,per=20):
    steps=max(600,int(per*N)); dt=N/steps; psi=halves(w0)[0].astype(complex)
    for k in range(steps):
        x=(k+.5)/steps; w=w0+(w1-w0)*(x-np.sin(2*np.pi*x)/(2*np.pi))
        e,U=np.linalg.eigh(H(w)); psi=U@(np.exp(-1j*e*dt)*(U.T@psi))
    L,R=halves(w1); return 1-abs(L@psi)**2-abs(R@psi)**2
for w0,w1,name in ((0.0,0.09,"zero moved by 0.09 beat (all known noise)"),(-0.4,0.4,"zero moved by 0.8 beat (all it bears)")):
    print(name+": "+", ".join("%g beats %.1e"%(N,run(N,w0,w1)) for N in (1,10,30,60,100,200)))
