"""Own second working of the bridge's length when the mouths aren't close (E(l) derived from loops of length pi l + outside line).
Field lines between two opposite point charges at distance 1: cos t1 - cos t2 = const, nu = share of flux inside the starting angle."""
import numpy as np
from scipy.optimize import minimize_scalar, brentq
from scipy.integrate import solve_ivp
def length(nu):
    a=np.arccos(1-2*nu)                     # starting angle from the axis that points to the other charge
    e=1e-4; y0=[e*np.cos(a),e*np.sin(a)]
    def f(s,y):
        r1=np.hypot(y[0],y[1])**3; r2=np.hypot(y[0]-1,y[1])**3
        B=np.array([y[0]/r1-(y[0]-1)/r2,y[1]/r1-y[1]/r2]); return B/np.hypot(*B)
    ev=lambda s,y:np.hypot(y[0]-1,y[1])-e; ev.terminal=True
    s=solve_ivp(f,(0,1e4),y0,events=ev,rtol=1e-8,atol=1e-10,max_step=5.); return s.t[-1]+2*e
x,g=np.polynomial.legendre.leggauss(40); nu=(x+1)/2*0.999; w=g/2; L=np.array([length(n) for n in nu])
print("lengths (nu=0.05,0.5,0.95):",[round(length(n),3) for n in (.05,.5,.95)])
E=lambda y,d:1/(16*y*y)+1/(24*y)-(np.pi/6)*np.sum(w/(np.pi*y+d*L))
for d in (.01,.1,1,np.pi,10,100,1e4):
    r=minimize_scalar(lambda t:E(np.exp(t),d),bounds=(np.log(.5),np.log(1e5)),method='bounded',options=dict(xatol=1e-10)); y=np.exp(r.x)
    print(f"d/l0={d:8.2f}  l/l0={y:9.3f}  binding/simple={-r.fun*16:8.4f}  through/round={np.pi*y/d:8.3f}")
