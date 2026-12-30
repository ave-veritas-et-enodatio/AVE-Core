from cell120 import *
import cell120, sys
cell120.LC=-1
from ring5 import *
# test of free() against all states: ring of 4 crooked, U=1, with and without the quarter
rng=np.random.default_rng(5); d=[v/np.linalg.norm(v) for v in rng.normal(size=(4,3))]; S4=[(k,(k+1)%4,d[k],np.eye(2)) for k in range(4)]
for q in (0,1):
    for eta in (1,-1):
        w=Way(4,-1,-1,-1,eta); H=sum((seamq(w,i,j,n,.75,q)*(1 if k else -1) for k,(i,j,n,_) in enumerate(S4)),sp.diags(3.*w.num)); print("test quarter",q,"eta",eta,"all states %.6f"%sla.eigsh(H,k=1,which='SA',return_eigenvectors=False)[0],"free %.6f"%(4*free(4,S4,[-1,1,1,1],3.,.75,eta,bool(q))[0]))
V,E,W,adj=build(); S=seams(V,E); one=np.ones(1200)
for x in (3.,6.):
    for eta in (1,-1): print("120-cell x",x,"eta",eta,"kept signs all plus: %.5f a corner, gap %.4f"%free(600,S,one,x,.75,eta),"| all minus %.5f"%free(600,S,-one,x,.75,eta)[0],flush=True)
    for eta in (1,-1):
        o=[free(600,S,rng.choice([1.,-1.],1200),x,.75,eta,True)[0] for _ in range(3)]; print("   with the quarter counted against it, signs by lot:",np.round(o,5),"all plus",round(free(600,S,one,x,.75,eta,True)[0],5),flush=True)
