"""Smallest whole foam (five corners, each joined to all others): own code, ring signs + or - for both ways, against the author's quarter of a cycle."""
import sys; sys.path.insert(0,'/home/user/audit31/run/skeptic/a')
import numpy as np, itertools
from co_angle import NETS
import big
net=NETS['whole'](); print(net.seams,[np.round(np.array(w)/np.linalg.norm(w),3).tolist() for w in net.way][:4])
s=[(i,j,np.array(w)/np.linalg.norm(w)) for (i,j),w in zip(net.seams,net.way)]; N=5
def tri(u):
    g={}
    for z,(i,j,_) in zip(u,s): g[i,j]=g[j,i]=z
    return tuple(sorted(sum(g[a,b]*g[b,c]*g[c,a]<0 for a,b,c in itertools.combinations(range(5),3) if v in (a,b,c)) for v in range(5)))
U=[np.array((1,1,1,1)+z,float) for z in itertools.product((1,-1),repeat=6)]
kinds={}
for u in U: kinds.setdefault((tri(u),round(big.free(N,s,u,3.,.75)[0],5)),u)
print(len(kinds),"kinds of ring signs")
for x in (3.,6.):
    ex={eta:min(big.free(N,s,u,x,.75,eta)[0]/N for u in U) for eta in (1,-1)}; print("x",x,"exclusion lowest",{k:round(v,4) for k,v in ex.items()},flush=True)
    for eta in (1,):
        for (k,_),u in kinds.items():
            print("   (+-+) eta",eta,k,"%.4f"%(big.level(N,s,u,(1,-1,1),x,.75,eta,tol=1e-6)[0]/N),flush=True)
            if x>3 and sum(k)<30: continue
u=max(U,key=lambda u:sum(tri(u))); print("check by states (---), all rings of three minus: %.4f, free %.4f"%(big.level(N,s,u,(-1,-1,-1),3.,.75,1,tol=1e-6)[0]/N,big.free(N,s,u,3.,.75)[0]/N))
