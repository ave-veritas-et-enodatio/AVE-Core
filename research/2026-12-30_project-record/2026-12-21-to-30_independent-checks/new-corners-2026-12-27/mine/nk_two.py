# two kinds at once on the box of four, at most 4 ends in all: share of wrong ones and what one wrong corner costs, beside one kind
from nk import *
x=float(sys.argv[1]); tp=.75
for K in (1,2):
    p=PK(*ports(2,(0,0,1,1)),K=K,Q=(0,)*K,mx=4); print("kinds",K,"states a sort",len(p.occ)<<p.nb,flush=True)
    e=[p.sorts([h]).low(0,x,tp=tp,tol=1e-5)[0][0] for h in (15,14,10)]; print("   T=0: all right %.4f, one wrong +%.4f, two wrong +%.4f"%(e[0],e[1]-e[0],e[2]-e[0]),flush=True)
    p.sorts(range(16)); v=None
    for T in (.2,.4,.8,1.2):
        w,u=p.low(T,x,tp=tp,v0=v,tol=1e-5); v=u[:,0]; print("   T %.1f share of wrong ones %.4f"%(T,p.share(v).mean()),flush=True)
