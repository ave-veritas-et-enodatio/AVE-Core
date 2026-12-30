# own check, without stepping anything in time: on a chain with a lean v every steady beat w obeys (w + v sin k)^2 = 4 sin^2(k/2)
# (from energy = sum pi^2/2 + d^2/2 + v d (pi_l+pi_l+1)/2, inward = toward smaller l). Pace of a packet = dw/dk.
import numpy as np
w=0.15
def roots(v):
    k=np.linspace(-np.pi,np.pi,400001); out=[]
    for s in (1,-1):
        f=-v*np.sin(k)+s*2*np.sin(k/2)-w
        i=np.where(np.sign(f[:-1])*np.sign(f[1:])<0)[0]
        for j in i:
            q=k[j]-f[j]*(k[j+1]-k[j])/(f[j+1]-f[j])
            if abs(q)>np.pi-1e-4: continue
            g=-v*np.cos(q)+s*np.cos(q/2)
            # sign of the energy: own beat (w+v sin k) positive or negative
            out.append((round(q,3),round(g,3),'+' if (w+v*np.sin(q))>0 else '-'))
    return sorted(set(out))
print('beat 0.15; each root: k, pace (minus = inward), sign of its energy')
for v in (0,0.5,0.9,1.0,1.1,1.5,2,3,4.6):
    print('v=%.1f'%v,roots(v))
