"""Where the three strengths meet two at a time, one and two loops, known particles only."""
import numpy as np
from scipy.integrate import solve_ivp
MZ=91.1876; hc=1.973269804e-16
ainv=127.951; s2=0.23122; a3=0.1180
a1i=3/5*ainv*(1-s2); a2i=ainv*s2; y0=np.array([a1i,a2i,1/a3])
b=np.array([41/10,-19/6,-7.])
B=np.array([[199/50,27/10,44/5],[9/10,35/6,12],[11/10,9/2,-26]])
def run(two):
    def f(t,y):
        d=-b/(2*np.pi)
        if two: d=d-(B@(1/y))/(8*np.pi**2)
        return d
    return solve_ivp(f,(0,45),y0,rtol=1e-10,atol=1e-10,dense_output=True)
for two in (0,1):
    s=run(two); t=np.linspace(0,45,450001); y=s.sol(t)
    for i,j in ((0,1),(0,2),(1,2)):
        k=np.where(np.diff(np.sign(y[i]-y[j])))[0][0]; mu=MZ*np.exp(t[k]); print("loops",two+1,"pair",i+1,j+1,"at %.3g GeV = %.3g m"%(mu,hc/mu))
print("light against color in the ratio 8/3")
for two in (0,1):
    s=run(two); t=np.linspace(0,45,450001); y=s.sol(t)
    em=5/3*y[0]+y[1]; r=em/y[2]
    k=np.where(np.diff(np.sign(r-8/3)))[0][0]; mu=MZ*np.exp(t[k]); print("loops",two+1,"at %.3g GeV = %.3g m"%(mu,hc/mu))
    for sp in (3.5e-29,1e-31,2e-32):
        tt=np.log(hc/sp/MZ); yy=s.sol(tt); e=5/3*yy[0]+yy[1]; print("   spacing %.2g: light 1/%.1f color 1/%.1f, channels %.1f and %.1f, ratio %.3f"%(sp,e,yy[2],e*0.5,yy[2]*0.5,e/yy[2]))
