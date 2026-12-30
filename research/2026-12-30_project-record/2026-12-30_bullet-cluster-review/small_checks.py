# three small checks: largest ordinary pull by bullet core; the ceiling held everywhere; gravity's row in the energy books
import sys; sys.path.insert(0,'/mnt/project-files/bullet-cluster-review'); sys.dont_write_bytecode=True
import numpy as np, bullet_check as B
G,A0=B.G,B.A0
XX,YY=np.meshgrid(np.arange(-1150,951,5.),np.arange(-800,751,5.))
for core in (30.,40.,60.,100.):
    g,s,_=B.build(rc_bullet=core); f=[sum(c) for c in zip(*B.field(B.strip(g+s),XX,YY,np.zeros_like(XX)))]
    y=np.hypot(f[0],f[1])/A0; print(f"bullet core {core:.0f} kpc: largest pull of all visible matter {y.max():.2f} a0")
# ceiling: extra pull = 0.62 a0 wherever the rule could reach it, weight within 250 kpc on the sky
r=np.logspace(-1,4.2,6000)
def proj(m,R=250.):          # enclosed weight m(r) -> weight in a cylinder of radius R
    rho=np.gradient(m,r)/(4*np.pi*r*r); tot=0
    inside=r<=R; tot+=np.trapezoid(4*np.pi*r[inside]**2*rho[inside],r[inside])
    o=r>R; tot+=np.trapezoid(4*np.pi*r[o]**2*rho[o]*(1-np.sqrt(1-(R/r[o])**2)),r[o]); return tot
for Mb in (1.5e14,2.4e14,5e14):
    ex=np.minimum(.62*A0,np.sqrt(G*Mb*A0)/r); print(f"ceiling held, visible {Mb:.1e}: unseen within 250 kpc {proj(ex*r*r/G)/1e13:.1f}e13")
g,s,_=B.build()
v=B.aperture_kappa('newton',g,s,[],B.POS['main_gal'],R=250.)[1]/1e13; w=B.aperture_kappa('newton',g,s,[],B.POS['sub_gal'],R=250.)[1]/1e13
print(f"visible within 250 kpc: big {v:.1f}, small {w:.1f} e13; James Webb asks 15.9 to 16.7 and 8.7+-1.3, Bradac 28+-2 and 23+-2")
# energy, unseen weight included. Two halos: enclosed weight rising like r to an edge, 1.51e15 and 1.49e14 suns
MS,KP=1.98841e30,3.0856776e19; Gs=6.6743e-11
def halo(M,rc,edge): h=B.Iso(rc,edge); return lambda x: M*h.menc(x)
from numpy import trapezoid as T
def U(M1,e1,c1,M2,e2,c2,d):   # energy of the two in each other's pull, centers d apart (kpc): integrate force on spread-out 2 by potential of 1
    x=np.logspace(0,np.log10(2e4),4000); m1=M1*B.Iso(c1,e1).menc(x)
    phi=-np.array([T(G*m1[i:]/x[i:]**2,x[i:]) for i in range(0,len(x))])-G*M1/x[-1]
    rr=np.linspace(1,e2,160); m2=M2*B.Iso(c2,e2).menc(rr); dm=np.gradient(m2,rr)*(rr[1]-rr[0]); mu=np.linspace(-1,1,81)
    D=np.sqrt(np.maximum(d*d+rr[:,None]**2+2*d*rr[:,None]*mu[None,:],1)); p=np.interp(D,x,phi).mean(1); return (dm*p).sum()*MS*1e6
for e1,e2 in ((2000.,900.),(2600.,1200.)):
    u0,u1=U(1.51e15,e1,100.,1.49e14,e2,60.,1.),U(1.51e15,e1,100.,1.49e14,e2,60.,720.)
    print(f"edges {e1:.0f} and {e2:.0f} kpc: freed by falling from far off to full overlap {-u0/1e57:.1f}, climb back to 720 kpc {(u1-u0)/1e57:.2f} x 1e57 J")
mu=1.51e15*1.49e14/1.66e15
for v in (2.6e6,4.74e6): print(f"motion at {v/1e3:.0f} km/s {0.5*mu*MS*v*v/1e57:.2f} x 1e57 J")
print(f"rest energy of both, {(1.66e15*MS*9e16):.1e} J; of the visible fifth of the small lens taken off: {1.55e61*0.8:.1e} J")
for m in (1e13,3e13): print(f"gas {m:.0e} suns braked from 2600..3000 km/s: {0.5*m*MS*(2.6e6)**2/1e57:.2f} to {0.5*m*MS*(3.0e6)**2/1e57:.2f} x 1e57 J")
