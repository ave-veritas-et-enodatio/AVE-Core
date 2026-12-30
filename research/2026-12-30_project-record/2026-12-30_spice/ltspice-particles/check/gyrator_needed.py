"""Can the electron's law be built from coils, capacitors and ideal windings only?
Such a net is the same both ways. In numbers: write d(psi)/dt = X psi with real psi (every entry a volt or an ampere). There must be a sign for each
independent combination, +1 volt-like, -1 ampere-like, collected in a matrix P (symmetric, P P = 1), so that every X ties volts to amperes only:
P X = - X P. Look for such a P. If none exists the law needs gyrators: parts that are not the same both ways, like a biased ferrite."""
import numpy as np
s0=np.eye(2); sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1,-1]).astype(complex); k=np.kron
def real(M): return np.block([[M.real,-M.imag],[M.imag,M.real]])          # complex matrix acting on (Re, Im)
def find(Xs,tries=400):
    n=len(Xs[0]); I=np.eye(n); A=[]
    for X in Xs: A.append(np.kron(I,X.T)+np.kron(X,I))                      # P X + X P = 0, P written as a long vector (rows first)
    T=np.zeros((n*n,n*n)); 
    for i in range(n):
        for j in range(n): T[i*n+j,j*n+i]=1
    A.append(np.eye(n*n)-T); u,s,v=np.linalg.svd(np.vstack(A)); N=v[np.sum(s>1e-9):]
    if len(N)==0: return 0,None
    # among the symmetric answers, is there one whose square is 1? Its square is a sum; try the span at random and by projection
    rng=np.random.default_rng(1)
    for t in range(tries):
        P=(rng.normal(size=len(N))@N).reshape(n,n); w,V=np.linalg.eigh(P)
        if abs(w).min()<1e-9: continue
        Q=V@np.diag(np.sign(w))@V.T
        if max(abs(Q@X+X@Q).max() for X in Xs)<1e-9 and abs(Q@Q-I).max()<1e-9: return len(N),Q
    return len(N),None
def law(alphas,beta,copies=False,volt=True):
    """d psi/dt = -alpha d/dx psi - i beta m psi - i V psi : the matrices that have to tie volts to amperes"""
    n=len(beta); X=[real(a) for a in alphas]+[real(-1j*beta)]
    if volt: X.append(real(-1j*np.eye(n)))
    if copies: X=[np.kron(x,np.eye(2)) for x in X]
    return X
D3=[k(sx,s) for s in (sx,sy,sz)]; b3=k(sz,s0)
for name,X in (('one direction, with a voltage (the line in this kit)',law([sx],sz)),
               ('three directions, no voltage',law(D3,b3,volt=False)),
               ('three directions, with a voltage',law(D3,b3)),
               ('three directions, with a voltage, every line doubled',law(D3,b3,copies=True))):
    d,P=find(X); print('%-58s %2d real amounts, %s'%(name,len(X[0]),'coils, capacitors and windings are enough' if P is not None else 'NOT possible without gyrators (%d candidate directions)'%d))
