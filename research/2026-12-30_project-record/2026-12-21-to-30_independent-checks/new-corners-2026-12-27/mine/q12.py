# share of wrong ones with 0, 1, 2 electrons more, with a cost; box of four
from nk import *
x=float(sys.argv[1])
for Q in (0,1,2):
    p=PK(*ports(2,(0,0,1,1)),mx=4+(Q&1),Q=(Q,),bg=(1 if Q&1 else 0)).sorts(range(16)); v=None; r=[]
    for T in (.1,.2,.3,.4,.6,1.):
        w,u=p.low(T,x,v0=v,tol=1e-5); v=u[:,0]; r.append((T,[round(float(z),4) for z in p.share(v)]))
    print("x %g, %d electrons more: share of wrong ones by corner"%(x,Q),r,flush=True)
