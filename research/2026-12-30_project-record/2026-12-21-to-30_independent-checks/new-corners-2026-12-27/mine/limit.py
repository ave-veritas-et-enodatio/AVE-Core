# part 3: strict limit for the share of the wrong sort with N kinds, from one kind with the others' ends standing still (any even number of odd corners)
# mean number of wrong corners P: l P <= E_right + C*mean cost(tau) - min_bg E1(tau, l) for any l>0; tau = T/N, everything per kind. The l that counts goes with l N in the sum of all kinds, so P is the plain number of wrong corners.
from nk import *
x=float(sys.argv[1]); mx=int(sys.argv[2]); tp=float(sys.argv[3]); bgs=(0,3,5,15); C=4
ps={bg:PK(*ports(2,(0,0,1,1)),mx=mx,bg=bg) for bg in bgs}
E={bg:ps[bg].sorts([15]).low(0,x,tp=tp)[0][0] for bg in ps}; print("x",x,"at most",mx,"ends, t'",tp,"| all right, by standing ends of others:",{k:round(float(v),6) for k,v in E.items()},flush=True); eR=E[0]
for law,mean in (('cos',.5),('sq',.3125)):
    for tau in (.05,.1,.2,.3):
        best=(9,0)
        for l in ((.1,.25,.4) if tau<.15 else (.25,.4,.55)):
            m=min(ps[bg].sorts(range(16)).low(tau,x,law,tp=tp,lam=l,tol=1e-4)[0][0] for bg in bgs); best=min(best,((eR+C*mean*tau-m)/l/C,l))
        w,u=ps[0].sorts(range(16)).low(tau,x,law,tp=tp,tol=1e-5); print("  %s T/N %.2f: share of wrong ones at most %.4f (l %.2f); one kind alone has %.5f"%(law,tau,*best,ps[0].share(u[:,0]).mean()),flush=True)
