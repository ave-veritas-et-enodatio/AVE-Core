"""Neutrinos as three coupled lines. One set of settings (NuFIT 6.0 / JUNO 2026), every experiment.
Test asked for: one detuning per pair of kinds has to give the right swap distance at every energy, in empty space and in the sun.
Each line i has its own phase rate m_i^2/2E per unit length. The label lines (e, mu, tau) are mixtures.
Ordinary matter loads the electron line only: V = sqrt2 GF n_e.
Energy: the swap moves the wave between lines and keeps its energy: in = out (rows and columns sum to 1, printed)."""
import numpy as np
from math import sqrt,pi,asin,radians
s12,s23,s13,d=0.3036,0.470,0.02215,radians(212)
d21,d31=7.388e-5,2.509e-3
def U(s12,s23,s13,d):
    a,b,c=[asin(sqrt(x)) for x in(s12,s23,s13)]
    c1,s1,c2,s2,c3,s3=np.cos(a),np.sin(a),np.cos(b),np.sin(b),np.cos(c),np.sin(c);e=np.exp(-1j*d)
    return np.array([[c1*c3,s1*c3,s3*e],[-s1*c2-c1*s2*s3/e,c1*c2-s1*s2*s3/e,s2*c3],[s1*s2-c1*c2*s3/e,-c1*s2-s1*c2*s3/e,c2*c3]])
u=U(s12,s23,s13,d); M=np.diag([0,d21,d31])
def P(a,b,E,L,rho=0.0,ye=0.5,anti=False):
    """E in GeV, L in km, rho g/cm3"""
    uu=u.conj() if anti else u
    A=1.52588e-4*ye*rho*E*(-1 if anti else 1)          # eV^2
    H=uu@M@uu.conj().T+np.diag([A,0,0])
    w,v=np.linalg.eigh(H); S=v@np.diag(np.exp(-1j*2*1.26693*w*L/E))@v.conj().T
    return abs(S[b,a])**2
def avg(a,b,Es,ws,L,**k): 
    return sum(P(a,b,E,L,**k)*w for E,w in zip(Es,ws))/sum(ws)
print('beat length = 4 pi E / dm2 : at 1 GeV %.0f km (fast pair), %.0f km (slow pair); at 4 MeV %.2f km and %.0f km'%(2.47968/d31,2.47968/d21,2.47968/d31*.004,2.47968/d21*.004))
# reactor spectrum (Huber-like) times cross section
Er=np.linspace(1.9,8,600); flux=np.exp(0.87-0.160*Er-0.091*Er**2); sig=(Er-1.293)*np.sqrt(np.maximum((Er-1.293)**2-0.511**2,0)); wr=flux*sig
print('energy kept (sum over exits) check: %.12f'%sum(P(1,b,0.6,295,2.6) for b in range(3)))
print('Daya Bay far hall 1.58 km : kept %.3f'%avg(0,0,Er/1e3,wr,1.58,anti=True))
print('JUNO 52.5 km              : kept %.3f'%avg(0,0,Er/1e3,wr,52.5,anti=True))
print('KamLAND 180 km            : kept %.3f'%avg(0,0,Er/1e3,wr,180.,anti=True))
print('T2K 295 km, 0.6 GeV       : mu kept %.3f, mu to e %.3f'%(P(1,1,.6,295,2.6),P(1,0,.6,295,2.6)))
print('NOvA 810 km, 2 GeV        : mu kept %.3f, mu to e %.3f'%(P(1,1,2.,810,2.8),P(1,0,2.,810,2.8)))
E=np.exp(np.linspace(np.log(1.),np.log(10.),800))
print('air showers through the Earth, 1 to 10 GeV: mu kept (up, 12000 km) %.2f, (down, 20 km) %.2f'%(np.mean([P(1,1,x,12000,4.5) for x in E]),np.mean([P(1,1,x,20,0) for x in E])))
# the sun: start at density n_e, slow (adiabatic) change, arrives as spread-out modes
def sun(Emev,rhoYe):
    A=1.52588e-4*rhoYe*Emev/1e3
    H=u@M@u.conj().T+np.diag([A,0,0]); w,v=np.linalg.eigh(H)
    return sum(abs(v[0,i])**2*abs(u[0,i])**2 for i in range(3))
print('sun: electron line loaded by matter. Kept at the Earth:')
for n,Em,r in(('pp',0.27,68),('7Be',0.862,87),('pep',1.44,80),('8B',10.0,93)):
    print('   %-4s %5.2f MeV : %.3f   (without the load %.3f)'%(n,Em,sun(Em,r),sum(abs(u[0,i])**4 for i in range(3))))
Eres=d21*(1-2*s12)/(1.52588e-4*93)*1e3
print('   energy at which the load just cancels the detuning at the center: %.1f MeV'%Eres)
