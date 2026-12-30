# five corners: four of them are there (closed piece, three seams each), the fifth comes in; ties to something fixed only; both halves of 'all seams flipped'
from nj import *
mx=int(sys.argv[1]); N,Se,t,Ca=five(False); p=PJ(N,Se,t,carr=Ca,quarter=True,mx=mx); new=4; law=sys.argv[3] if len(sys.argv)>3 else 'cos'
print("five corners at most",mx,"ends dim",p.dim,law,flush=True)
for T0 in [float(z) for z in sys.argv[2].split(',')]:
    V={1:None,-1:None}; mg={1:9,-1:9}
    for g in (0.,.05,.1,.15,.2,.25,.3,.35,.4,.5,.6,.7,.85,1.):
        gs=[g if new in (i,j) else 1. for i,j,_,_ in p.seams]; r=[]
        for fa in (1,-1):
            W,u=p.lowj(k=2,v0=V[fa],T0=T0,gs=gs,law=law,fa=fa,tol=1e-6 if mx<4 else 1e-5,ncv=20); V[fa]=u.sum(1); mg[fa]=min(mg[fa],W[1]-W[0])
            r.append("%+d: %.5f next +%.5f wrong at the new corner %.3f"%(fa,W[0],W[1]-W[0],p.share(u[:,0])[new]))
        print("T0 %.3f strength %.2f | "%(T0,g)+" | ".join(r),flush=True)
    print("T0 %.3f smallest gap within a half: %.5f %.5f, over T0: %.3f %.3f"%(T0,mg[1],mg[-1],mg[1]/T0,mg[-1]/T0),flush=True)
