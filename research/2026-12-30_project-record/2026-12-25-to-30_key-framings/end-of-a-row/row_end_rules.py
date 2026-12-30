"""Rows of voxels, one whole unit of turning each, worked exactly. Two kinds of link between neighbours across a wall with line n:
   rolling         H = S_i . (R_n S_j),   R_n = half a turn about n   (link r = s.n)
   grown together  H = S_i . S_j                                      (link r = 1)
 and the wall gives a voxel that the line newly reaches its unit BY ITSELF: lying straight across the wall (no turning about n).
 Asked: what happens to the half unit at the end when the row grows by one voxel (a step of the electron), when a row of two is made
 from nothing (a pair), and when a row is cut in the middle (also a pair)? By hand: step = r s.n, pair made = s.n r s.n, cut = r.
"""
import numpy as np
from functools import reduce
s=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex); one=np.eye(2)
L=np.zeros((3,3,3),complex)                       # spin 1 in the basis x,y,z: (S_a)_bc = -i eps_abc
for a,b,c in ((0,1,2),(1,2,0),(2,0,1)): L[a,b,c]=-1j; L[a,c,b]=1j
dot=lambda n:np.tensordot(n,s,1)
def op(o,i,N): return reduce(np.kron,[np.eye(3)]*i+[o]+[np.eye(3)]*(N-i-1))
def low4(ns,roll):
    N=len(ns)+1; H=np.zeros((3**N,)*2,complex)
    for i,n in enumerate(ns):
        R=2*np.outer(n,n)-np.eye(3) if roll else np.eye(3)
        for a in range(3):
            for b in range(3):
                if abs(R[a,b])>1e-14: H+=R[a,b]*op(L[a],i,N)@op(L[b],i+1,N)
    e,v=np.linalg.eigh(H); return e,v[:,:4]
def labelled(ns,roll):                              # ideal row: product of s_a and links, end labels first and last
    psi=s.transpose(1,0,2)                          # [alpha, a1, x]
    psi=psi.reshape(2,3,2)
    for n in ns:
        r=dot(n) if roll else one
        psi=np.einsum('apx,xy,byz->apbz',psi,r,s); psi=psi.reshape(2,-1,2)
    P=psi.transpose(1,0,2).reshape(psi.shape[1],4)
    e,Q=low4(ns,roll); u,_,vh=np.linalg.svd(Q.conj().T@P); return Q@u@vh, e
def share(M):                                       # M: 2x2 table; how much is plain, how much half turned about n
    return M
def parts(M,n):
    M=M/np.linalg.norm(M); return abs(np.trace(M))**2/2, abs(np.trace(dot(n)@M))**2/2
rng=np.random.default_rng(3)
def rnd(k): v=rng.normal(size=(k,3)); return v/np.linalg.norm(v,axis=1)[:,None]
for roll in (True,False):
    w={'step':[],'made':[],'cut':[]}; amp=[]
    for _ in range(12):
        N=5; ns=rnd(N); n=ns[-1]
        A,_=labelled(ns[:-1],roll); B,_=labelled(ns,roll)
        T=B.conj().T@np.kron(A,n[:,None]); T=T.reshape(2,2,2,2)        # (a',b',a,b)
        t=np.einsum('abac->bc',T)/2; amp.append(np.linalg.norm(t)/np.sqrt(2)); w['step'].append(parts(t,n))
        P,_=labelled(ns[:1],roll); D=(P.conj().T@np.kron(ns[0],ns[0])).reshape(2,2).conj(); w['made'].append(parts(D,ns[0]))
        big,_=labelled(ns,roll); a,_=labelled(ns[:2],roll); b,_=labelled(ns[3:],roll); n=ns[2]
        X=np.kron(a,b).conj().T@big; X=X.reshape(2,2,2,2,2,2)          # (al,be,ga,de | al',de')
        c=np.einsum('abcdad->bc',X)/4; w['cut'].append(parts(c,n))
    print('rolling       ' if roll else 'grown together',{k:(f'plain {np.min([x[0] for x in v]):.3f} to {np.max([x[0] for x in v]):.3f}',f'half turn {np.min([x[1] for x in v]):.3f} to {np.max([x[1] for x in v]):.3f}') for k,v in w.items()},f'step keeps {np.mean(amp):.2f} of its bare strength')
