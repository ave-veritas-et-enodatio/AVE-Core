# (6) the table of section 7 with my own matrices: how the charge changes voxel, own pairs, price, next level, contact
import numpy as np
from kelvin_corner import *
from scipy.optimize import brentq, minimize_scalar
def build(q,r,M,step,pair,rw=0.):
    """step, pair: share with which the charge ends in one of the two OTHER voxels round the seam (0: stays, 1/3: all three alike)."""
    N=16*n; H=np.zeros((N,N),complex); idx=lambda i,a:4*(4*i+a)
    for i in range(n):
        for a in range(4):
            H[idx(i,a):idx(i,a)+4,idx(i,a):idx(i,a)+4]+=M*np.kron(sz,s0)
            for b in range(4):
                if a!=b and rw: H[idx(i,a):idx(i,a)+4,idx(i,b):idx(i,b)+4]+=-rw*np.kron(sz,s0)
        for j,d in nb[i]:
            vj=[v+(d+corners[i]-corners[j]) for v in vox[j]]
            for a,va in enumerate(vox[i]):
                if not any(np.allclose(va,x) for x in vj): continue
                for b,vb in enumerate(vj):
                    if not any(np.allclose(vb,x) for x in vox[i]): continue
                    same=np.allclose(va,vb); w=lambda o: (1-2*o) if same else o
                    H[idx(i,a):idx(i,a)+4,idx(j,b):idx(j,b)+4]+=np.exp(1j*q@d)*(-r*w(step)*np.kron(sz,s0)-1j*w(pair)*np.kron(sx,sig(d)))
    return H
lev=lambda *a,**k: np.sort(np.abs(np.linalg.eigvalsh(build(*a,**k))))
z=np.zeros(3)
def price(r,step,pair,rw):
    g=np.linspace(0,3*r+3*rw+.1,240); v=np.array([lev(z,r,M,step,pair,rw=rw)[0] for M in g])
    for i in range(len(g)-2,0,-1):
        if v[i]<v[i-1] and v[i]<=v[i+1]:
            f=minimize_scalar(lambda M:lev(z,r,M,step,pair,rw=rw)[0],bounds=(g[i-1],g[i+1]),method='bounded',options=dict(xatol=1e-10))
            if f.fun<1e-5: return f.x
    return None
pairJ=.75*3.16152649e-26/(3.5e-29/((8*np.sqrt(6)+6*2*np.sqrt(2))/14)); print('a pair',round(pairJ),'J')
r=.75
for name,step,pair,rw in (('along, a pair in one voxel',1/3,0,0),('along, a pair in any of the three alike',1/3,1/3,0),('by itself .3622',0,0,.3622),('by itself .6',0,0,.6),('along and .3',1/3,0,.3)):
    M=price(r,step,pair,rw)
    if M is None: print(name,'never light'); continue
    e=lev(z,r,M,step,pair,rw=rw); k=1e-3; v=lev(np.array([k,0,0]),r,M,step,pair,rw=rw)[0]/k; p=4/3/v
    print(f'{name}: own pairs {p:.3f}, price {M*p:.3f} ({M*p*pairJ:.0f} J), next level {e[4]*p:.2f}, wall steps {rw*p:.2f}, contact {3+28*.0447-M*p:.2f}',flush=True)
