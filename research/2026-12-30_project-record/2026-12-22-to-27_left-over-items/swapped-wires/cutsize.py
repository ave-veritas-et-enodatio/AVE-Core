import sys
sys.path.insert(0,'/tmp/work/swap'); sys.argv=['x']
import numpy as np, gyro as gy
from gyro import lp, jo, net
def size(pl,trade):
    phase,over,other=jo.phase,jo.over,jo.other; lean=[pl.z,other(pl.z)]; out=[]
    for s in (0,1):
        q,(a,b,g,h)=(s+sum(trade))%2,pl.cut.T
        ua,ug,ub,uh=lean[q][a],lean[(s+trade[0])%2][g],lean[(s+trade[1])%2][b],lean[s][h]
        one=phase(over(ua,ub))*phase(over(ub,other(ug)))*phase(over(uh,ug)); two=-phase(over(ua,ug))*phase(over(ug,other(ub)))*phase(over(uh,ub))
        out.append(np.abs(one+two)/2)
    return np.concatenate(out)
for name,pl in [("ordered",net.places)]+[("uneven %d"%s,jo.Places(lp.uneven(s))) for s in range(6)]:
    print(name,{t:(round(float(size(pl,t).min()),4),round(float(np.median(size(pl,t))),4),round(float(size(pl,t).max()),4)) for t in ((0,0),(1,0),(0,1),(1,1))})
