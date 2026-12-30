from nk import *
N,S,t,C=five(False)
for l,Tn in ((.1,.25),(.2,.25),(.1,.5),(.2,.5)):
    p=PK(N,S,t,carr=C,quarter=True,mx=4).sorts(range(32)); eR=None
    W,u=p.low(Tn,3.,'cos',tp=.75,lam=l,tol=1e-5,ncv=12); print("five corners, at most 4 ends a kind, cos T/N %.2f favor %.2f level %.5f; all right -6.00344: share of wrong at most %.4f"%(Tn,l,W[0],(-6.00344-.0005+5*.5*Tn-W[0])/l/5),flush=True)
