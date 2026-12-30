# How long would a nucleus keep its spin's direction in an uneven foam that stands still? Rough, by hand.
# Put in: Planck-sized voxels; each splits the two spin states by 0.7 to 2.2 beats at random (branch, section 9CN);
# the lab moves through the foam at 370 km/s; the nucleus is a free wave at 300 K, its width a thermal wavelength over 2 pi.
import math
hbar=1.054571817e-34; c=2.99792458e8; G=6.6743e-11; k=1.380649e-23; amu=1.66053907e-27
lP=math.sqrt(hbar*G/c**3); v=3.7e5
def lasts(w,s,x):
    N=(2*math.sqrt(math.pi)*w)**3/s**3
    om=x*c/s/math.sqrt(N)
    tau=2*math.sqrt(math.pi)*w/v
    return 1/(om**2*tau)
for name,A in [('helium-3',3.016),('xenon-129',129.0)]:
    lam=2*math.pi*hbar/math.sqrt(2*math.pi*A*amu*k*300)
    w=lam/(2*math.pi)
    print(name,'width %.1e m, lasts %.0f to %.0f s'%(w,lasts(w,lP,2.2),lasts(w,lP,0.7)))
print('measured: 60 h = %.2e s'%(60*3600.))
