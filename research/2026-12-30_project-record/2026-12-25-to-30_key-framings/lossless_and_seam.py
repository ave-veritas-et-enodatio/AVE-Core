"""Checks for framings 47 to 49: rest currents, cutoff, switching, stages, energy that is let go.
Paper arithmetic and a small relaxation; nothing is stepped with friction except where named."""
import numpy as np
from scipy.integrate import solve_ivp
c=2.99792458e8; hbar=1.054571817e-34; e=1.602176634e-19; me=9.1093837e-31; al=1/137.035999
s=3.5e-29
beat=s/c
print("beat %.3g s, one over it %.3g per s"%(beat,1/beat))
print("25 beats %.3g s, so %.3g switchings a second"%(25*beat,1/(25*beat)))
T=2*np.pi*hbar/(me*c*c); print("electron ring %.3g s, switchings in one ring at 25 beats each %.3g"%(T,T/(25*beat)))
print("electron in hydrogen above its cutoff by %.3g"%(13.605693/510998.95))
print("WR-159 lower end over cutoff %.3f"%(4.64/3.71))
lam=hbar/(me*c)
I=e*c/(2*np.pi*lam); print("loop of radius %.3g m with %.3g A has moment %.4g J/T, Bohr magneton %.4g"%(lam,I,I*np.pi*lam**2,e*hbar/2/me))
# one seam: energy 1+cos per wall, three walls
E=lambda t:3+np.cos(t[0]-t[1])+np.cos(t[1]-t[2])+np.cos(t[2]-t[0])
print("seam: worst %.2f, all alike"%E([0,0,0]),"flat 0,180,180: %.2f"%E([0,np.pi,np.pi]),"three-phase %.2f"%E([0,2*np.pi/3,4*np.pi/3]))
# lossless seam started a little off its worst state: where does the energy go with no friction?
def rhs(t,y,g):
    th=y[:3]; w=y[3:]
    f=np.zeros(3)
    for i in range(3):
        for j in range(3):
            if i!=j: f[i]+=np.sin(th[i]-th[j])
    return np.r_[w,f-g*w]
rng=np.random.default_rng(1)
for g in (0,0.05):
    y0=np.r_[1e-2*rng.normal(size=3),0,0,0]
    sol=solve_ivp(rhs,(0,400),y0,args=(g,),rtol=1e-9,atol=1e-10,t_eval=np.linspace(200,400,4001))
    th=sol.y[:3]; w=sol.y[3:]
    Ep=np.array([E(th[:,k]) for k in range(th.shape[1])]); Ek=0.5*(w**2).sum(0)
    print("friction %.2f: stored in walls %.2f to %.2f, in motion %.2f to %.2f, sum %.4f to %.4f"%(g,Ep.min(),Ep.max(),Ek.min(),Ek.max(),(Ep+Ek).min(),(Ep+Ek).max()))
