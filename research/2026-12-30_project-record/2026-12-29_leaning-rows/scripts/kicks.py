"""How hard do straight rows throw a straight-in wave off its line? Closed forms and one-dimensional integrals only.
A wave at beat 0 that runs straight out along the direction r has the count k(v,r) with 2 sqrt(sum sin^2(k r_i/2)) = v sum r_i sin(k r_i).
Its phase from the inner edge to the outer edge is S(r) = R * sigma(r), sigma = integral of k over radius/R. The turning number it picks up is the slope of S over direction.
Straight rows: sigma differs from direction to direction, so the kick is R * slope. Rings: sigma is the same everywhere, kick nought.
Chance to be straight again after one crossing: sum over the directions with no slope of 1/(4 R^2 |det Hess|) in space, of 1/(2 pi R |sigma''|) in the plane."""
import numpy as np
from scipy.optimize import brentq
def k0(v,r):
    r=np.abs(np.asarray(r,float)); f=lambda k: 2*np.sqrt((np.sin(k*r/2)**2).sum())-v*(r*np.sin(k*r)).sum()
    # first zero above 0
    ks=np.linspace(1e-3,np.pi/ r.max(),400); g=np.array([f(k) for k in ks]); i=np.where((g[:-1]<0)&(g[1:]>=0))[0]
    return brentq(f,ks[i[0]],ks[i[0]+1]) if len(i) else np.nan
def prof(x,vmax=1.5,core=0.3): return vmax*x/core if x<core else min(1/np.sqrt(x),vmax)
def sigma(r,vmax=1.5,core=0.3,n=60):
    # radius from inner edge to outer edge, square-root spacing at both ends
    a=core/vmax; b=1.0; t=(np.arange(n)+0.5)/n*np.pi; x=(a+b)/2-(b-a)/2*np.cos(t); w=(b-a)/2*np.sin(t)*np.pi/n
    return sum(wi*k0(prof(xi,vmax,core),r) for xi,wi in zip(x,w))
def hess(r0,h=0.03,**kw):
    r0=np.array(r0,float); r0/=np.linalg.norm(r0); e1=np.cross(r0,[0.3,0.5,0.8]); e1/=np.linalg.norm(e1); e2=np.cross(r0,e1)
    f=lambda a,b: sigma(np.cos(np.hypot(a,b))*r0+(np.sin(np.hypot(a,b))/max(np.hypot(a,b),1e-12))*(a*e1+b*e2),**kw)
    c=f(0,0); H11=(f(h,0)+f(-h,0)-2*c)/h**2; H22=(f(0,h)+f(0,-h)-2*c)/h**2; H12=(f(h,h)+f(-h,-h)-f(h,-h)-f(-h,h))/(4*h*h)
    return c,np.array([[H11,H12],[H12,H22]])
print('SPACE'); tot=0
for nm,r,m in (('along a row',(1,0,0),6),('across two',(1,1,0),12),('corner to corner',(1,1,1),8)):
    s,H=hess(r); ev=np.linalg.eigvalsh(H); d=abs(np.linalg.det(H)); tot+=m/(4*d); print('  %-17s sigma %.3f, slopes of the slope %.2f %.2f, %d such directions, chance %.2f/R^2'%(nm,s,ev[0],ev[1],m,m/(4*d)))
print('  first return in all: %.2f/R^2'%tot)
print('PLANE'); tp=0
for nm,a in (('along a row',0.0),('corner to corner',np.pi/4)):
    f=lambda t: sigma((np.cos(t),np.sin(t))); h=0.03; c=f(a); d2=(f(a+h)+f(a-h)-2*c)/h**2; tp+=4/(2*np.pi*abs(d2)); print('  %-17s sigma %.3f, slope of the slope %.2f, chance %.3f/R'%(nm,c,d2,4/(2*np.pi*abs(d2))))
print('  first return in all: %.3f/R'%tp)
# angle by which a wave with a small turning number goes round on its way in (long waves): integral dr/(r sqrt(v^2-1))
def swing(vmax,core,n=4000):
    a=core/vmax; t=(np.arange(n)+0.5)/n*np.pi; x=(a+1)/2-(1-a)/2*np.cos(t); w=(1-a)/2*np.sin(t)*np.pi/n; v=np.array([prof(q,vmax,core) for q in x]); return (w/(x*np.sqrt(v*v-1))).sum()
for vm,co in ((1.5,0.3),(3,0.1),(1e3,1e-3)): print('swing on the way in, largest lean %g, core %g: %.2f rad = %.0f degrees'%(vm,co,swing(vm,co),np.degrees(swing(vm,co))))
