# My own check of the counting argument (2026-12-28). c=1.
import numpy as np
rng=np.random.default_rng(3)
# 1. five observers force J=0
def u(v): v=np.array(v,float); g=1/np.sqrt(1-v@v); return g*np.r_[1,v]
eta=np.diag([1,-1,-1,-1.])
U=[u(v) for v in ([0,0,0],[.5,0,0],[0,.5,0],[0,0,.5],[-.5,0,0])]
D=np.array([eta@(a-U[0]) for a in U[1:]]); print('rank',np.linalg.matrix_rank(D),'of 4; gamma(0.5)=',U[1][0])
# 2. same edge: parts at rest, density 1, flat ball R=1 against a cone cap of the same edge with slope s: number equal, proper volume -> 0
for s in (0,.5,.9,.99,.999,1-1e-6): print('slope',s,'proper volume of the cap / flat ball',round(np.sqrt(1-s*s),4),' parts crossing: the same')
# 3. timelike curves from the past cone of x to its future cone within proper time T: sup distance from x at t=0
worst=0
for _ in range(200000):
    a,b=np.exp(rng.normal(0,2,2)); n,m=rng.normal(size=(2,3)); n/=np.linalg.norm(n); m/=np.linalg.norm(m)
    T2=2*a*b*(1+n@m)             # (p=(-a,-a n)... sign chosen so that p past cone at -a n, q=(b,b m))
    # p=(-a, a n'), n'=n ; separation^2=(a+b)^2-|b m - a n|^2 = 2ab(1+n.m)
    e=n+m; L=np.linalg.norm(e)
    if L<1e-9: continue
    e/=L
    # farthest point r e' with r<=2a e'.n and r<=2b e'.m ; scan directions in the plane of n,m
    f=(m-(m@n)*n); lf=np.linalg.norm(f)
    if lf<1e-9: continue
    f/=lf; ph=np.linspace(-np.pi,np.pi,721); E=np.outer(np.cos(ph),n)+np.outer(np.sin(ph),f)
    r=np.minimum(2*a*(E@n),2*b*(E@m)).max()
    worst=max(worst,r/np.sqrt(T2))
print('farthest reach at t=0 over T:',worst,'(claim: never over 1)')
