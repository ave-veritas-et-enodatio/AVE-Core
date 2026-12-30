"""How exactly must the rule hold?  f = share of the boost's tilt of the clock left inside the hole, on links that hold a lost wave's whole momentum; and links that miss a little of it."""
import numpy as np
from ways import *
for f in (0.02,0.05,0.1,0.2,0.5,1.0):
    m,e,p2,rho,km=inertia(u=0.05,links=whole,vmax=1.5,m=13,f=f,sq=0); print('tilt left inside %.2f: inertia %+.4f +- %.4f, that is %+.2f times the tilt; single push %.3f'%(f,m,e,m/f,p2),flush=True)
for f in (0.2,0.3,0.4,0.5,0.6):
    m,e,p2,rho,km=inertia(u=0.05,links=near,vmax=1.5,m=13,f=f,sq=0); print('nearest neighbors, tilt left inside %.2f: inertia %+.3f +- %.3f, single push %.3f'%(f,m,e,p2),flush=True)
def miss(d):
    def l(k):
        S,H,C=whole(k); return S*(1-d*(k/2.4)**2),H,C
    return l
for d in (0.05,0.1,0.2):
    m,e,p2,rho,km=inertia(u=0.05,links=miss(d),vmax=1.5,m=13,f=0,sq=0); print('links miss %.2f of the shortest lost waves: inertia %+.4f, that is %+.2f times the square; single push %.3f'%(d,m,m/d**2,p2),flush=True)
# numbers in plain units
hbar=1.0545718e-34; c=2.99792458e8; s=1e-31; mp=1.67262192e-27
print('hbar/(c s) = %.3g kg = %.3g protons; hbar c/s = %.3g J'%(hbar/(c*s),hbar/(c*s)/mp,hbar*c/s))
K0=mp*c*c/(hbar*c/s); u=3.7e5/c
for m in (0.16,0.30,0.70,0.99):
    dK=0.5*m*u*u; print('|m| = %.2f: from rest to 370 km/s a lost wave shifts by %.2g c/s, %.2g times the proton\'s own beat of %.3g; 2e19 years become %.3g years'%(m,dK,dK/K0,K0,2e19*(K0/dK)**2))
# reach of the links needed: Kaiser window, transition 2(pi-k1), error e
for k1 in (1.5,2.0,2.5):
    for err in (1e-9,1e-10): A=-20*np.log10(err); print('lost waves up to %.1f per part, error %.0e: links reach about %.0f parts'%(k1,err,(A-8)/(2.285*2*(np.pi-k1))/2))
