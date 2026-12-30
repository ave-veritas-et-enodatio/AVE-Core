# Q7: signed count of halves of a pumped net. U = product of exp(-iH) with smooth H on a cubic net (finite levels): is the net count nought at every beat?
import numpy as np, itertools as it
s0=np.eye(2); S=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1]).astype(complex)]
rng=np.random.default_rng(5); n=48; q=np.arange(n)*2*np.pi/n; K=np.stack(np.meshgrid(q,q,q,indexing='ij'),-1)
def ex(h):                     # exp(-i h.sigma), as four numbers (cos, -h sin/|h|)
    r=np.sqrt((h**2).sum(-1))+1e-300; return np.concatenate([np.cos(r)[...,None],-h*(np.sin(r)/r)[...,None]],-1)
def mul(a,b): # (a0+i a.s)(b0+i b.s)
    v=a[...,:1]*b[...,1:]+b[...,:1]*a[...,1:]-np.cross(a[...,1:],b[...,1:]); return np.concatenate([a[...,:1]*b[...,:1]-(a[...,1:]*b[...,1:]).sum(-1,keepdims=True),v],-1)
def wind(U):
    f=2j*np.pi*0; k=np.fft.fftfreq(n,1/n); d=[np.fft.ifft(1j*k.reshape([-1 if j==i else 1 for j in range(3)]+[1])*np.fft.fft(U,axis=i),axis=i).real for i in range(3)]
    return np.linalg.det(np.stack([U]+d,-2)).sum()*(2*np.pi/n)**3/(2*np.pi**2)
def rnd(A):
    c=rng.normal(size=(3,7))*A; f=[np.ones(K.shape[:3])]+[g(K[...,i]) for i in range(3) for g in (np.cos,np.sin)]
    return np.stack([sum(c[a,j]*f[j] for j in range(7)) for a in range(3)],-1)
print("smooth pumps, two levels a place:",["%.4f"%wind(mul(ex(rnd(.6)),mul(ex(rnd(.6)),ex(rnd(.6))))) for _ in range(5)])
def W(m):
    n0=m+np.cos(K).sum(-1); v=np.sin(K); u=np.concatenate([n0[...,None],v],-1); return u/np.sqrt((u**2).sum(-1,keepdims=True))
u=W(-2.); c=u*np.array([1,-1,-1,-1]); print("the walk's low levels %.4f, their mirror (high levels) %.4f, together %.4f"%(wind(u),wind(c),wind(u)+wind(c)))
# signed halves at rest beat and at half the pump's beat for both blocks
for lab,sg in (("low",1),("high",-1)):
    r={1:[],-1:[]}
    for p in it.product((0,1),repeat=3):
        n0=-2.+sum(1-2*x for x in p); d=np.prod([1-2*x for x in p]); z=int(np.sign(n0)); r[z].append(int(sg*d*z**3))   # U=z(1+i sg z sum cos_i dk_i s_i/|n0|)
    print(lab,"rest beat",r[1],"half beat",r[-1],"nets",sum(r[1]),sum(r[-1]))
