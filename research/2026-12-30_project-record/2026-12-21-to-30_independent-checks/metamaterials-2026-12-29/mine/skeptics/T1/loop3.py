# T1, own sums 2b: the same first-order sum with N x N blocks, up to the real number of stages. Checked against loop2.py (full matrices).
import numpy as np
from math import pi,log,factorial
from itertools import combinations_with_replacement
e2=4*pi/137.036
def grid(L):
    q=(np.arange(L//2)+0.5)*2*pi/L; P=[];w=[]
    for c in combinations_with_replacement(range(L//2),4):
        m=24
        for x in set(c): m//=factorial(c.count(x))
        P.append(q[list(c)]); w.append(m*16/L**4)
    return np.array(P),np.array(w)
def sig(W0,N,L,e2=e2):
    P,w=grid(L); I=np.eye(N); up=np.eye(N,k=1); s2=(np.sin(P)**2).sum(1); W=W0+(1-np.cos(P)).sum(1); d=w/(4*np.sin(P/2)**2).sum(1)
    S2=(np.sin(P/2)**2).sum(1); C2=(np.cos(P/2)**2).sum(1); T=d.sum(); S=np.zeros((N,N))
    for a in range(0,len(w),500):
        A=W[a:a+500,None,None]*I-up; At=A.transpose(0,2,1); sI=s2[a:a+500,None,None]*I
        Q1=np.linalg.inv(sI+A@At); Q2=np.linalg.inv(sI+At@A)
        f=lambda c,X: np.einsum('i,iab->ab',d[a:a+500]*c[a:a+500],X)
        S+=f(S2,At@Q1)-f(C2,A@Q2)+f(s2/2,Q1+Q2)
    return e2*(2*T*I-S)
def small(W0,N):   # end waves of the bare stack, A=W0-up: left null-ish u, right null-ish v, closed form
    r=W0**np.arange(N); v=r/np.linalg.norm(r); return v[::-1],v       # A v ~ 0 (v_j ~ W0^j), A^T u ~ 0
if __name__=="__main__":
    import importlib.util,sys
    sp=importlib.util.spec_from_file_location("l2","/home/user/audit61/sk/T1/loop2.py"); l2=importlib.util.module_from_spec(sp); sp.loader.exec_module(l2)
    a=sig(0.5,6,8); b=l2.sigma(0.5,6,8)[0]; print("blocks against full matrices, largest miss %.1e"%abs(a-b).max())
    for M in (0.5,1.5,0.369,1.631,0.7,0.8,1.3):
        W0=1-M; print("\nM=%.3f, share %.3f, the ridge near the far copies 1/(3-M)=%.3f"%(M,abs(W0),1/(3-M)))
        for L in (12,16):
          pr=None
          for N in ((20,30,40,50,61) if L==12 else (40,61)):
            S=sig(W0,N,L); u,v=small(W0,N); m0=(1-W0*W0)*W0**N; dm=u@S@v
            # second-to-all orders in the shift: solve the N x N level with mpmath-free trick: det/minor -> use product of bulk share from Toeplitz root
            # bulk share after the force: root z of W0 - z^-1... use middle row of S as a stage-to-stage law
            j=N//2; row=S[j]; 
            f=lambda z: W0-z+sum(row[j+d]*z**d for d in range(-j,N-j) if abs(row[j+d])>1e-15 and abs(d)<12)
            z=W0
            for _ in range(200): z=z+f(z)*0.5
            print("  L=%d N=%d: bare %.2e, first order/bare %.2f = %.4f a stage; jump end to end alone %.2e, that over bare %.2f; share after the force %.4f"%(L,N,m0,dm/m0,dm/m0/N,S[0,-1]*(1-W0*W0),S[0,-1]*(1-W0*W0)/m0,z))
