import os; os.environ["OPENBLAS_NUM_THREADS"]="4"
import numpy as np
from sea import *
from numpy.polynomial import polynomial as P
n1=kelvin(1); one=np.ones(len(n1.t))
# endless gap of the floor
r=.85;E=14*r; d=np.load("../run/floor/lp3_M8.npz"); f,h=d["f"],d["h"]
for m in (12,20):
    F=S=0
    for p in mesh(m):
        q=n1.q(one,r,E,p);A=(q+q.conj().T)/2;B=(q-q.conj().T)/2;w,V=np.linalg.eigh((E*np.eye(4)-A)/r/14)
        F+=.5*(P.polyval(w,f).sum()+(np.real(np.einsum("ab,bc,ca->a",V.conj().T,B.conj().T@B,V))*P.polyval(w,h)).sum());S+=np.linalg.svd(q,compute_uv=False).sum()
    print("mesh",m,"level %.6f floor %.6f"%(2*E-S/m**3/2,2*E-F/m**3/2))
ax=np.array([abs(abs(v[2])-1)<1e-9 for v in n1.nv]); sq=np.array([np.abs(v).max()>.99 for v in n1.nv])
print("walls",len(one),"squares facing z",ax.sum(),"squares",sq.sum())
a=np.where(ax,-1.,1.); c=-one; e=np.where(sq,-1.,1.)
for r in (.1,.2,.24,.25,.252,.26,.3,.5,.85,1.):
    E=14*r; L=[n1.level(s,r,E,mesh(14))[()] if False else n1.level(s,r,E,mesh(14)) for s in (one,a,c,e)]
    print("r %.3f all plus %.5f | one axis of squares minus %+.5f | all minus %+.5f | all squares minus %+.5f"%(r,L[0],L[1]-L[0],L[2]-L[0],L[3]-L[0]))
