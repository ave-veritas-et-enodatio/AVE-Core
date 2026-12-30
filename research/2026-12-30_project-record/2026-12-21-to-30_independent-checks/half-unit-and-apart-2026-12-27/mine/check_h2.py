"""(a) again, with the price fitted so that the end is light at rest: S = 3/2 on Kelvin's ordered net with a pull S.n + q (S.n)^3 (the first try, check_h.py, had not refitted the price and measured a weight, not a speed)"""
import re
src=open('/home/user/audit41/mine/check_h.py').read().split('rng=np.random')[0]; exec(src)
from scipy.optimize import minimize_scalar, brentq
rng=np.random.default_rng(1); us=rng.normal(size=(5,3)); us/=np.linalg.norm(us,axis=1)[:,None]
def fit(f,S):
    g=lambda x: excl(np.zeros(3),f,S,x)[0]
    xs=np.linspace(-2.5,2.5,101); v=[g(x) for x in xs]; out=[]
    for i in range(1,100):
        if v[i]<=v[i-1] and v[i]<=v[i+1]:
            r=minimize_scalar(g,bounds=(xs[i-1],xs[i+1]),method='bounded',options=dict(xatol=1e-12))
            if r.fun<1e-5: out.append((r.x,r.fun))
    return out
for q in (0,-.2,-.3,-.35,-.4,-.45,-.47738,-.5,-4/7,-.65):
    f=lambda x:x+q*x@x@x
    for x,r in fit(f,1.5):
        w=np.array([(excl(2e-3*u,f,1.5,x)[:4])/2e-3 for u in us]); print("q=%.4f price off by %+.4f level at rest %.0e speeds along five ways: slowest %s fastest %s"%(q,x,r,np.round(w.min(1),4),np.round(w.max(1),4)),flush=True)
