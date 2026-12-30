# Light's noise on Kelvin's foam, band by band: how much of it sits in the two waves that go over into light
import numpy as np, sys
sys.argv=['x','1',sys.argv[1] if len(sys.argv)>1 else 'alike']
import one_gap2 as o
from one_gap2 import *
d=4**(1/3)/speed(np.array((.02,.03,.01)))
N=10; tot=0; low=0; w=0; top=0
for a in range(N):
  for b in range(N):
    for c in range(N):
      k=(np.array([a,b,c])+.5)/N*np.pi-np.pi/2*0   # cubic cell of side 2: zone from 0 to pi in each direction (by symmetry -pi/2..pi/2 is the same set)
      x=np.zeros(W); g=np.exp(x); L=2.*g[R].mean(1); T=np.zeros((S,W),complex)
      for q in range(3): T[np.arange(S),R[:,q]]+=SG[:,q]*np.exp(1j*(SH[:,q]@k))/np.sqrt(L)*np.sqrt(g[R[:,q]]/c0[R[:,q]])
      s=np.sort(np.linalg.svd(T,compute_uv=False)); s=s[s>1e-9]; tot+=s.sum()/2; low+=s[:4].sum()/2; w+=1; top=max(top,s.max()); nb=len(s)
print('voxels a cell',n,'bands a cell',nb,'noise a voxel',round(tot/w/n*d,3),'beats; the lowest two a voxel',round(low/w/n*d,3),'highest rate',round(top*d,2))
