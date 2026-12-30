# The knot of four numbers (n^2+a^2+b^2+c^2=1): Skyrme's hedgehog solved here, its weight and size, and the electron's demand.
import numpy as np
from math import pi, sqrt
# energy in units F/e_s, x = e_s F r (F = F_pi, Adkins-Nappi-Witten units): E = (F/e_s) * 4pi int [ x^2/8 (F'^2 + 2 s^2/x^2) + s^2/2 (s^2/x^2 + 2 F'^2) ] dx  , s = sin F
def solve(X=60.,N=24001):
    from scipy.integrate import solve_ivp
    from scipy.optimize import brentq
    def rhs(x,y):
        F,G=y; s=np.sin(F); s2=np.sin(2*F)
        A=x*x/4+2*s*s
        # d/dx[(x^2/4+2 s^2) F'] = s2/4 + s2*F'^2 + s^2 s2/x^2
        dG=(s2/4+s2*G*G+s*s*s2/x**2 - G*(x/2+2*s2*G))/A
        return [G,dG]
    x0=1e-3
    def shoot(a):
        r=solve_ivp(rhs,(x0,X),[pi-a*x0,-a],rtol=1e-10,atol=1e-12,max_step=0.05,events=[lambda x,y:y[0]+0.2,lambda x,y:y[0]-pi-0.2])
        return r
    def miss(a):
        r=shoot(a); return r.y[0,-1]
    lo,hi=0.8,1.4
    a=None; f=[miss(v) for v in np.linspace(lo,hi,13)]; g=np.linspace(lo,hi,13)
    for i in range(12):
        if f[i]*f[i+1]<0: lo,hi=g[i],g[i+1]; break
    for _ in range(60):
        m=(lo+hi)/2
        if miss(m)*miss(lo)>0: lo=m
        else: hi=m
    return lo,shoot(lo)
a,r=solve()
x=r.t; F=r.y[0]; G=r.y[1]
cut=np.argmin(np.abs(F)+ (x<1)*9); x=x[:cut]; F=F[:cut]; G=G[:cut]
s=np.sin(F); dens=x*x/8*(G*G+2*s*s/x**2)+s*s/2*(s*s/x**2+2*G*G)
E=4*pi*np.trapezoid(dens,x); B=-(2/pi)*np.trapezoid(s*s*G,x); r2=-(2/pi)*np.trapezoid(x*x*s*s*G,x)
print('slope at the center',a,' reaches x =',x[-1],' angle there',F[-1])
print('weight in F/e_s',E,' (published 36.5)   count',B,'  size in 1/(e_s F)',sqrt(r2),' (published 2.11)')
MR=E*sqrt(r2); print('weight x size = ',MR,'/ e_s^2')
lam=1.4*0; el=2.8e-19/3.8615926796e-13
print('proton measured',938.272*0.8409/197.327,' model at e_s=5.45:',MR/5.45**2)
es=sqrt(MR/el); print('electron: e_s at least',es,' = proton e_s times',es/5.45,' the holding term weaker by',(es/5.45)**2)
print('half a unit of spin at the size we see, rim at light speed: electrons',0.5/el)
print('sizes: 3.86e-13 over 1e-18',3.8615926796e-13/1e-18,' over 2.8e-19',1/el)
