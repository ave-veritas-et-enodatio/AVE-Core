# T1, own sums 2: light's force at first order on a stack (time as a row, Feynman's rule for light, 1/137 at the parts), electron at rest.
# Done by brute force with full matrices (4N x 4N) so that no algebra by hand goes wrong. L^4 offset grid by symmetry.
import numpy as np
from math import pi,log,factorial
from itertools import combinations_with_replacement, product
e2=4*pi/137.036
g=[np.array(x,complex) for x in ([[0,0,0,-1j],[0,0,-1j,0],[0,1j,0,0],[1j,0,0,0]],[[0,0,0,-1],[0,0,1,0],[0,1,0,0],[-1,0,0,0]],[[0,0,-1j,0],[0,0,0,1j],[1j,0,0,0],[0,-1j,0,0]],[[0,0,1,0],[0,0,0,1],[1,0,0,0],[0,1,0,0]])]
I4=np.eye(4); g5=(g[0]@g[1]@g[2]@g[3]).real+0j
for i in range(4):
    for j in range(4): assert np.allclose(g[i]@g[j]+g[j]@g[i],2*(i==j)*I4)
Pp=(I4+g5)/2; Pm=(I4-g5)/2
def D(k,W0,N):
    A=(W0+np.sum(1-np.cos(k)))*np.eye(N)-np.eye(N,k=1)
    return np.kron(np.eye(N),1j*sum(np.sin(k[i])*g[i] for i in range(4)))+np.kron(A,Pm)+np.kron(A.T,Pp)
def sigma(W0,N,L):
    # Sigma(0) = e2 [ tadpole/.. - sum V G V D ], sign fixed by: action psi-bar(D+..)psi, link U=exp(i e A)
    # link term: -(1/2)[(1-g)U + (1+g)U^+]: first order vertex V_mu(k)= -(1/2)[(1-g) i e^{ik/2} - (1+g) i e^{-ik/2}] = (sin(k/2) + i g cos(k/2)) for in/out at total momentum k (half sum)
    # effective D_eff = D + tad - < V G V > (from expanding exp(-S): D_eff = D + <S2> - <V G V>), both vertices at half sum k/2; momentum flips sign of A only
    q=(np.arange(L//2)+0.5)*2*pi/L; S=np.zeros((4*N,4*N),complex); T=0.
    for c in combinations_with_replacement(range(L//2),4):
        m=24
        for x in set(c): m//=factorial(c.count(x))
        k=q[list(c)]; w=m*16/L**4; d=1/np.sum(4*np.sin(k/2)**2); T+=w*d
        # average over signs of k and permutations by projecting afterwards on I and g5 only (mass-like part)
        G=np.linalg.inv(D(k,W0,N))
        for mu in range(4):
            V=np.kron(np.eye(N),np.sin(k[mu]/2)*I4+1j*np.cos(k[mu]/2)*g[mu]); S+=w*d*V@G@V
    # mass-like parts: trace with Pm and Pp for each pair of stages
    S=S.reshape(N,4,N,4); Sm=np.einsum('aibj,ji->ab',S,Pm)/2; Spp=np.einsum('aibj,ji->ab',S,Pp)/2
    return e2*(0.5*4*T*np.eye(N)-Sm.real), e2*(0.5*4*T*np.eye(N)-Spp.real), e2*0.5*4*T
if __name__=="__main__":
    import sys
    # check on a single stage: plain rows with W0=0: known critical shift 0.3257 e2 (4 x tadpole .1549/2=.3098)
    for L in (8,12,16,20): 
        N=1; q=None
        def D1(k): return 1j*sum(np.sin(k[i])*g[i] for i in range(4))+np.sum(1-np.cos(k))*I4
        tot=0;T=0
        for c in combinations_with_replacement(range(L//2),4):
            m=24
            for x in set(c): m//=factorial(c.count(x))
            k=(np.array(c)+0.5)*2*pi/L; w=m*16/L**4; d=1/np.sum(4*np.sin(k/2)**2); T+=w*d; G=np.linalg.inv(D1(k))
            for mu in range(4):
                V=np.sin(k[mu]/2)*I4+1j*np.cos(k[mu]/2)*g[mu]; tot+=w*d*np.trace(V@G@V).real/4
        print("check plain rows L=%d: tadpole %.4f (0.3098), all %.4f (0.3257)"%(L,2*T,2*T-tot))
    L=12
    for M in (0.5,1.5,0.3,1.7,0.8,1.0,1.2):
        W0=1-M; print("\nM=%.1f share |1-M|=%.2f"%(M,abs(W0)))
        prev=None
        for N in (4,6,8,10,12,14):
            A=W0*np.eye(N)-np.eye(N,k=1); Sm,Sp,tad=sigma(W0,N,L)
            m0=np.linalg.svd(A,compute_uv=False)[-1]; U,s,Vh=np.linalg.svd(A); dm=(U[:,-1]@Sm@Vh[-1]); m1=np.linalg.svd(A+Sm,compute_uv=False)[-1]
            print("  N=%2d bare %.3e first order dm %.3e ratio %.3f | whole matrix %.3e | corner tie Sigma(1,N) %.2e / Sigma(N,1) %.2e, middle diag shift %.4f"%(N,m0,dm,dm/m0 if m0>0 else 0,m1,Sm[0,-1],Sm[-1,0],Sm[N//2,N//2]), "" if prev is None else " share a stage: bare %.3f whole %.3f corner %.3f"%((m0/prev[0])**.5 if prev[0]>0 else 0,(m1/prev[1])**.5,abs((abs(Sm[0,-1])+abs(Sm[-1,0]))/prev[2])**.5)); prev=(m0,m1,abs(Sm[0,-1])+abs(Sm[-1,0]))
