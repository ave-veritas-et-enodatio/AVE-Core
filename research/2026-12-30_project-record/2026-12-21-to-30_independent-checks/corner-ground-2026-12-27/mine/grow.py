# one corner comes in: the strength of its four seams grows from nothing (g) to full; T0 to something fixed at every corner; the two halves of 'all seams flipped' apart
from nj import *
which,mx,T,T0,law=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),sys.argv[5]
if which=='box': p=PJ(*ports(2,(0,0,1,1)),mx=mx); tp=-.75
if which=='five': N,Se,t,Ca=five(False); p=PJ(N,Se,t,carr=Ca,quarter=True,mx=mx); tp=.75
if T0==0: p.sorts([h for h in range(1<<p.NC) if bin(h).count('1')%2==int(sys.argv[6])])
print(which,"at most",mx,"ends, dim",p.dim,"T string",T,"T0",T0,law,flush=True); V={1:None,-1:None}; new=0
for g in (0.,.1,.2,.3,.4,.5,.6,.8,1.):
    gs=[g if new in (i,j) else 1. for i,j,_,_ in p.seams]; r=[]
    for fa in (1,-1):
        W,u=p.lowj(k=3,v0=V[fa],T=T,T0=T0,gs=gs,tp=tp,law=law,fa=fa,tol=1e-7,ncv=24); V[fa]=u.sum(1); sh=[p.share(u[:,k])[new] for k in range(2)]; 
        r.append("%+d: %.5f, next +%.5f +%.5f, wrong sort at the new corner %.3f %.3f"%(fa,W[0],W[1]-W[0],W[2]-W[0],*sh))
    print("strength %.1f | "%g+" | ".join(r),flush=True)
