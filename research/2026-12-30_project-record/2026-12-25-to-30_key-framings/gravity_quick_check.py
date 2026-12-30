"""Quick recheck of the gravity lane's simple figures (note of 10:07 Pacific, 2026-12-25)."""
from math import pi, sqrt, log10, atan, degrees
G=6.67430e-11; c=299792458.0; hbar=1.054571817e-34
Me,Re=5.9722e24,6.371e6
Ms,Rs=1.98841e30,6.957e8
u=G*Me/(Re*c*c); print("u at the ground %.3g, 3u %.3g more voxels in each far cubic meter"%(u,3*u))
us=G*Ms/(Rs*c*c); print("u at the Sun's edge %.3g, light slowed by 2u %.3g"%(us,2*us))
rad=180/pi*3600
print("bending: whole %.4f, half %.4f arcsec"%(4*us*rad,2*us*rad))
print("one kg from far away: %.1f MJ"%(G*Me/Re/1e6))
g=G*Me/Re**2; print("sag energy density at the ground g^2/(8 pi G): %.3g J/m3"%(g*g/(8*pi*G)))
print("whole Earth, even ball: 3/5 GM2/R = %.3g J, %.2g of its rest energy"%(0.6*G*Me**2/Re,0.6*G*Me/(Re*c*c)))
print("F = c4/4piG = %.3g N"%(c**4/(4*pi*G)))
lp=sqrt(hbar*G/c**3)
for d in (3.5e-29,lp): print("spring at d=%.3g m: %.3g hbar c/d"%(d,0.184*(d/lp)**2))
print("spring is one unit at %.2f Planck lengths"%(1/sqrt(0.184)))
print("voxels at n steps:",[5*n*n//2+2 for n in range(1,7)])
# a scalar sag that runs at c: dipole-free quadrupole share, circular orbit, 1/6 of the standard loss
print("store: 1/6 = %.1f per cent more, allowed 0.013 per cent -> %.0f times"%(100/6,100/6/0.013))
print("flow at the ground 3.5u..4u times 30..370 km/s: %.2g to %.2g m/s"%(3.5*u*30e3,4*u*370e3))
