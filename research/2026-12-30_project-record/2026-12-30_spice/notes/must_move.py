"""Does something have to move for light to run? Nets picked at random, by matrices, without a circuit.
Taken for granted: parts that stay as they are, small signal, no supply. Tried first: parts that only hold strain.
Only capacitors (strain), tied by resistors and ideal windings: every net just settles, none rings. That is a known theorem for such circuits.
With coils (a flow) nets ring. With gyrators and no coils they ring, too, and behind a gyrator something spins (a flywheel, a biased ferrite) or a supply feeds it."""
import numpy as np
from scipy.linalg import eig
rng=np.random.default_rng(1889)
def psd(n,k=None): a=rng.normal(size=(n,k or n)); return a@a.T
def rings(S,tol=1e-7): return bool((np.abs(S.imag)>tol*np.abs(S).max()).any())
def net(kind,n):
    m=n+rng.integers(0,4); T=rng.normal(size=(m,n))                                    # windings: m walls that hang on n free voltages
    C=T.T@np.diag(rng.uniform(.1,10,m))@T; G=T.T@psd(m,rng.integers(1,m+1))@T          # farads, siemens (resistors, some of them missing)
    if kind=='strain only': return -eig(G,C,right=False)
    if kind=='strain and gyrators': A=rng.normal(size=(n,n)); return -eig(A-A.T,C,right=False)
    if kind=='strain and coils': K=psd(n); w=eig(K,C,right=False); return np.sqrt(-w+0j)
if __name__=='__main__':
    for kind in('strain only','strain and coils','strain and gyrators'):
        N=10000; r=sum(rings(net(kind,int(rng.integers(2,9)))) for _ in range(N)); print('%-20s %5d of %d nets ring'%(kind,r,N))
    c1,c2,g=2.,3.,.5; s=eig(np.array([[0,g],[-g,0]]),np.diag([c1,c2]),right=False); print('two capacitors (2 F, 3 F) and one gyrator (0.5 S): beat %.5f rad/s, by hand g/sqrt(C1 C2) = %.5f'%(np.abs(s.imag).max(),g/np.sqrt(c1*c2)))
