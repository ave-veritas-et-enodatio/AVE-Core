"""Walls (or seams) trade: how many levels meet at each balance, and does the energy grow straight there? A single light electron would be four."""
import sys
trade=(1,0) if sys.argv[1]=="walls" else (0,1); sign=int(sys.argv[2]); sys.path.insert(0,'/tmp/work/swap'); sys.argv=['x']
import numpy as np, collections
from gyro import table, pl, net, n, D
a=np.abs(pl.wd).max(); G=2*np.pi/a
pts={"rest":(0,0,0),"H":(1,0,0),"N":(.5,.5,0),"P":(.5,.5,.5)}
C=collections.Counter(); speeds=collections.defaultdict(list)
for seam in (.2,.35,.5,.7,1.,1.4,2.,3.,5.):
    for cut in (.3,.6,1.,1.6,2.5):
        f=net.fold(table(pl,0.,sign,trade,1.,seam,cut))
        for q,kp in pts.items():
            k0=G*np.array(kp,float); H=f.at(k0); w=np.linalg.eigvals(-(D[:,None]*H)); r=np.sort(w[np.abs(w.imag)<1e-5].real); r=r[r>-1e-6]
            groups=np.split(r,np.where(np.diff(r)>1e-5)[0]+1) if len(r) else []
            for g in groups:
                p=g.mean(); e,v=np.linalg.eigh(H+p*np.diag(D)); z=np.abs(e)<1e-5; m=int(z.sum())
                Z=v[:,z]; sp=[]
                for d in ((1,0,0),(1,1,0),(.3,.5,-.8)):
                    d=np.array(d)/np.linalg.norm(d); V=(f.at(k0+1e-4*d)-f.at(k0-1e-4*d))/2e-4; sp.append(np.abs(np.linalg.eigvalsh(Z.conj().T@V@Z)))
                least=min(s.min() for s in sp); most=max(s.max() for s in sp)
                kind="straight" if least>1e-3 else "partly" if most>1e-3 else "bent"
                C[(q,m,kind)]+=1; speeds[(q,m,kind)].append((round(float(least),3),round(float(most),3)))
print(trade,"like signs" if sign>0 else "extra minus")
for k in sorted(C): print("    ",k,C[k],"speeds",speeds[k][:3])
