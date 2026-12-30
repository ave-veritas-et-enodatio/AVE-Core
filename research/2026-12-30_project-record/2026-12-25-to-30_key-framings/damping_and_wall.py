"""Is gravity the damping (12:12)? How does a wall store energy (12:14)? Quick checks."""
import numpy as np
c=2.99792458e8; hbar=1.054571817e-34; G=6.6743e-11; e=1.602176634e-19; al=1/137.035999; eps0=8.8541878128e-12
tP2=hbar*G/c**5
for s in (3.5e-29,1e-31,1.616e-35):
    w=c/s
    gw=32/5*tP2*w**3        # quadrupole formula, source one voxel wide, one quantum stored
    print("voxel %.3g m: beat %.3g s; gravity waves drain one quantum of wobble in %.3g s = %.3g beats; light, for charge, in about %.3g beats"%(s,1/w,1/gw,w/gw,1/(2/3*al)))
for H in (67.4,73):
    h=H*1e3/3.0857e22; print("H0 %.1f: 1/H %.2f billion years, swing amplitude falls by e in %.2f"%(H,1/h/3.156e16,2/3/h/3.156e16))
# expansion when the bias came on, T about 160 GeV
T=160.; g=106.75; MP=1.2209e19; H=1.66*np.sqrt(g)*T**2/MP; print("H at 160 GeV %.3g /s, time %.3g s"%(H*1.519e24,1/(2*H*1.519e24)))
a=T/2.35e-13*(g/3.91)**(1/3); print("stretch since then %.3g, a swing's energy per volume down by %.3g"%(a,a**3))
# damping term: a swing in an expanding box, radiation era, with x''+3H x'+w^2 x=0
from scipy.integrate import solve_ivp
w=50.; f=lambda t,y:[y[1],-3/(2*t)*y[1]-w*w*y[0]]
sol=solve_ivp(f,(1,16),[1,0],rtol=1e-10,atol=1e-12,dense_output=True)
for t in (1,4,16):
    y=sol.sol(t); print("t=%g amplitude %.4f (a^-1.5 gives %.4f)"%(t,np.hypot(y[0],y[1]/w),t**-0.75))
# a wall as a gap: thickness share k. eps=ew/k, mu=2k mw (lane's own two tables)
for k in (0.01,0.02,0.04):
    ew=1/2; mw=1.; eps=ew/k; mu=2*k*mw
    print("gap share %.2f: speed %.4f, impedance %.4f"%(k,1/np.sqrt(eps*mu),np.sqrt(mu/eps)))
# pull between the plates at one charge across a wall of Kelvin's cell
s=3.5e-29
print("1/137 hbar c/d = %.3g J, beat %.4g J"%(al*hbar*c/s,hbar*c/s))
