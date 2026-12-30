# AFTER opening the author's note: its net of four ports with all states, my program; the strict limit at half a pair a kind; five corners with a cost
from nk import *
w=sys.argv[1]
if w=='box':   # author's sign of the positron's step is my -0.75 on nets with even rings (my pair matrices m,-m)
    p=PK(*ports(2,(0,0,1,1)),mx=99).sorts(range(16)); v=None; print("states",p.dim,flush=True)
    for law,T in (('cos',.5),('cos',1.)):
        W,u=p.low(T,3.,law,tp=-.75,v0=v,tol=1e-5,ncv=12); v=u[:,0]; print("box all ends %s T %.2f level %.5f right sort %.4f"%(law,T,W[0],1-p.share(v).mean()),flush=True)
if w=='limit':
    eR=-6.28751118; print("all right",eR)
    for law,mean in (('cos',.5),('sq',.3125)):
        for bg in (0,3,5,9,15):
            p=PK(*ports(2,(0,0,1,1)),mx=99,bg=bg).sorts(range(16)); v=None
            for l in (.7,.5):
                W,u=p.low(.5,3.,law,tp=-.75,lam=l,v0=v,tol=1e-5,ncv=12); v=u[:,0]; print("%s T/N .5, standing odd corners %s, favor %.2f: level %.5f, share of wrong at most %.4f"%(law,format(bg,'04b'),l,W[0],(eR+4*mean*.5-W[0])/l/4),flush=True)
if w=='five':
    for own,tp in ((False,.75),(True,.75),(True,-.75),(False,-.75)):
        N,S,t,C=five(own); p=PK(N,S,t,carr=C,quarter=True,mx=4).sorts(range(32)); v=None
        for law,T in (('cos',.25),('cos',.5),('cos',1.),('sq',.5),('sq',1.)):
            W,u=p.low(T,3.,law,tp=tp,v0=v,tol=1e-5,ncv=12); v=u[:,0]; print("five corners %s t' %+.2f at most 4 ends %s T %.2f level %.5f right sort %.4f"%('own directions' if own else 'one frame',tp,law,T,W[0],1-p.share(v).mean()),flush=True)
