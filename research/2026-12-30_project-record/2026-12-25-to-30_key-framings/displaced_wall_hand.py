# Waves kept by a wall between "one contact stronger" and "one contact weaker" on the four-port net
import numpy as np
from displaced_bond_wall import H,d,a1,a2,a3,sig
t,lam,dt,N=1.,0.125,0.4,48
half=N//2
prof=np.array([dt if n<half else -dt for n in range(N)])
nrm=d[0]/np.linalg.norm(d[0])
B=np.linalg.inv(np.array([a1,a2,a3])).T     # reciprocal: B[i].a_j = delta
pts={'M1':(np.pi,0.),'M2':(0.,np.pi),'M3':(np.pi,np.pi)}
Z=np.repeat(np.arange(N),4)
SP=[np.kron(np.eye(2*N),s) for s in sig]
def run(lam):
    for nm,k0 in pts.items():
        k0=np.array(k0); w,v=np.linalg.eigh(H(k0,N,t,prof,lam)); o=np.argsort(abs(w))[:4]; V=v[:,o]
        # split the four by place: wall near N/2 and wall near 0
        pos=np.exp(2j*np.pi*Z/N); M=V.conj().T@(pos[:,None]*V); ew,U=np.linalg.eig(M); 
        g=np.angle(ew)/(2*np.pi)*N
        A=[i for i in range(4) if abs(((g[i]-half+N/2)%N)-N/2)<N/4]; Bb=[i for i in range(4) if i not in A]
        for name,ii in (('wall + to -',A),('wall - to +',Bb)):
            Q,_=np.linalg.qr(V@U[:,ii])
            # in-plane directions e1,e2 (cartesian) -> k components k.a1,k.a2
            e1=np.array(a1)/np.linalg.norm(a1); e2=np.cross(nrm,e1); eps=1e-4; h=[]
            for e in (e1,e2):
                dk=np.array([e@a1,e@a2])*eps
                h.append(Q.conj().T@(H(k0+dk,N,t,prof,lam)-H(k0-dk,N,t,prof,lam))@Q/(2*eps))
            Sproj=[Q.conj().T@s@Q for s in SP]
            sp=[np.sort(np.linalg.eigvalsh(x))[-1] for x in h]
            hand=0.
            for e,x in zip((e1,e2),h):
                m=np.array([np.trace(s@x).real/2 for s in Sproj]); hand+=m@np.cross(e,nrm)
            tr=[abs(np.trace(x)) for x in h]
            # speed for every direction in the plane
            ang=np.linspace(0,np.pi,37); vv=[np.linalg.eigvalsh(np.cos(a)*h[0]+np.sin(a)*h[1])[-1] for a in ang]
            print(f'lam={lam} {nm} {name}: {len(ii)} waves near zero, speed along the wall {min(vv):.3f} to {max(vv):.3f}, hand {hand:+.3f}')
run(0.125); run(0.0)
# do the two patterns cost the same? energy of the filled half, per cell, all plus against all minus
def sea(dtv,lam,n=16):
    from itertools import product
    e=0.; c=0
    for i,j in product(range(n),repeat=2):
        k=(2*np.pi*(i+.5)/n,2*np.pi*(j+.5)/n); w=np.linalg.eigvalsh(H(k,12,t,np.full(12,dtv),lam)); e+=w[w<0].sum(); c+=12
    return e/c
print('filled half per cell: plus %.4f, minus %.4f'%(sea(dt,.125),sea(-dt,.125)))
