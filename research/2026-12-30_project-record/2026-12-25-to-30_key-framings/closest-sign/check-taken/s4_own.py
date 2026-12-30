# How much of today's lean can one plain rolling field take? Thawing line: wa = -1.58 (1+w0), w0 >= -1 (never below -1).
import numpy as np
from scipy.optimize import least_squares, minimize_scalar
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from s1_future import *
def fitw(data,use,w0,wa):
    sc=np.array([0.01,0.01,0.0002])
    def res(q):
        p=np.array([0.31,0.68,0.0223,w0,wa]); p[:3]+=q*sc
        dv,dM,dH,t,mu=model(p); o=[baoresid(dv,dM,dH,data['B']),cL@(t-data['C'])]
        if 'S' in use: o.append(snresid(mu,data['S'],f))
        return np.concatenate(o)
    return 2*least_squares(res,np.zeros(3),method='lm').cost
om,D1,A1,B1=solve(3.2)
for nm,data,use in (("no supernovae",dict(real),'BC'),("with supernovae",D1,'BCS')):
    a=fit(data,use,False,f)[0]; b=fit(data,use,True,f); g=[(fitw(data,use,w,-1.58*(1+w)),w) for w in np.linspace(-1.2,-0.6,31)]
    m=min(g); phys=min(x for x in g if x[1]>=-1)
    print("%-16s free curve gains %.1f (w0 %.2f wa %.2f, crosses -1 at redshift %.2f); a plain field gains %.1f at w0 %.2f"%(nm,a-b[0],b[1][3],b[1][4],1/(1-(-1-b[1][3])/b[1][4])-1 if b[1][4]!=0 else 0,a-phys[0],phys[1]))
