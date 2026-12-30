# balanced pattern: one direction (own transfer matrix) and three directions (own plane waves, levels at fixed k)
import numpy as np, itertools
from scipy.linalg import expm
from scipy.optimize import brentq
from scipy.sparse.linalg import eigsh
import scipy.sparse as sp
sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1,-1]).astype(complex)
def T(E,m): return expm(1j*(E*sz)+m*sy) # from -i f' + m b = E f ; +i b' + m f = E b
def T(E,m):
    A=np.array([[1j*E,-1j*m],[1j*m,-1j*E]]); return expm(A)
def lev(K,a,b):
    F=lambda E:(np.trace(T(E,a)@T(E,b))/2).real-np.cos(2*K)
    g=np.linspace(1e-7,.02,400);v=[F(x) for x in g];j=[i for i in range(399) if v[i]*v[i+1]<0][0];return brentq(F,g[j],g[j+1],xtol=1e-16)
print("one direction:")
for M in(.3,1.,2.):
    s=lev(2e-3,M,-M)/2e-3;d=2e-3;o=lev(0,M+d,-M+d)/d
    print("  M %.1f speed %.5f offset %.5f M/sinhM %.5f inertia = offset/speed^2 = %.4f"%(M,s,o,M/np.sinh(M),o/s**2))
# three directions, cubes with sign alternating along x,y,z
al=[np.kron(sz,x) for x in(sx,sy,sz)];be=np.kron(sx,np.eye(2))
def ham(M,d,k,n):
    ev=[i for i in range(-n,n+1) if i%2==0];od=[i for i in range(-n,n+1) if i%2]
    G=np.array(list(itertools.product(ev,repeat=3))+list(itertools.product(od,repeat=3)));D=G[:,None]-G[None]
    with np.errstate(all='ignore'): c=np.where(D%2!=0,2/(1j*np.pi*D),0)
    S=c.prod(2);K=np.pi*G+k
    return np.kron(M*S+d*np.eye(len(G)),be)+sum(np.kron(np.diag(K[:,a]),al[a]) for a in range(3)),G
def small(H):  # smallest |level| by inverse iteration
    P=np.linalg.inv(H);x=np.random.default_rng(0).normal(size=(len(H),4))+0j
    for _ in range(12): x=np.linalg.qr(P@x)[0]
    return np.sort(abs(np.linalg.eigvalsh(x.conj().T@H@x))).mean()
print("three directions (cubes):")
for M in(1.,3.):
    for n in(3,5):
        e=1e-2 if M<2 else 1e-2
        v=small(ham(M,0,np.array([0,0,e]),n)[0])/e;o=small(ham(M,e,np.zeros(3),n)[0])/e
        print("  M %.0f cut-off %d speed %.5f offset %.5f ; (2+offset)/3=%.5f ; drop ratio %.2f ; inertia %.4f"%(M,n,v,o,(2+o)/3,(1-o)/(1-v),o/v**2))
