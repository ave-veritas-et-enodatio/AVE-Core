# Plain cubes with one direction of depth: what light's force (1/137) does to first order. Continuous time, light in 3 directions, same on every stage.
# Sigma(k) = e2 * int d3p/(2pi)3 [ sgnlike(H_p) - sum_i V_i sgnlike(H_p) V_i ] /(2Q(|eps|+Q)), (Feynman gauge, zero beat), V_i=dH/dk_i at the middle. Tadpole scales every hop alike.
import numpy as np, sys
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1.,-1]).astype(complex); s0=np.eye(2)
G=[np.kron(sx,s) for s in (sx,sy,sz)]+[np.kron(sy,s0),np.kron(sz,s0)]
e2=4*np.pi/137.036
def slab(k,m,N,scale=1.):
    H=np.zeros((4*N,4*N),complex); on=sum(scale*np.sin(k[i])*G[i] for i in range(3))+(m+scale*np.cos(k).sum())*G[4]; hop=.5*G[4]+G[3]/2j
    for i in range(N):
        H[4*i:4*i+4,4*i:4*i+4]=on
        if i+1<N: H[4*i:4*i+4,4*i+4:4*i+8]=hop; H[4*i+4:4*i+8,4*i:4*i+4]=hop.conj().T
    return H
def kronN(A,N): return np.kron(np.eye(N),A)
def sigma(k0,m,N,n,ks):
    # returns Sigma at each k in ks (list of vectors near k0), p grid symmetric around k0
    g=(np.arange(n)+.5)/n*2*np.pi-np.pi; out=[np.zeros((4*N,4*N),complex) for _ in ks]; d3=1/n**3
    P=np.array(np.meshgrid(g,g,g,indexing='ij')).reshape(3,-1).T+k0
    for p in P:
        eps,U=np.linalg.eigh(slab(p,m,N))
        for j,k in enumerate(ks):
            q=p-k; Q=np.sqrt((4*np.sin(q/2)**2).sum())
            F=(U*(np.sign(eps)/(2*Q*(abs(eps)+Q))))@U.conj().T
            R=F.reshape(N,4,N,4); T=F.copy()
            for i in range(3):
                V=np.cos((p[i]+k[i])/2)*G[i]-np.sin((p[i]+k[i])/2)*G[4]
                T-= np.einsum('ab,xbyc,cd->xayd',V,R,V).reshape(4*N,4*N)
            out[j]+=e2*d3*T
    return out
