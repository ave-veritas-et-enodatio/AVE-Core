# skeptic 1's program, bigger rooms, at the strong seams whose cost was lowest in anybody's sums
import sys; sys.path.insert(0,'/home/user/audit39/run/skeptic1')
from lib import *
t0=time.time()
for nm,es in (('au_fell_1',(127,38,73,61)),('au_evened_0',(123,97,58)),('au_fell_0',(24,43)),('au_evened_1',(136,140))):
    f=Foam(nm);H=f.h();wU=np.linalg.eigh(H)
    for e in es:
        a,b=f.a[e],f.b[e]
        print(nm,'seam',e,'corners',a,b,'step %.1f'%f.t[e],'both, bath (8,12,14)',np.round(turned(H,[a,b],(8,12,14),wU=wU),4),'%.0fs'%(time.time()-t0),flush=True)
