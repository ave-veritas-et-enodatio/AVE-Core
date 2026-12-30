# A try at the opposite of the pair rule ("a charge's field or a magnet's field has to run").
# Medium 1: a jelly that can't be squeezed at all. Its displacement a(x) carries light: velocity = one field, twist = the other.
#           light's sideways electric field = -da/dt, a magnet's field = curl a (a STRAIN, it stands).
# Medium 2: a strain tied to the charges, at once everywhere: div D = charge (a charge's field, it STANDS).
# So a charge's field stands and a magnet's field stands, and light runs. Does the film run backward obey the same law?
# q1 = how hard a particle holds on to medium 1 (bent by magnets, shaken by light), q2 = how hard it holds on to medium 2 (pushed at rest).
import numpy as np, itertools
rng=np.random.default_rng(7)
ns=[n for n in itertools.product(range(-2,3),repeat=3) if 0<sum(i*i for i in n)<=3]
K=2*np.pi*np.array(ns,float); k2=(K**2).sum(1); N=len(K)
P=np.eye(3)[None]-K[:,:,None]*K[:,None,:]/k2[:,None,None]      # sideways part only
idx={n:i for i,n in enumerate(ns)}; opp=np.array([idx[tuple(-np.array(n))] for n in ns])
m=np.array([1.0,1.7]); c=1.0
def rhs(s,q1,q2):
    x,v,a,ad=s
    ph=np.exp(1j*K@x.T)                                        # N x 2
    J=(ph.conj()[:,:,None]*(q1[:,None]*v)[None]).sum(1)
    add=-c*c*k2[:,None]*a+np.einsum('nij,nj->ni',P,J)
    rho=(ph.conj()*q2[None]).sum(1); phi=rho/k2
    Et=-np.real(np.einsum('ni,np->pi',ad,ph))
    B=np.real(np.einsum('ni,np->pi',1j*np.cross(K,a),ph))
    El=-np.real(np.einsum('ni,np->pi',1j*K*phi[:,None],ph))
    dv=(q1[:,None]*(Et+np.cross(v,B))+q2[:,None]*El)/m[:,None]
    return (v,dv,ad,add)
def step(s,h,q1,q2):
    f=lambda s:rhs(s,q1,q2)
    add=lambda s,k,w:tuple(si+w*ki for si,ki in zip(s,k))
    k1=f(s);k2_=f(add(s,k1,h/2));k3=f(add(s,k2_,h/2));k4=f(add(s,k3,h))
    return tuple(si+h/6*(p+2*q+2*r+t) for si,p,q,r,t in zip(s,k1,k2_,k3,k4))
def energy(s,q1,q2):
    x,v,a,ad=s; ph=np.exp(1j*K@x.T); rho=(ph.conj()*q2[None]).sum(1)
    return (0.5*(m*(v**2).sum(1)).sum()+0.5*(abs(ad)**2).sum()+0.5*c*c*(k2*(abs(a)**2).sum(1)).sum()+0.5*(abs(rho)**2/k2).sum())
def sideways(z):
    z=np.einsum('nij,nj->ni',P,z); return 0.5*(z+z[opp].conj())
s0=(rng.random((2,3)),0.25*rng.normal(size=(2,3)),sideways(0.05*(rng.normal(size=(N,3))+1j*rng.normal(size=(N,3)))),
    sideways(0.3*(rng.normal(size=(N,3))+1j*rng.normal(size=(N,3)))))
q=np.array([1.3,-0.9]); T,n=1.5,1500; h=T/n
s=s0
for _ in range(n): s=step(s,h,q,q)
print('%d waves in the box, two charges, time %.1f crossings'%(N,T))
print('energy before %.9f, after %.9f'%(energy(s0,q,q),energy(s,q,q)))
print('how far the charges went: %.3f and %.3f of the box'%tuple(np.linalg.norm(s[0]-s0[0],axis=1)))
def back(sa,s1,s2):
    x,v,a,ad=s; r=(x,-v,sa*a,-sa*ad)
    for _ in range(n): r=step(r,h,s1*q,s2*q)
    ex=np.abs(r[0]-s0[0]).max(); ea=np.abs(r[2]-sa*s0[2]).max()
    return ex,ea
def field_flips(s2): return 'the same' if s2>0 else 'turned round'
print()
print('the film run backward: does it retrace the way it came?')
print('%-34s %-26s %-22s %-10s'%('a magnet\'s field in the film','the particle in the film','a charge\'s field','misses by'))
for sa,nm in [(1,'stands (jelly keeps its shape)'),(-1,'runs (turned round)')]:
    for s1,s2,who in [(1,1,'electron stays electron'),(-1,-1,'electron becomes positron'),(-1,1,'bent + , pushed -'),(1,-1,'bent - , pushed +')]:
        ex,ea=back(sa,s1,s2)
        print('%-34s %-26s %-22s %.1e  %s'%(nm,who,field_flips(s2),ex,'LAWFUL' if ex<1e-6 else 'not lawful'))
