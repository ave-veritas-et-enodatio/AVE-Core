from cell120 import *
import cell120
V,E,W,adj=build(); one=np.ones(1200); rng=np.random.default_rng(1)
for lc,name in ((-1,"without twist"),(0,"left frames kept"),(1,"twisted the other way")):
    cell120.LC=lc; S=seams(V,E); print("x 3, eta +1, spin carried",name,": all plus %.5f all minus %.5f"%(free(600,S,one,3.,.75)[0],free(600,S,-one,3.,.75)[0]),flush=True)
cell120.LC=-1; S=seams(V,E); e0=free(600,S,one,3.,.75)[0]
s=one.copy(); s[0]=-1; print("one seam turned over (its three walls wrong): costs %.4f in all"%(600*(free(600,S,s,3.,.75)[0]-e0)),flush=True)
print("signs by lot:",[round(free(600,S,rng.choice([1.,-1.],1200),3.,.75)[0],5) for _ in range(3)])
