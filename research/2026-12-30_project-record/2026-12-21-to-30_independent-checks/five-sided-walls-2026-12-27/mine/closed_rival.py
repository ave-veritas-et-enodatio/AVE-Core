"""The closed voxel with spins carried straight, (- - -) and (+ - +) whole, my own ed.py with a turn U on each seam. 'plain': no quarter for anybody. 'quarter': every step a->b counts i for the electron and i for the positron, pair i on both halves the other way round (form fixed by what a footprint does: a seam's lit state enters forward i, back -i)."""
import sys, itertools; sys.dont_write_bytecode=True
D='/home/user/audit40/tree/research/2026-12-23_spherical-voxel-working-scripts/corners'; sys.path[:0]=[D]
import os; os.environ.setdefault('CO_OUT','/home/user/audit36/co_out')
import numpy as np, scipy.sparse as sp
from co_five import Foam, free
sys.path.insert(0,'/home/user/audit36/mine'); from ed import *
f=Foam(closed=True); S=[(a,b,np.array(v),f.straight(v,1)) for (a,b),v in zip(f.seams,f.ways)]
def seam(s,i,j,n,U,t):
    T=np.tensordot(n/np.linalg.norm(n),sig,1)@isy; P=U.conj().T@T; Q=U@T; K=sp.csr_matrix((s.D,s.D),dtype=complex)
    for x in (0,1):
        for y in (0,1):
            for m,e in ((0,1),(2,s.eta)): K=K+s.term([(j,m+x,1),(i,m+y,-1)],-t*e*U[x,y])
            K=K+s.term([(i,x,1),(j,2+y,1)],P[x,y])+s.term([(j,x,1),(i,2+y,1)],-Q[x,y])
    return K+K.getH()
tree=[k for k,s in enumerate(f.seams) if 0 in s]; rest=[k for k in range(10) if k not in tree]
cls={}
for bits in itertools.product((1,-1),repeat=6):
    g=np.ones(10); g[rest]=bits; cls.setdefault(tuple(round(free(5,[(a,b,v,U,g[k]) for k,(a,b,v,U) in enumerate(S)],.75,3.,m),5) for m in (1,-1)),[]).append(g)
keys=sorted(cls); print(len(keys),'classes',[(k,len(cls[k])) for k in keys],flush=True)
for w in ((1,-1,1),(-1,-1,-1)):
    s=Way(5,*w,eta=1); K=[seam(s,a,b,v,U,.75) for a,b,v,U in S]; N=sp.diags(s.num)
    for key in keys[:int(sys.argv[1])]:
        for x in (3.,6.):
            g=cls[key][0]; H=x*N+sum(g[k]*K[k] for k in range(10)); print(w,'plain, price',x,'class',key,'level a corner %.5f'%(low(H,1,tol=1e-7)[0]/5),flush=True)
