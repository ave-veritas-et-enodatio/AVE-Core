# reader 2's version: equal third hops, uneven second ones only. Leftover as a function of the equal third hop
import sys;sys.path.insert(0,"/home/user/audit61/sk/T2")
import numpy as np
from diamond import *
def obs(p):
    out=[]
    for r in range(3):
        f,g=f_so(X[r],p[:4],p[4:16],p[16:]);_,G=metric(r,p[:4],p[4:16],p[16:])
        out+=[(-1j*f).real,G[0,0],G[1,1],G[2,2],G[1,2],G[0,2],G[0,1]]
    return np.array(out)
b=np.zeros(21);b[[0,7,14]]=[1e-4,3e-4,7e-4]
for t3v in (-3/7,-.2,0,.2,3/7,.6):
    p=np.concatenate([np.ones(4),t3v*np.ones(12),np.ones(6)/4])
    _,G=metric(0,p[:4],p[4:16],p[16:]);p[16:]*=np.sqrt(G[0,0]/G[1,1]);h=1e-5
    J=np.array([(obs(p+h*e)-obs(p-h*e))/(2*h) for e in np.eye(22)]).T
    res=[]
    for c in ([0,1,2,3]+list(range(16,22)),list(range(16)),list(range(22))):
        s=np.linalg.lstsq(J[:,c],b,rcond=1e-8)[0];res.append(np.abs(J[:,c]@s-b).max()/7e-4)
    print("equal third hop %.3f: leftover with ports+second %.1e, ports+third %.1e, all %.1e"%(t3v,*res))
