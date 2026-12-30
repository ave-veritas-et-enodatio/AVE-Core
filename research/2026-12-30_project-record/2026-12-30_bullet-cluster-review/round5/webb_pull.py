# part one: both clusters by the first James Webb lens; part two below: the second lens
# ('big' in part one is the row 'south' of Table I in 2606.19454; the row 'north' differs from it by 7 % at most; the review quotes the small cluster only)
# the small and big cluster's James Webb weights at four radii, fitted with four halo shapes (own projection), visible matter taken off first
import numpy as np
from scipy.optimize import least_squares
G=4.30091e-6; A0=1.071912e-10/(1e6/3.0856775814913673e19)
R=np.array([80.,100.,150.,250.])
D={'small':(np.array([3.11,4.09,5.79,8.70]),np.array([.14,.25,.67,1.3]),np.array([.21,.31,.67,1.88])),'big':(np.array([3.38,4.75,8.42,16.7]),np.array([.18,.35,.86,1.4]),np.array([.38,.59,1.29,3.28]))}
r=np.geomspace(.05,5000,6000)
men={'round with a core, 1/r2 outside':lambda q:(np.minimum(r,1500)-q*np.arctan(np.minimum(r,1500)/q)),
     'NFW':lambda q:np.log(1+r/q)-(r/q)/(1+r/q),
     'Hernquist':lambda q:(r/(r+q))**2,
     'Plummer':lambda q:r**3/(r*r+q*q)**1.5}
def cyl(m,R):
    rho=np.gradient(m,r)/(4*np.pi*r*r); o=[]
    for a in R:
        i=r<=a; j=r>a
        o.append(np.trapezoid(4*np.pi*r[i]**2*rho[i],r[i])+np.trapezoid(4*np.pi*r[j]**2*rho[j]*(1-np.sqrt(1-(a/r[j])**2)),r[j]))
    return np.array(o)
for who,(W,E,V) in D.items():
    for n,f in men.items():
        def res(p): m=f(10**p[1]); c=cyl(m,R); return (10**p[0]*c/c[1]+V-W)/E
        s=min((least_squares(res,[.5,x],bounds=([-1,.3],[2,3])) for x in (1.,1.7,2.3)),key=lambda z:z.cost); m=f(10**s.x[1]); c=cyl(m,R); M=10**s.x[0]*m/c[1]*1e13
        pull=lambda q: G*np.interp(q,r,M)/q**2/A0
        print(f"{who:6s} {n:34s} core {10**s.x[1]:6.0f} kpc, errors left {np.round(s.fun,1)}, pull in a0 at 40, 80, 150 kpc: {pull(40.):.2f} {pull(80.):.2f} {pull(150.):.2f}")

print()
# The second James Webb lens (arXiv:2601.22245, Fig. 8, read off the picture by webb2_curves.py) near the small cluster's brightest galaxy:
# the pull of the unseen part at 80 kpc, with the same four halo shapes as jwshape.py
import numpy as np
from scipy.optimize import least_squares
G=4.30091e-6; A0=1.071912e-10/(1e6/3.0856775814913673e19)
sets={'second Webb lens, small cluster, 60 to 150 kpc':(np.array([60.,80.,100.,150.]),np.array([2.16,3.53,4.95,8.80]),np.array([.12,.21,.31,.67]),.05),
      'second Webb lens, small cluster, 60 to 100 kpc':(np.array([60.,80.,100.]),np.array([2.16,3.53,4.95]),np.array([.12,.21,.31]),.05),
      'first Webb lens, small cluster, 80 to 250 kpc':(np.array([80.,100.,150.,250.]),np.array([3.11,4.09,5.79,8.70]),np.array([.21,.31,.67,1.88]),None)}
E1=np.array([.14,.25,.67,1.3])
r=np.geomspace(.05,5000,6000)
men={'round with a core, 1/r2 outside':lambda q:(np.minimum(r,1500)-q*np.arctan(np.minimum(r,1500)/q)),
     'NFW':lambda q:np.log(1+r/q)-(r/q)/(1+r/q),
     'Hernquist':lambda q:(r/(r+q))**2,
     'Plummer':lambda q:r**3/(r*r+q*q)**1.5}
def cyl(m,R):
    rho=np.gradient(m,r)/(4*np.pi*r*r); o=[]
    for a in R:
        i=r<=a; j=r>a
        o.append(np.trapezoid(4*np.pi*r[i]**2*rho[i],r[i])+np.trapezoid(4*np.pi*r[j]**2*rho[j]*(1-np.sqrt(1-(a/r[j])**2)),r[j]))
    return np.array(o)
for who,(R,W,V,e) in sets.items():
    E=E1 if e is None else e*W
    for n,f in men.items():
        k=min(2,len(R)-1)
        def res(p): m=f(10**p[1]); c=cyl(m,R); return (10**p[0]*c/c[k]+V-W)/E
        s=min((least_squares(res,[.5,x],bounds=([-1,.3],[2.5,3.3])) for x in (1.,1.7,2.3)),key=lambda z:z.cost); m=f(10**s.x[1]); c=cyl(m,R); M=10**s.x[0]*m/c[k]*1e13
        pull=lambda q: G*np.interp(q,r,M)/q**2/A0
        print(f"{who:48s} {n:32s} core {10**s.x[1]:6.0f} kpc, left {np.round(s.fun,1)}, pull at 40, 80, 150 kpc in a0: {pull(40.):.2f} {pull(80.):.2f} {pull(150.):.2f}")
c=np.pi*1e4*3.1e9/1e13
print('second Webb lens in units of the strength within 100 kpc: small %.2f, big %.2f; first: small %.2f, big %.2f'%(4.95/c,5.78/c,4.09/c,4.75/c))
