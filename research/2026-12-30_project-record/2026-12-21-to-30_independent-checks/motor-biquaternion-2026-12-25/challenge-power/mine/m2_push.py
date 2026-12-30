# crossing chance: full run against from rest; and with sideways momentum; load angle for a push at any angle
import numpy as np
from scipy.integrate import solve_ivp
def go(e,k0,k1,M=1.):
    H=lambda k:np.array([[k,M],[M,-k]],complex)
    y0=np.linalg.eigh(H(k0))[1][:,1].astype(complex)
    rhs=lambda t,y:-1j*(H(k0+e*t)@y)
    s=solve_ivp(rhs,(0,(k1-k0)/e),y0,rtol=1e-10,atol=1e-13,method='DOP853')
    lo=np.linalg.eigh(H(k1))[1][:,0]
    return abs(np.vdot(lo,s.y[:,-1]))**2
print("chance to end in the other level; rule exp(-pi/e)")
for e in(.5,1.,2.):
    print(" e=%.1f rule %.5f | full run -40..40 %.5f | switched on at rest 0..40 %.5f | from 0.6c against to far %.5f | from rest to 0.6c only %.5f"%(e,np.exp(-np.pi/e),go(e,-40,40),go(e,0,40),go(e,-.75,40),go(e,0,.75)))
print(" sideways momentum p_perp=mc (tie becomes sqrt2): e=1: full run %.6f, exp(-2pi)=%.6f ; e=2: %.5f, %.5f"%(go(1,-40,40,2**.5),np.exp(-2*np.pi),go(2,-40,40,2**.5),np.exp(-np.pi)))
# load angle for push in any direction, Dirac 4x4: strength fed to the forward half = (1/2) d(v_n)/dt ; tie as seen at port along push = sqrt(1+pperp^2)
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1,-1]).astype(complex)]
al=[np.kron(np.diag([1,-1]),x) for x in s];be=np.kron(np.array([[0,1],[1,0]]),np.eye(2)).astype(complex)
def ramp(t,T): 
    x=np.clip(t/T,0,1);return x**4*(35-84*x+70*x*x-20*x**3)
def ir(t,T):
    x=np.clip(t/T,0,1);v=T*(7*x**5-14*x**6+10*x**7-2.5*x**8);return v+(t-T if t>T else 0)
e=.01;T=60.
print("load angle: feed of forward half / (tie seen along the push) ; rule e/(2 gamma^2)")
for ang in(0,30,60,90):
    n=np.array([np.sin(np.radians(ang)),0,np.cos(np.radians(ang))]);pc=np.array([0,0,.75]);p0=pc-n*e*ir(70.,T)
    P=lambda t:p0+n*e*ir(t,T)
    H=lambda p:sum(a*q for a,q in zip(al,p))+be
    res=[]
    for sp in range(4):
        spn=[np.array([1,0]),np.array([0,1]),np.array([1,1j])/2**.5,np.array([1,-1j])/2**.5][sp]
        w,v=np.linalg.eigh(H(p0));y=v[:,2:]@(v[:,2:].conj().T@np.concatenate([spn,spn]).astype(complex));y/=np.linalg.norm(y)
        so=solve_ivp(lambda t,y:-1j*(H(P(t))@y),(0,80),y,rtol=1e-10,atol=1e-12,method='DOP853',dense_output=True)
        an=sum(a*q for a,q in zip(al,n)); 
        f=[]
        for t in np.linspace(60,80,401):
            y=so.sol(t);Hh=H(P(t)); f.append((1j*np.vdot(y,(Hh@an-an@Hh)@y)).real/2)   # d/dt <(1+an)/2>
        pp=P(70.);g2=1+pp@pp;M=np.sqrt(g2-(pp@n)**2)
        mean=np.mean(f); S2f=mean/M  # = 2 Im f*b
        res.append(S2f/(M/np.sqrt(g2)))
    print("  push at %2d deg to travel: %s   rule %.6f"%(ang,np.round(res,6),e/2/g2))
