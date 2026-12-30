import numpy as np, time, sys
from box import *
S=netbox(2,(0,0,1,1)); x=float(sys.argv[1]); mx=int(sys.argv[2]); B={Q:Box(4,S,Q,mx+Q) for Q in (0,1,2)}
print("price",x,"at most",mx,"ends more; dims",{q:b.dim for q,b in B.items()},flush=True)
for d in (120,105,90,75,60,45,30):
    for h in ((1,1,1,1),(1,1,1,-1),(1,1,-1,-1),(1,-1,1,-1)):
        r=[]
        for Q in (0,1,2): r.append(B[Q].low(np.radians(d),h,x,k=2))
        print("phi %3d hands %s"%(d,h),"  E0",r[0].round(5),"  +1",(r[1]-r[0][0]).round(5),"  +2",(r[2]-r[0][0]).round(5),flush=True)
