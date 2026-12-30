# five corners, own directions: lowest level by the NUMBER of right corners (all corners are alike there), no cost
from nk import *
N,S,t,C=five(True); p=PK(N,S,t,carr=C,quarter=True,mx=int(sys.argv[1]))
for x in (3.,6.):
    for tp in (.75,-.75):
        print("five corners x %g t' %+.2f at most %s ends, right corners 0..5:"%(x,tp,sys.argv[1]),[round(float(p.sorts([2**k-1]).low(0,x,tp=tp,tol=1e-4)[0][0]),4) for k in range(6)],flush=True)
