# the strict limit again with a smaller favor (0.7 and 0.5 let all four corners go over, so they say nothing)
from nk import *
eR=-6.28751118
for law,mean in (('cos',.5),('sq',.3125)):
    for bg in (0,15,5):
        p=PK(*ports(2,(0,0,1,1)),mx=99,bg=bg).sorts(range(16)); v=None
        for l in (.2,.15):
            W,u=p.low(.5,3.,law,tp=-.75,lam=l,v0=v,tol=1e-5,ncv=12); v=u[:,0]; print("%s T/N .5, standing odd corners %s, favor %.2f: level %.5f, share of wrong at most %.4f"%(law,format(bg,'04b'),l,W[0],(eR+4*mean*.5-W[0])/l/4),flush=True)
