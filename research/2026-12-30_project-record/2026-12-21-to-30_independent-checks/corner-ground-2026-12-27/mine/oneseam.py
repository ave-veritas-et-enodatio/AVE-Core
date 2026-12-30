import sys; sys.path.insert(0,'/home/user/audit35/mine')
from wind import *
for nm in ('diamond2','diamond3'):
    for tp in (-.75,.75):
        f=nets(nm); L=int(nm[7:]); S=f.seams; M=L**3; g=FF(2*M,S,[tet]*M+[-tet]*M,tp=tp); k=np.ones(len(S)); e=g.E(k); k1=k.copy(); k1[0]=-1; e1=g.E(k1)
        rng=np.random.default_rng(0); lo=min(g.E(rng.choice([-1.,1.],len(S))) for _ in range(20)); print(nm,"positron step",tp,"plain signs %.5f a corner; one seam's sign turned +%.5f; 20 by lot: lowest %.5f"%(e/(2*M),e1-e,lo/(2*M)),flush=True)
