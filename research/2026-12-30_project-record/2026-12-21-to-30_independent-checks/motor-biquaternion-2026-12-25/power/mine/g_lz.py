import numpy as np
from scipy.integrate import solve_ivp
def go(E,k0,k1,y0=None,ton=0,rtol=1e-10):
    # ki 0->k1; kdot=E (E in E_c)
    def st(k,s): 
        w=np.sqrt(1+k*k)*s; v=np.array([1.,w-k]); return v/np.linalg.norm(v)
    y=st(k0,1).astype(complex)
    T=(k1-k0)/E
    def rhs(t,y):
        k=k0+E*t; return [-1j*(k*y[0]+y[1]),-1j*(-k*y[1]+y[0])]
    s=solve_ivp(rhs,(0,T),y,rtol=rtol,atol=1e-12,method='DOP853')
    yf=s.y[:,-1]; return abs(st(k1,-1)@yf)**2,yf
print("full sweep -K..K, constant field; exp(-pi/E)")
for E in(.3,.5,1.,2.,4.):
    K=60*max(1,E**.5); p,_=go(E,-K,K); print(E,"%.6f"%p,"%.6f ratio %.4f"%(np.exp(-np.pi/E),p/np.exp(-np.pi/E)))
print("from rest, push switched on at once, 0..K")
for E in(.3,.5,1.,2.,4.):
    K=60*max(1,E**.5); p,_=go(E,0,K); print(E,"%.6f  exp(-pi/E)=%.6f"%(p,np.exp(-np.pi/E)))
print("from -K to 0 -> then stop")
# from rest to 0.6c, E=0.01, smooth ramp; ledger with own quadrature
def ledger(E,T0=60.):
    from numpy import clip
    def g(t): 
        x=clip(t/T0,0,1); return x**4*(35-84*x+70*x*x-20*x**3)
    # choose hold so that total impulse 0.75: ramp up T0, hold Th, ramp down T0 => E*(T0+Th)=.75
    Th=.75/E-T0
    def Ef(t):
        return E*(g(t) if t<T0+Th else 1-g(t-T0-Th))
    def rhs(t,y):
        k=y[3].real; return [-1j*(k*y[0]+y[1]),-1j*(-k*y[1]+y[0]),Ef(t)*(abs(y[0])**2-abs(y[1])**2),Ef(t)]
    y0=np.array([2**-.5,2**-.5,0,0],complex)
    s=solve_ivp(rhs,(0,2*T0+Th),y0,rtol=1e-11,atol=1e-13,method='DOP853',max_step=2.)
    f,b,W,k=s.y[:,-1]
    en=lambda f,b,k:(k*(abs(f)**2-abs(b)**2)+2*(np.conj(f)*b).real).real
    print("E",E,"T",2*T0+Th,"k",k.real,"shares",abs(f)**2,abs(b)**2,"work",W.real*510.99895,"dE",(en(f,b,k)-1)*510.99895,"diff/mc2",W.real-(en(f,b,k)-1),"tie keV",2*(np.conj(f)*b).real*510.99895,"motion",(k*(abs(f)**2-abs(b)**2)).real*510.99895,"energy",en(f,b,k)*510.99895,"2Im f*b",2*(np.conj(f)*b).imag)
ledger(.01,20.);ledger(.01,2.)
hb=1.054571817e-34;mc2=510998.95*1.602176634e-19;tc=hb/mc2
print("time 75+ units =",75*tc,"s ; distance",(0.25*510998.95)/(1.323e16),"m")
