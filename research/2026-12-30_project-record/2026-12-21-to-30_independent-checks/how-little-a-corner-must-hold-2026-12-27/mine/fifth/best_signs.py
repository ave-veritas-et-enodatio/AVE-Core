import sys; sys.path.insert(0,'/home/user/audit43/run/refute')
from base import *
def lev(net,s,x,t=.75):
    N,E=net; he=np.zeros((2*N,2*N),complex); hp=he.copy(); D=he.copy()
    for (i,j,n,W,sh),g in zip(E,s):
        A=t*g*W
        he[2*i:2*i+2,2*j:2*j+2]+=A; he[2*j:2*j+2,2*i:2*i+2]+=A.conj().T; hp[2*i:2*i+2,2*j:2*j+2]+=A; hp[2*j:2*j+2,2*i:2*i+2]+=A.conj().T
        D[2*i:2*i+2,2*j:2*j+2]+=g*ds(n)@W@isy; D[2*j:2*j+2,2*i:2*i+2]+=g*(ds(-n)@W.conj().T@isy)
    a=he+x*np.eye(2*N); b=hp+x*np.eye(2*N); w=np.linalg.eigvalsh(np.block([[a,D],[D.conj().T,-b.T]]))
    return (np.trace(b).real-0+ w[w<0].sum())/N if False else ((np.trace(a).real+np.trace(b).real)/2-abs(w).sum()/2)/N, w[w>0].min()
for name,net in (('kelvin 6',kelvin()),('five',k5())):
    r=sorted((tuple(round(z,4) for z in lev(net,s,3.)) for s in itertools.product((1,-1),repeat=len(net[1]))))
    print(name,'lowest',r[0],'highest of cost over all signs, least cost over all signs',min(z[1] for z in r)); u=sorted(set(r)); print(u[:4])
