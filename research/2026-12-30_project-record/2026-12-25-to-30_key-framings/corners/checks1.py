import numpy as np, itertools, time
from kelvin_corner import *
from scipy.optimize import brentq
# (1) light's cap on the steps of a bare half: where the k^4 part of a long wave's energy squared goes through nought
def bend(r,d,k=.05):
    d=np.array(d,float)/np.linalg.norm(d)
    f=lambda k: (np.sort(np.abs(np.linalg.eigvalsh(bare(k*d,r,4*r))))[0]/k/(4/3))
    return f(2*k)-f(k)
for d in ((1,0,0),(1,1,0),(1,1,1),(2,1,0)): print('long waves outrun light from r =',d,round(brentq(lambda r:bend(r,d),.4,1.4),4))
# (2) charge stuck in one voxel: the half on that voxel's skin (24 corners, 3 seams each)
R0=np.array([p for p in {tuple(np.round(np.array(q)*s,6)) for q in itertools.permutations((0,.5,1)) for s in itertools.product((1,-1),repeat=3)}])/np.sqrt(.5)
D=R0[None]-R0[:,None]; far=np.linalg.norm(D,axis=2); m=len(R0); assert m==24
def skin(r,M,p=1.):
    H=np.zeros((4*m,4*m),complex)
    for i in range(m):
        H[4*i:4*i+4,4*i:4*i+4]+=M*np.kron(sz,s0)
        for j in range(m):
            if abs(far[i,j]-1)<1e-6: H[4*i:4*i+4,4*j:4*j+4]+=-r*np.kron(sz,s0)-1j*p*np.kron(sx,sig(D[i,j]))
    return H
low=[(np.abs(np.linalg.eigvalsh(skin(.75,M))).min(),M) for M in np.linspace(0,3.2,321)]
print('stuck in one voxel: least level at any price (its own pairs), and that price',min(low))
# (3) from which share on does the charge going along make it light (own=1-2x.., other two alike)
def lightest(own,oth,r=.75):
    v=[np.abs(np.linalg.eigvalsh(comp(np.zeros(3),r,M,own=own,oth=oth))).min() for M in np.linspace(.6,2.4,181)]
    return min(v)
