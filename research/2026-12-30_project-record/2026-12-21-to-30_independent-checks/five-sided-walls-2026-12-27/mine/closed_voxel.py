"""One voxel closed on itself (five corners, ten seams, six five-sided walls), exclusion, with the author's own Foam and free(): spins seen in the frame that goes along from the left (as in section 6 of the note) and spins carried along straight (as in section 4). All 64 sets of ring signs."""
import sys, itertools; sys.dont_write_bytecode=True
D='/home/user/audit40/tree/research/2026-12-23_spherical-voxel-working-scripts/corners'; sys.path[:0]=[D]
import os; os.environ.setdefault('CO_OUT','/home/user/audit36/co_out')
import numpy as np
from co_five import Foam, free
f=Foam(closed=True); print('corners',f.n,'seams',len(f.seams),'walls',len(f.walls))
tree=[k for k,s in enumerate(f.seams) if 0 in s]; rest=[k for k in range(len(f.seams)) if k not in tree]
def sweep(x,m,how):
    out=[]
    for bits in itertools.product((1,-1),repeat=6):
        g=np.ones(10); g[rest]=bits
        out.append(free(f.n,[(a,b,v,f.straight(v,1) if how else np.eye(2),g[k]) for k,((a,b),v) in enumerate(zip(f.seams,f.ways))],.75,x,m))
    return min(out),max(out)
for x in (3.,6.):
    for m in (1,-1):
        print('price',x,'positrons',m,'| frame from the left: lowest %.5f highest %.5f'%sweep(x,m,0),'| carried straight: lowest %.5f highest %.5f'%sweep(x,m,1))
