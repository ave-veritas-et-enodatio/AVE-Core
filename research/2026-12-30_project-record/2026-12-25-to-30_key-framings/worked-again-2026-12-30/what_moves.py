# Small numbers behind framing 102 (what moves, and what gives). Lumped, lossless, small signal where it matters.
from math import pi,sqrt
c=299792458.; mu0=4e-7*pi; G=6.674e-11; q=1.602177e-19
# 1. a magnet's field, if it is the medium's own stream along the lines (FitzGerald 1878, Larmor)
u=1.0**2/2/mu0
print('energy in a field of 1 T: %.2e J in each cubic meter'%u)
# Lodge's light along the lines: 2e6 gauss cm of magnetic potential, less than 1/50 of a wave (sodium, 589 nm).
# Stream s = k*B. Time gained on the way: k*(integral of B dl)/c^2, twice that if the two halves of the light run opposite ways.
pot=2e6*1e-4*1e-2       # tesla meter
lam=589e-9
k1=(lam/50)/c*c**2/pot  # m/s per tesla, one way only
print("Lodge's reading by hand: stream under %.2f m/s per tesla if one half of the light runs along, %.2f if the halves run opposite ways"%(k1,k1/2))
print('his own number, 1/9 mm/s for each gauss: %.2f m/s per tesla'%(1e-3/9/1e-4))
k=1e-3/9/1e-4
print('a stream that slow carries the field\'s energy if the medium has at least %.1e kg per cubic meter'%(2*u/k**2))
# our voxels: light's own noise, 3.74e6 J in each voxel 1e-31 m wide
rho=3.74e6/c**2/1e-93
print("weight of light's own noise at 1e-31 m: %.1e kg per cubic meter, stream for 1 T: %.1e m/s"%(rho,sqrt(2*u/rho)))
# 2. a wire: what moves and how fast (copper, 1 A through 1 mm^2)
n=8.49e28
print('electrons in a copper wire at 1 A per mm^2: %.3f mm/s'%(1/(n*1e-6*q)*1e3))
# 3. gravity as a stream inward (river): speed at the ground and what is lost at constant density
v=sqrt(2*G*5.972e24/6.371e6)
print('space running in at the ground: %.1f km/s, %.2f percent of itself lost every second at constant density'%(v/1e3,150*v/6.371e6))
